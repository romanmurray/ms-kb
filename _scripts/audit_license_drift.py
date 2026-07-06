"""
Audit license-note frontmatter drift.

For every license-typed note, classify each wikilink in
`includes-products:` and `includes-features:` by the actual `type:` of
the resolved target note. Flag:
  - target type mismatches (license/feature in includes-products,
    license/product in includes-features)
  - alias duplicates (same target listed twice under different names)
  - cross-array duplicates (same target in both arrays)
  - unresolved targets (wikilink doesn't match any note basename or alias)

One-shot read-only audit; prints a grouped table to stdout.
"""

from __future__ import annotations

import os
import re
from collections import defaultdict
from pathlib import Path

VAULT = Path("ms-kb-vault")  # run from repo root
SKIP_DIR_PARTS = {"90-Templates", ".obsidian", "_archive"}

FM_RE = re.compile(r"^---\r?\n(.*?)\r?\n---", re.DOTALL)
TYPE_RE = re.compile(r"^type:\s*(.+?)\s*$", re.MULTILINE)
ALIASES_INLINE_RE = re.compile(r"^aliases:\s*\[(.*?)\]\s*$", re.MULTILINE)
WIKILINK_RE = re.compile(r"\[\[\s*([^\]\|]+?)\s*(?:\|[^\]]*)?\]\]")


def walk_notes():
    for root, dirs, files in os.walk(VAULT):
        parts = set(root.split(os.sep))
        if parts & SKIP_DIR_PARTS:
            continue
        for f in files:
            if f.endswith(".md"):
                yield Path(root) / f


def parse_fm(text: str) -> str | None:
    m = FM_RE.match(text)
    return m.group(1) if m else None


def parse_typed_array(fm: str, field: str) -> list[str]:
    """Extract wikilink targets from a YAML list field like:
        includes-products:
          - "[[Microsoft Word]]"
          - "[[SomeNote|Display]]"
    Returns canonical (un-aliased) link targets.
    """
    pattern = re.compile(
        rf"^{re.escape(field)}:\s*\n((?:[ \t]+-.*\n?)+)", re.MULTILINE
    )
    m = pattern.search(fm)
    if not m:
        return []
    block = m.group(1)
    targets = []
    for line in block.split("\n"):
        line = line.strip()
        if not line.startswith("-"):
            continue
        for wl in WIKILINK_RE.finditer(line):
            targets.append(wl.group(1).strip())
    return targets


def build_index():
    """basename -> set of types (handles product/license dual-notes),
    alias -> basename."""
    types_by_basename: dict[str, set[str]] = defaultdict(set)
    alias_to_basename: dict[str, str] = {}
    type_by_path: dict[Path, str] = {}
    for p in walk_notes():
        text = p.read_text(encoding="utf-8", errors="replace")
        fm = parse_fm(text)
        if not fm:
            continue
        tm = TYPE_RE.search(fm)
        if not tm:
            continue
        t = tm.group(1).strip()
        basename = p.stem
        types_by_basename[basename].add(t)
        type_by_path[p] = t
        am = ALIASES_INLINE_RE.search(fm)
        if am:
            for raw in am.group(1).split(","):
                a = raw.strip().strip('"').strip("'")
                if a:
                    alias_to_basename[a] = basename
    return types_by_basename, alias_to_basename, type_by_path


def resolve(target: str, types_by_basename, alias_to_basename) -> tuple[str | None, set[str]]:
    """Return (canonical_basename, set_of_types) or (None, set()) if unresolved."""
    if target in types_by_basename:
        return target, types_by_basename[target]
    if target in alias_to_basename:
        canon = alias_to_basename[target]
        return canon, types_by_basename.get(canon, set())
    return None, set()


def audit():
    types_by_basename, alias_to_basename, type_by_path = build_index()
    license_notes = sorted(p for p, t in type_by_path.items() if t == "license")

    drift_rows = []  # (note, field, link, target_types, reason)
    dup_alias_rows = []  # (note, field, [links -> same canon])
    cross_array_rows = []  # (note, canon, in_products, in_features)
    unresolved_rows = []  # (note, field, link)

    for p in license_notes:
        rel = p.relative_to(VAULT)
        text = p.read_text(encoding="utf-8", errors="replace")
        fm = parse_fm(text) or ""
        prods = parse_typed_array(fm, "includes-products")
        feats = parse_typed_array(fm, "includes-features")

        canon_to_links_p: dict[str, list[str]] = defaultdict(list)
        canon_to_links_f: dict[str, list[str]] = defaultdict(list)

        for link in prods:
            canon, ttypes = resolve(link, types_by_basename, alias_to_basename)
            if canon is None:
                unresolved_rows.append((rel, "includes-products", link))
                continue
            canon_to_links_p[canon].append(link)
            tag = "/".join(sorted(ttypes))
            if ttypes == {"license"}:
                drift_rows.append((rel, "includes-products", link, tag, "license in products"))
            elif ttypes == {"feature"}:
                drift_rows.append((rel, "includes-products", link, tag, "feature in products"))
            # if ttypes contains both product and license (dual notes), skip — ambiguous, not drift

        for link in feats:
            canon, ttypes = resolve(link, types_by_basename, alias_to_basename)
            if canon is None:
                unresolved_rows.append((rel, "includes-features", link))
                continue
            canon_to_links_f[canon].append(link)
            tag = "/".join(sorted(ttypes))
            if ttypes == {"license"}:
                drift_rows.append((rel, "includes-features", link, tag, "license in features"))
            elif ttypes == {"product"}:
                drift_rows.append((rel, "includes-features", link, tag, "product in features"))
            elif ttypes == {"license", "product"}:
                drift_rows.append((rel, "includes-features", link, tag, "dual product/license in features"))

        for canon, links in canon_to_links_p.items():
            if len(links) > 1:
                dup_alias_rows.append((rel, "includes-products", canon, links))
        for canon, links in canon_to_links_f.items():
            if len(links) > 1:
                dup_alias_rows.append((rel, "includes-features", canon, links))

        cross = set(canon_to_links_p.keys()) & set(canon_to_links_f.keys())
        for canon in cross:
            cross_array_rows.append((rel, canon, canon_to_links_p[canon], canon_to_links_f[canon]))

    print("=" * 80)
    print(f"Scanned {len(license_notes)} license-type notes\n")

    print(f"=== TYPE MISMATCHES ({len(drift_rows)}) ===")
    affected = sorted({r[0] for r in drift_rows})
    print(f"Affected notes: {len(affected)}\n")
    by_reason = defaultdict(list)
    for row in drift_rows:
        by_reason[row[4]].append(row)
    for reason in sorted(by_reason):
        rows = by_reason[reason]
        print(f"\n--- {reason} ({len(rows)}) ---")
        for note, field, link, ttypes, _ in sorted(rows):
            print(f"  {note}  ->  [[{link}]]  (target type: {ttypes})")

    print(f"\n=== ALIAS DUPLICATES ({len(dup_alias_rows)}) ===")
    for note, field, canon, links in sorted(dup_alias_rows):
        joined = " + ".join(f"[[{l}]]" for l in links)
        print(f"  {note}  {field}  canon={canon}  ->  {joined}")

    print(f"\n=== CROSS-ARRAY DUPLICATES (same target in both products & features) ({len(cross_array_rows)}) ===")
    for note, canon, in_p, in_f in sorted(cross_array_rows):
        print(f"  {note}  canon={canon}  prods={in_p}  feats={in_f}")

    print(f"\n=== UNRESOLVED WIKILINKS ({len(unresolved_rows)}) ===")
    for note, field, link in sorted(unresolved_rows):
        print(f"  {note}  {field}  ->  [[{link}]]")

    print()
    print("=" * 80)
    print(f"SUMMARY: {len(affected)} affected notes / {len(license_notes)} license notes")
    print(f"  Type mismatches:   {len(drift_rows)}")
    print(f"  Alias duplicates:  {len(dup_alias_rows)}")
    print(f"  Cross-array dupes: {len(cross_array_rows)}")
    print(f"  Unresolved links:  {len(unresolved_rows)}")


if __name__ == "__main__":
    audit()
