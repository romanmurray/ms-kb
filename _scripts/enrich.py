"""
Enrich Obsidian vault notes with typed frontmatter link fields.

Usage:
  python enrich.py --samples            # dry-run 7 predefined sample files, print diffs
  python enrich.py --all --dry-run      # dry-run over the whole vault, print summary only
  python enrich.py --all                # write changes across the whole vault

Preserves:
  - All existing frontmatter fields (type, suite, category, aliases, tags, url, etc.)
  - Body byte-for-byte (never touches content after the closing ---)
  - Existing order of scalar frontmatter fields
  - Line endings of the body

Inserts new typed-link fields AFTER existing scalar fields but BEFORE `tags:` / `url:`.
Merges (union + dedup, order-preserving) when a typed field already exists.
Never adds empty lists.
"""

from __future__ import annotations

import argparse
import difflib
import os
import re
import sys
from pathlib import Path

VAULT = Path("ms-kb-vault")  # run from repo root
SKIP_DIR_PARTS = {"90-Templates", ".obsidian"}

# -----------------------------------------------------------------------------
# Schema: per note `type`, the ordered list of fields to add and how to source them.
# kind = 'section_links' | 'license_step' | 'license_best_for' | 'first_link_per_bullet'
#
# SURGICAL kinds (license_step, first_link_per_bullet) extract only the canonical
# wikilink per bullet and REPLACE existing frontmatter values on write — so fixes
# to the schema back-propagate across previously-enriched notes on re-run.
# Non-surgical kinds MERGE (union) with existing frontmatter values.
# -----------------------------------------------------------------------------
SCHEMA = {
    "product": [
        ("part-of",       ("section_links", ["Part of", "Underpinned by"])),
        ("provides",      ("section_links", ["Provides these features", "Provides"])),
        ("included-in",   ("section_links", ["Included in licenses"])),
        ("related",       ("first_link_per_bullet", ["Related products", "Related",
                                              "Integrates with", "Integrates with / related to",
                                              "Governance", "Common add-ons"])),
        ("prerequisites", ("first_link_per_bullet", ["Prerequisites"])),
    ],
    "feature": [
        ("provided-by",      ("section_links", ["Provided by"])),
        ("included-in",      ("section_links", ["Included in licenses"])),
        ("related-features", ("section_links", ["Related features", "Related"])),
    ],
    "license": [
        # first_link_per_bullet (surgical) keeps descriptive prose in the body
        # bullets from polluting the typed-link frontmatter — the canonical
        # target is always the FIRST wikilink in the bullet.
        ("includes-licenses",  ("first_link_per_bullet", ["Includes (licenses)"])),
        ("includes-products",  ("first_link_per_bullet", ["Includes (products)"])),
        ("includes-features",  ("first_link_per_bullet", ["Includes (features)", "Includes (key features)"])),
        # compatible-addons / step-up / step-down extract only the FIRST wikilink
        # per marker-anchored bullet so descriptive inline links in the prose
        # (e.g. "M365 E5 Security — adds [[Defender for Endpoint]]…") don't pollute
        # the typed-link frontmatter that drives Breadcrumbs / Graph Link Types.
        ("compatible-addons",  ("license_step", ["Compatible add-ons", "🎫"])),  # 🎫
        ("step-up",            ("license_step", ["Step-up paths", "⬆"])),  # ⬆
        ("step-down",          ("license_step", ["Step-up paths", "⬇"])),  # ⬇
        ("best-for-roles",     ("license_best_for", ["Best for", "Roles"])),
        ("best-for-industries",("license_best_for", ["Best for", "Industries"])),
    ],
    "suite": [
        ("contains",          ("section_links", ["Products", "Includes"])),
        ("includes-licenses", ("section_links", ["Suite-level licenses"])),
        ("related-suites",    ("section_links", ["Related"])),
    ],
    "role": [
        ("typical-licenses", ("section_links", ["Typical license stack"])),
        ("typical-products", ("section_links", ["Key products"])),
    ],
    "industry": [
        ("relevant-products", ("section_links", ["Industry-specific products"])),
        ("common-licenses",   ("section_links", ["Common license mix"])),
    ],
    "architecture": [
        ("uses-products",      ("section_links", ["Components", "Pillars → products"])),  # →
        ("suggested-licenses", ("section_links", ["Suggested licensing", "Reference SKUs"])),
    ],
    "moc": [],
}

TYPED_FIELD_NAMES = {f for rules in SCHEMA.values() for f, _ in rules}

WIKILINK_RE = re.compile(r"\[\[(\s*[^\]\s][^\]]*?)\s*\]\]")

# Co-equal wikilink separators — '/', ',', '&', or 'and' with optional whitespace.
# Two adjacent wikilinks separated by one of these are treated as co-equal canonical
# references rather than canonical-plus-prose. Plain whitespace alone doesn't qualify.
COEQUAL_SEP_RE = re.compile(r"^\s*([/,&]|and\b)\s*", re.IGNORECASE)

def extract_head_run(text, start_pos):
    """From start_pos, capture a contiguous run of co-equal wikilinks.
    Stops at the first non-coequal content (em-dash, colon, parenthetical, prose).
    Returns wikilink texts (without [[ ]])."""
    out = []
    pos = start_pos
    while pos < len(text):
        m = WIKILINK_RE.match(text, pos)
        if not m:
            break
        out.append(m.group(1))
        pos = m.end()
        sep = COEQUAL_SEP_RE.match(text[pos:])
        if not sep:
            break
        pos += sep.end()
    return out

# -----------------------------------------------------------------------------
# Frontmatter split / parse / serialize (line-oriented, preserves ordering)
# -----------------------------------------------------------------------------

FM_SPLIT_RE = re.compile(r"^(---\r?\n)(.*?)(\r?\n---\r?\n?)", re.DOTALL)

def split_frontmatter(text: str):
    m = FM_SPLIT_RE.match(text)
    if not m:
        return None, None, None, text
    return m.group(1), m.group(2), m.group(3), text[m.end():]

def detect_line_ending(fm_text: str) -> str:
    return "\r\n" if "\r\n" in fm_text else "\n"

def parse_fm_entries(fm_text: str, le: str):
    """Split frontmatter into ordered [key_or_None, [lines]] blocks.
    A block is owned by the most recent top-level `key:` line; indented
    continuation lines (list items, folded scalars) stick to it."""
    raw_lines = fm_text.split(le)
    entries = []
    current = None
    for line in raw_lines:
        if re.match(r"^[A-Za-z_][\w-]*\s*:", line):
            key = line.split(":", 1)[0].strip()
            current = [key, [line]]
            entries.append(current)
        else:
            if current is not None:
                current[1].append(line)
            else:
                # orphan line at the top (comment / blank) — keep as a no-key block
                entries.append([None, [line]])
    return entries

def extract_existing_list_values(entry_lines):
    """Return wikilink texts (without the [[ ]]) from an existing field block,
    whether stored as inline list, scalar, or block list."""
    if not entry_lines:
        return []
    first = entry_lines[0]
    _, _, inline = first.partition(":")
    inline = inline.strip()
    result = []

    if inline.startswith("[") and inline.endswith("]"):
        inner = inline[1:-1]
        for chunk in re.findall(r'"[^"]+"|\'[^\']+\'|[^,\s]+', inner):
            m = WIKILINK_RE.search(chunk)
            if m:
                result.append(m.group(1))
    elif inline and inline != "[]":
        m = WIKILINK_RE.search(inline)
        if m:
            result.append(m.group(1))

    for line in entry_lines[1:]:
        m = re.match(r"^\s*-\s+(.+?)\s*$", line)
        if m:
            mm = WIKILINK_RE.search(m.group(1))
            if mm:
                result.append(mm.group(1))
    return result

def serialize_field(key: str, values):
    lines = [f"{key}:"]
    for v in values:
        lines.append(f'  - "[[{v}]]"')
    return lines

# -----------------------------------------------------------------------------
# Section scanner
# -----------------------------------------------------------------------------

def iter_section_lines(body: str, heading_names):
    """Yield body lines that are inside any H2 whose heading text (after '## ')
    matches one of heading_names — exact match, or heading followed by a
    parenthetical annotation (e.g. 'Prerequisites (changed over time)').
    Stops when another H2 or H1 begins."""
    heading_set = set(heading_names)
    in_sec = False
    for line in body.splitlines():
        s = line.lstrip()
        if s.startswith("## "):
            heading = s[3:].strip()
            in_sec = (heading in heading_set
                      or any(heading.startswith(n + " (") for n in heading_set))
            continue
        if s.startswith("# "):
            in_sec = False
            continue
        if in_sec:
            yield line

def extract_section_links(body, heading_names):
    out = []
    for line in iter_section_lines(body, heading_names):
        for m in WIKILINK_RE.finditer(line):
            out.append(m.group(1))
    return out

def extract_license_step(body, section, marker):
    """Extract the head-run of co-equal wikilinks per marker-anchored bullet.
    Used for step-up / step-down / compatible-addons. Inline links after prose
    (em-dash, parenthetical) are descriptive, not typed-link targets — but
    co-equal links separated by '/', ',', '&', or 'and' all count
    (e.g. '[[E3]] / [[E5]]' yields both)."""
    out = []
    for line in iter_section_lines(body, [section]):
        if marker not in line:
            continue
        m = WIKILINK_RE.search(line)
        if m:
            out.extend(extract_head_run(line, m.start()))
    return out

def extract_first_link_per_bullet(body, heading_names):
    """Extract the head-run of co-equal wikilinks per bullet line (- or *).
    Used for related / prerequisites / includes-* where each bullet starts
    with the canonical target(s) and any subsequent wikilinks are prose
    (e.g. '[[Analyst Agent]] — sibling of [[Researcher]]' yields only Analyst).
    Co-equal links separated by '/', ',', '&', or 'and' all count
    (e.g. '[[Pro]] / [[Basic]]' yields both)."""
    out = []
    for line in iter_section_lines(body, heading_names):
        stripped = line.lstrip()
        if not (stripped.startswith("- ") or stripped.startswith("* ")):
            continue
        m = WIKILINK_RE.search(line)
        if m:
            out.extend(extract_head_run(line, m.start()))
    return out

def extract_license_best_for(body, section, label):
    """In '## Best for' find a bullet starting with '<label>:' and extract its links."""
    out = []
    for line in iter_section_lines(body, [section]):
        stripped = line.lstrip("-* \t").strip()
        if stripped.lower().startswith(label.lower() + ":"):
            for m in WIKILINK_RE.finditer(line):
                out.append(m.group(1))
    return out

def dedup(seq):
    seen = set()
    out = []
    for x in seq:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out

# -----------------------------------------------------------------------------
# Per-file processing
# -----------------------------------------------------------------------------

def get_type(fm_text: str):
    m = re.search(r"^type:\s*(.+?)\s*$", fm_text, re.MULTILINE)
    return m.group(1).strip() if m else None

SURGICAL_KINDS = {"license_step", "first_link_per_bullet"}

def extract_for_type(body, note_type):
    rules = SCHEMA.get(note_type, [])
    out = []
    for field, (kind, params) in rules:
        if kind == "section_links":
            vals = extract_section_links(body, params)
        elif kind == "license_step":
            vals = extract_license_step(body, params[0], params[1])
        elif kind == "license_best_for":
            vals = extract_license_best_for(body, params[0], params[1])
        elif kind == "first_link_per_bullet":
            vals = extract_first_link_per_bullet(body, params)
        else:
            vals = []
        out.append((field, kind, dedup(vals)))
    return out

def build_new_frontmatter(fm_text: str, extracted, le: str):
    entries = parse_fm_entries(fm_text, le)
    key_idx = {e[0]: i for i, e in enumerate(entries) if e[0] is not None}

    # 1. Update existing typed fields.
    #    Surgical kinds REPLACE (so schema fixes back-propagate on re-run).
    #    Non-surgical kinds MERGE (union + dedup, preserving existing values).
    for field, kind, new_vals in extracted:
        if field not in key_idx:
            continue
        if kind in SURGICAL_KINDS:
            if new_vals:
                entries[key_idx[field]][1] = serialize_field(field, new_vals)
            else:
                # Surgical extraction found nothing → strip the field entirely
                # so stale polluted frontmatter doesn't linger.
                entries[key_idx[field]] = [None, []]
        else:
            if not new_vals:
                continue
            existing = extract_existing_list_values(entries[key_idx[field]][1])
            merged = dedup(existing + new_vals)
            entries[key_idx[field]][1] = serialize_field(field, merged)

    # 2. Determine insertion index — before first `tags:` or `url:`
    insert_at = len(entries)
    for i, e in enumerate(entries):
        if e[0] in ("tags", "url"):
            insert_at = i
            break

    # 3. Insert new typed fields (in schema order) that don't already exist
    new_blocks = []
    for field, kind, new_vals in extracted:
        if not new_vals:
            continue
        if field not in key_idx:
            new_blocks.append([field, serialize_field(field, new_vals)])

    merged_entries = entries[:insert_at] + new_blocks + entries[insert_at:]

    # Filter out stripped entries (empty line lists)
    merged_entries = [e for e in merged_entries if e[1]]

    out_lines = []
    for e in merged_entries:
        out_lines.extend(e[1])
    return le.join(out_lines)

def process_file(path: Path, write: bool):
    text = path.read_text(encoding="utf-8")
    fm_open, fm_text, fm_close, body = split_frontmatter(text)
    if fm_text is None:
        return {"path": path, "skipped": "no-frontmatter"}
    note_type = get_type(fm_text)
    if not note_type:
        return {"path": path, "skipped": "no-type"}

    extracted = extract_for_type(body, note_type)
    le = detect_line_ending(fm_text)
    new_fm = build_new_frontmatter(fm_text, extracted, le)
    new_text = fm_open + new_fm + fm_close + body

    changed = new_text != text
    result = {
        "path": path,
        "type": note_type,
        "old": text,
        "new": new_text,
        "changed": changed,
        "extracted": extracted,
        "missing_sections": detect_missing_sections(body, note_type, extracted),
    }
    if write and changed:
        path.write_text(new_text, encoding="utf-8", newline="")
    return result

def detect_missing_sections(body, note_type, extracted):
    """Heuristic: section is 'expected' if schema defines it for this type;
    'missing' if none of its heading variants are present in the body AND we
    extracted nothing for that field."""
    rules = SCHEMA.get(note_type, [])
    missing = []
    for (field, (kind, params)), (_, _, vals) in zip(rules, extracted):
        if vals:
            continue
        # which headings to check?
        if kind in ("section_links", "first_link_per_bullet"):
            headings = params
        elif kind in ("license_step", "license_best_for"):
            headings = [params[0]]
        else:
            headings = []
        present = any(f"## {h}" in body for h in headings)
        if not present:
            missing.append((field, headings))
    return missing

# -----------------------------------------------------------------------------
# Walk
# -----------------------------------------------------------------------------

def iter_vault_files():
    for root, dirs, files in os.walk(VAULT):
        parts = Path(root).parts
        if any(p in SKIP_DIR_PARTS for p in parts):
            continue
        for f in files:
            if f.endswith(".md"):
                yield Path(root) / f

# -----------------------------------------------------------------------------
# CLI
# -----------------------------------------------------------------------------

SAMPLES = [
    VAULT / "20-Products" / "Copilot-and-Agents" / "Microsoft 365 Copilot.md",
]

def print_diff(path: Path, old: str, new: str):
    d = difflib.unified_diff(
        old.splitlines(keepends=True),
        new.splitlines(keepends=True),
        fromfile=f"{path.name} (before)",
        tofile=f"{path.name} (after)",
        n=3,
    )
    sys.stdout.write("".join(d))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--samples", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if args.samples:
        for p in SAMPLES:
            print(f"\n{'='*78}\n{p.relative_to(VAULT)}\n{'='*78}")
            r = process_file(p, write=False)
            if "skipped" in r:
                print(f"SKIPPED: {r['skipped']}")
                continue
            print(f"type: {r['type']}")
            print("extracted fields:")
            for f, kind, vals in r["extracted"]:
                marker = "  " if vals else "  (empty, will not be added) "
                print(f"{marker}{f} [{kind}]: {vals}")
            if r["missing_sections"]:
                print("missing-but-expected sections:")
                for field, headings in r["missing_sections"]:
                    print(f"  {field}: none of {headings} found")
            print()
            if r["changed"]:
                print_diff(r["path"], r["old"], r["new"])
            else:
                print("(no change)")
        return

    if args.all:
        summary = {
            "touched": 0,
            "unchanged": 0,
            "skipped": 0,
            "fields_added_per_type": {},
            "missing_sections_per_file": [],
        }
        all_link_targets = set()  # left side of any [[X|Y]]
        note_stems = set()
        note_aliases = set()
        for p in iter_vault_files():
            note_stems.add(p.stem)
            r = process_file(p, write=not args.dry_run)
            if "skipped" in r:
                summary["skipped"] += 1
                continue
            # capture aliases declared in frontmatter of this note
            fm_open, fm_text, fm_close, body = split_frontmatter(r["old"])
            if fm_text:
                am = re.search(r"^aliases:\s*(.+?)\s*$", fm_text, re.MULTILINE)
                if am:
                    raw = am.group(1)
                    for part in re.findall(r"[A-Za-z0-9][^,\[\]]*", raw):
                        al = part.strip().strip("\"'")
                        if al:
                            note_aliases.add(al)
            if r["changed"]:
                summary["touched"] += 1
                per_type = summary["fields_added_per_type"].setdefault(r["type"], {})
                for f, kind, vals in r["extracted"]:
                    if vals:
                        per_type[f] = per_type.get(f, 0) + 1
                        for v in vals:
                            target = v.split("|", 1)[0].strip()
                            all_link_targets.add(target)
            else:
                summary["unchanged"] += 1
            if r["missing_sections"]:
                summary["missing_sections_per_file"].append(
                    (str(p.relative_to(VAULT)), r["type"], r["missing_sections"])
                )

        print(f"\n=== SUMMARY ===")
        print(f"touched:   {summary['touched']}")
        print(f"unchanged: {summary['unchanged']}")
        print(f"skipped:   {summary['skipped']} (no frontmatter or no type)")
        print("\nfields added, by type:")
        for t in sorted(summary["fields_added_per_type"]):
            print(f"  {t}:")
            for f, n in sorted(summary["fields_added_per_type"][t].items()):
                print(f"    {f}: {n} files")
        print(f"\nfiles with expected-but-missing sections: {len(summary['missing_sections_per_file'])}")
        for rel, t, miss in summary["missing_sections_per_file"][:50]:
            fields = ", ".join(f for f, _ in miss)
            print(f"  [{t}] {rel} — missing: {fields}")
        if len(summary["missing_sections_per_file"]) > 50:
            print(f"  ... and {len(summary['missing_sections_per_file']) - 50} more")

        # Data-hygiene: dangling links + suspected synonyms
        dangling = sorted(t for t in all_link_targets
                          if t not in note_stems and t not in note_aliases)
        print(f"\ndangling link targets (no matching note file or frontmatter alias): {len(dangling)}")
        for t in dangling[:80]:
            print(f"  [[{t}]]")
        if len(dangling) > 80:
            print(f"  ... and {len(dangling) - 80} more")

        # Suspected synonym pairs: one target is the other with a "Microsoft " prefix,
        # or one is a strict space-delimited suffix of the other.
        targets = sorted(all_link_targets)
        pairs = []
        tset = set(targets)
        for t in targets:
            if t.startswith("Microsoft "):
                short = t[len("Microsoft "):]
                if short in tset:
                    pairs.append((short, t))
        print(f"\nsuspected synonym pairs (short vs 'Microsoft <short>'): {len(pairs)}")
        for a, b in pairs:
            print(f"  [[{a}]]   <->   [[{b}]]")
        return

    ap.print_help()

if __name__ == "__main__":
    main()
