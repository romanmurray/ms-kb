"""
Scaffold body content for Azure product notes that currently have tagline-only bodies.

Definition of 'tagline-only':
  - type: product
  - suite: Azure (frontmatter)
  - body H2 headings ⊆ {'External links'} (i.e. no Part of / Provides / Included in / etc.)

Scaffold added (only missing sections — don't overwrite):
  ## What it is       (TODO: stub.)
  ## Part of          (- ⬆ Suite: [[Microsoft Azure]])
  ## Provides these features  (- TODO)
  ## Included in licenses      (- TODO)
  ## External links            (use existing if present; else create from frontmatter url:)

Usage:
  python azure_fillout.py --list          # print the fillout candidates
  python azure_fillout.py --samples       # show 2 sample diffs (Azure Functions + one other)
  python azure_fillout.py --write         # apply to all candidates
"""

from __future__ import annotations

import argparse
import difflib
import re
import sys
from pathlib import Path

VAULT = Path("ms-kb-vault")  # run from repo root
AZURE_DIR = VAULT / "20-Products" / "Azure"

EXCLUDE_STEMS = {"GitHub Enterprise", "Microsoft Fabric"}

FM_SPLIT_RE = re.compile(r"^(---\r?\n)(.*?)(\r?\n---\r?\n?)", re.DOTALL)

def split_fm(text):
    m = FM_SPLIT_RE.match(text)
    if not m:
        return None, None, None, text
    return m.group(1), m.group(2), m.group(3), text[m.end():]

def get_fm_field(fm_text, key):
    m = re.search(rf"^{re.escape(key)}:\s*(.+?)\s*$", fm_text, re.MULTILINE)
    return m.group(1).strip() if m else None

def get_existing_h2s(body):
    return [ln[3:].strip() for ln in body.splitlines() if ln.startswith("## ")]

SCAFFOLD_ORDER = [
    "What it is",
    "Part of",
    "Provides these features",
    "Included in licenses",
    "External links",
]

def build_scaffold(title, url):
    url_line = f"- [{title} docs]({url})" if url else "- TODO"
    return f"""## What it is

TODO: stub.

## Part of

- ⬆ Suite: [[Microsoft Azure]]

## Provides these features

- TODO

## Included in licenses

- TODO

## External links

{url_line}
"""

def identify_candidates():
    cands = []
    for p in sorted(AZURE_DIR.glob("*.md")):
        if p.stem in EXCLUDE_STEMS:
            continue
        text = p.read_text(encoding="utf-8")
        fm_open, fm_text, fm_close, body = split_fm(text)
        if not fm_text:
            continue
        if get_fm_field(fm_text, "type") != "product":
            continue
        h2s = get_existing_h2s(body)
        # tagline-only if no scaffold headings present
        scaffold_present = {"What it is", "Part of", "Provides these features",
                            "Included in licenses"}
        if not any(h in h2s for h in scaffold_present):
            cands.append(p)
    return cands

def fill_file(path, write=False):
    text = path.read_text(encoding="utf-8")
    fm_open, fm_text, fm_close, body = split_fm(text)
    url = get_fm_field(fm_text, "url") if fm_text else None
    title = path.stem

    body_lines = body.splitlines(keepends=True)
    first_h2_idx = None
    for i, ln in enumerate(body_lines):
        if ln.startswith("## "):
            first_h2_idx = i
            break
    if first_h2_idx is None:
        head = "".join(body_lines).rstrip("\n") + "\n"
        trailing = ""
    else:
        head = "".join(body_lines[:first_h2_idx]).rstrip("\n") + "\n"
        trailing = "".join(body_lines[first_h2_idx:])

    has_existing_ext_links = "## External links" in trailing
    scaffold = build_scaffold(title, url)
    if has_existing_ext_links:
        scaffold = re.sub(r"\n## External links\n.*$", "\n", scaffold, flags=re.DOTALL)
    new_body = head + "\n" + scaffold + (trailing if has_existing_ext_links else "")
    new_text = fm_open + fm_text + fm_close + new_body

    todo_fallback = (not has_existing_ext_links) and (not url)

    if write:
        path.write_text(new_text, encoding="utf-8", newline="")
    return {"old": text, "new": new_text, "todo_fallback": todo_fallback,
            "had_existing_ext_links": has_existing_ext_links, "fm_url": url}

def unified_diff(old, new, name):
    d = difflib.unified_diff(
        old.splitlines(keepends=True),
        new.splitlines(keepends=True),
        fromfile=f"{name} (before)", tofile=f"{name} (after)", n=2,
    )
    return "".join(d)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--samples", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    cands = identify_candidates()
    if args.list:
        print(f"Azure fillout candidates: {len(cands)}")
        for p in cands:
            print(f"  {p.relative_to(VAULT)}")
        return

    if args.samples:
        sample_names = ["Azure Functions.md", "Azure Kubernetes Service.md"]
        for name in sample_names:
            p = AZURE_DIR / name
            if not p.exists() or p not in cands:
                print(f"(sample not in candidate list: {name})")
                continue
            r = fill_file(p, write=False)
            print(f"\n{'='*78}\n{p.relative_to(VAULT)}\n{'='*78}")
            print(unified_diff(r["old"], r["new"], name))
        print(f"\n-- {len(cands)} candidates total; 2 previewed, {len(cands) - 2} would follow --")
        return

    if args.write:
        touched = []
        fallbacks = []
        for p in cands:
            r = fill_file(p, write=True)
            touched.append(p)
            if r["todo_fallback"]:
                fallbacks.append(p)
        print(f"azure stubs filled: {len(touched)}\n")
        print("TOUCHED FILES:")
        for p in touched:
            marker = "  [NEEDS URL]" if p in fallbacks else ""
            print(f"  {p.relative_to(VAULT)}{marker}")
        print(f"\nFallback fired (no frontmatter url: AND no existing ## External links): {len(fallbacks)}")
        if fallbacks:
            print("These files need a Microsoft Learn URL added manually:")
            for p in fallbacks:
                print(f"  {p.relative_to(VAULT)}")

if __name__ == "__main__":
    main()
