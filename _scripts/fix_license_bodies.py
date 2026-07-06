"""
Conservative body-fix pass for license-type notes.

Two safe transforms:
  1. Strip brackets on wikilinks within "**Not included:**" bullets.
     These get pulled into includes-products / includes-features by
     enrich.py's section_links extractor when they should not be.
  2. Dedupe exact-duplicate bullets within ## Includes (products) and
     ## Includes (key features) / ## Includes (features) sections.
     (e.g. "[[Microsoft Word|Word]]" listed twice in the same section.)

Does NOT do:
  - Section restructuring (that's manual)
  - Cross-section moves (that's manual)
  - Bracket-stripping outside Not-Included context (that's manual)

Idempotent. Walks 40-Licensing/.
"""

from __future__ import annotations

import os
import re
from pathlib import Path

VAULT = Path("ms-kb-vault")  # run from repo root
LICENSE_ROOT = VAULT / "40-Licensing"

WIKILINK_INLINE_RE = re.compile(r"\[\[\s*([^\]\|]+?)\s*(?:\|([^\]]*))?\]\]")
NOT_INCLUDED_LINE_RE = re.compile(r"^(\s*-?\s*\*\*Not included:\*\*.*)$", re.MULTILINE)


def strip_brackets_in_not_included(body: str) -> tuple[str, int]:
    """For lines containing '**Not included:**', replace [[X]] with X
    and [[X|Y]] with Y."""
    changes = 0

    def replace_line(m: re.Match) -> str:
        nonlocal changes
        line = m.group(1)

        def repl_link(lm: re.Match) -> str:
            nonlocal changes
            target = lm.group(1).strip()
            alias = lm.group(2)
            changes += 1
            return alias.strip() if alias else target

        return WIKILINK_INLINE_RE.sub(repl_link, line)

    new_body = NOT_INCLUDED_LINE_RE.sub(replace_line, body)
    return new_body, changes


SECTION_HEADERS = {
    "## Includes (products)",
    "## Includes (features)",
    "## Includes (key features)",
    "## Includes (licenses)",
}


def dedupe_section_bullets(body: str) -> tuple[str, int]:
    """Within each ## Includes section, drop exact-duplicate bullet lines.
    Bullet lines start with '-' or '*'. Comparison ignores leading whitespace
    but is otherwise byte-exact (so '[[X]]' and '[[X|Y]]' are NOT treated
    as duplicates — that's a richer dedupe handled in frontmatter cleanup)."""
    lines = body.split("\n")
    out_lines = []
    in_target_section = False
    section_seen: set[str] = set()
    changes = 0

    for line in lines:
        stripped = line.strip()
        if line.startswith("## "):
            in_target_section = line.strip() in SECTION_HEADERS
            section_seen = set()
            out_lines.append(line)
            continue

        if in_target_section and (stripped.startswith("- ") or stripped.startswith("* ")):
            key = stripped
            if key in section_seen:
                changes += 1
                continue
            section_seen.add(key)
            out_lines.append(line)
            continue

        out_lines.append(line)

    return "\n".join(out_lines), changes


def process_file(path: Path) -> tuple[int, int]:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^(---\r?\n.*?\r?\n---\r?\n?)(.*)$", text, re.DOTALL)
    if not m:
        return 0, 0
    fm = m.group(1)
    body = m.group(2)

    body2, ni_changes = strip_brackets_in_not_included(body)
    body3, dedupe_changes = dedupe_section_bullets(body2)

    if ni_changes or dedupe_changes:
        path.write_text(fm + body3, encoding="utf-8")
    return ni_changes, dedupe_changes


def main():
    total_files = 0
    total_changed = 0
    total_ni = 0
    total_dedupe = 0
    for root, dirs, files in os.walk(LICENSE_ROOT):
        for f in files:
            if not f.endswith(".md"):
                continue
            p = Path(root) / f
            text = p.read_text(encoding="utf-8", errors="replace")
            mtype = re.search(r"^type:\s*(\S+)", text, re.MULTILINE)
            if not mtype or mtype.group(1).strip() != "license":
                continue
            total_files += 1
            ni, dedupe = process_file(p)
            if ni or dedupe:
                total_changed += 1
                total_ni += ni
                total_dedupe += dedupe
                rel = p.relative_to(VAULT)
                print(f"  {rel}: not-included={ni} dedupes={dedupe}")

    print()
    print(f"Scanned {total_files} license notes")
    print(f"Changed {total_changed} files")
    print(f"  Stripped {total_ni} wikilinks in 'Not included' lines")
    print(f"  Removed {total_dedupe} duplicate bullets")


if __name__ == "__main__":
    main()
