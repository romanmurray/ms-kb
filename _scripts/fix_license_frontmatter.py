"""
Rewrite license-note frontmatter so each entry lands in the right typed array.

For every license-type note:
  - Resolve each entry in includes-licenses / includes-products / includes-features
    to its canonical basename and target type.
  - Move:
      license-typed entries  -> includes-licenses
      product-typed entries  -> includes-products
      feature-typed entries  -> includes-features
  - Use the canonical bare wikilink form ([[Name]]), dropping aliased ([[Name|Display]])
    entries when a canonical form for the same target already exists.
  - Dedupe within each array.

Skips ambiguous targets (basenames that exist as both product and license — dual notes).
Those entries are kept in their original array unchanged.

Order-preserving within each array (relative order of kept entries is stable).
Idempotent.
"""

from __future__ import annotations

import os
import re
from collections import defaultdict
from pathlib import Path

VAULT = Path("ms-kb-vault")  # run from repo root
LICENSE_ROOT = VAULT / "40-Licensing"
SKIP_DIR_PARTS = {"90-Templates", ".obsidian", "_archive"}

FM_SPLIT_RE = re.compile(r"^(---\r?\n)(.*?)(\r?\n---\r?\n?)", re.DOTALL)
TYPE_RE = re.compile(r"^type:\s*(.+?)\s*$", re.MULTILINE)
ALIASES_INLINE_RE = re.compile(r"^aliases:\s*\[(.*?)\]\s*$", re.MULTILINE)
WIKILINK_RE = re.compile(r"\[\[\s*([^\]\|]+?)\s*(?:\|([^\]]*))?\]\]")


def walk_notes():
    for root, dirs, files in os.walk(VAULT):
        parts = set(root.split(os.sep))
        if parts & SKIP_DIR_PARTS:
            continue
        for f in files:
            if f.endswith(".md"):
                yield Path(root) / f


def build_index():
    types_by_basename: dict[str, set[str]] = defaultdict(set)
    alias_to_basename: dict[str, str] = {}
    type_by_path: dict[Path, str] = {}
    for p in walk_notes():
        text = p.read_text(encoding="utf-8", errors="replace")
        m = FM_SPLIT_RE.match(text)
        if not m:
            continue
        fm = m.group(2)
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


def resolve(target, types_by_basename, alias_to_basename):
    if target in types_by_basename:
        return target, types_by_basename[target]
    if target in alias_to_basename:
        canon = alias_to_basename[target]
        return canon, types_by_basename.get(canon, set())
    return None, set()


def parse_array_block(fm_text: str, field: str) -> tuple[int, int, list[str]]:
    """Return (start_line_idx, end_line_idx_exclusive, raw_bullet_lines).
    end_line_idx is the line AFTER the last bullet of this field."""
    lines = fm_text.split("\n")
    start = None
    end = None
    bullets = []
    for i, line in enumerate(lines):
        if line.startswith(f"{field}:"):
            start = i
            continue
        if start is not None and end is None:
            stripped_line = line.strip()
            if stripped_line.startswith("-"):
                bullets.append(line)
            elif re.match(r"^[A-Za-z_][\w-]*\s*:", line):
                end = i
                break
            elif stripped_line == "":
                end = i
                break
    if start is None:
        return -1, -1, []
    if end is None:
        end = len(lines)
    return start, end, bullets


def parse_bullets_to_targets(bullet_lines: list[str]) -> list[str]:
    """Each bullet line should contain one wikilink. Return the wikilink target."""
    targets = []
    for line in bullet_lines:
        wl = WIKILINK_RE.search(line)
        if wl:
            targets.append(wl.group(1).strip())
    return targets


def serialize_array(field: str, targets: list[str]) -> list[str]:
    if not targets:
        return []
    out = [f"{field}:"]
    for t in targets:
        out.append(f'  - "[[{t}]]"')
    return out


def process_file(path: Path, types_by_basename, alias_to_basename) -> dict:
    text = path.read_text(encoding="utf-8")
    m = FM_SPLIT_RE.match(text)
    if not m:
        return {"changed": False, "reason": "no frontmatter"}
    fm_open = m.group(1)
    fm_text = m.group(2)
    fm_close = m.group(3)
    body = text[m.end():]

    le = "\r\n" if "\r\n" in fm_text else "\n"
    fm_lines = fm_text.split(le)

    fields_in_order = ["includes-licenses", "includes-products", "includes-features"]
    field_blocks = {}
    for fld in fields_in_order:
        s, e, bullets = parse_array_block(fm_text, fld)
        if s != -1:
            targets = parse_bullets_to_targets(bullets)
            field_blocks[fld] = {"start": s, "end": e, "targets": targets}

    if not field_blocks:
        return {"changed": False, "reason": "no relevant fields"}

    canonical_to_target_type: dict[str, set[str]] = {}
    canonical_order: list[str] = []
    skipped_unresolved = []

    for fld in ("includes-products", "includes-features", "includes-licenses"):
        if fld not in field_blocks:
            continue
        for t in field_blocks[fld]["targets"]:
            canon, ttypes = resolve(t, types_by_basename, alias_to_basename)
            if canon is None:
                skipped_unresolved.append((fld, t))
                if t not in canonical_order:
                    canonical_order.append(t)
                canonical_to_target_type.setdefault(t, set())
                continue
            if canon not in canonical_order:
                canonical_order.append(canon)
            canonical_to_target_type[canon] = ttypes

    new_buckets: dict[str, list[str]] = {
        "includes-licenses": [],
        "includes-products": [],
        "includes-features": [],
    }

    for canon in canonical_order:
        ttypes = canonical_to_target_type.get(canon, set())
        if "license" in ttypes and "product" not in ttypes and "feature" not in ttypes:
            new_buckets["includes-licenses"].append(canon)
        elif "product" in ttypes and "license" not in ttypes and "feature" not in ttypes:
            new_buckets["includes-products"].append(canon)
        elif "feature" in ttypes and "license" not in ttypes and "product" not in ttypes:
            new_buckets["includes-features"].append(canon)
        elif "product" in ttypes and "license" in ttypes:
            origin = None
            for fld in ("includes-products", "includes-features", "includes-licenses"):
                if fld in field_blocks and canon in field_blocks[fld]["targets"]:
                    origin = fld
                    break
            target_field = origin or "includes-products"
            new_buckets[target_field].append(canon)
        else:
            origin = None
            for fld in ("includes-products", "includes-features", "includes-licenses"):
                if fld in field_blocks and canon in field_blocks[fld]["targets"]:
                    origin = fld
                    break
            (origin or "includes-products")
            new_buckets[origin or "includes-products"].append(canon)

    blocks_sorted = sorted(field_blocks.items(), key=lambda kv: kv[1]["start"])
    insert_at = blocks_sorted[0][1]["start"]

    to_remove = set()
    for fld, info in field_blocks.items():
        for i in range(info["start"], info["end"]):
            to_remove.add(i)

    desired_order = ["includes-licenses", "includes-products", "includes-features"]
    new_block_lines: list[str] = []
    for fld in desired_order:
        new_block_lines.extend(serialize_array(fld, new_buckets[fld]))

    new_fm_lines: list[str] = []
    inserted = False
    for i, line in enumerate(fm_lines):
        if i in to_remove:
            if not inserted and i == insert_at:
                new_fm_lines.extend(new_block_lines)
                inserted = True
            continue
        new_fm_lines.append(line)
    if not inserted:
        new_fm_lines.extend(new_block_lines)

    new_fm_text = le.join(new_fm_lines)

    if new_fm_text == fm_text:
        return {"changed": False, "reason": "no diff"}

    new_text = fm_open + new_fm_text + fm_close + body
    path.write_text(new_text, encoding="utf-8")

    summary = {
        "changed": True,
        "licenses": new_buckets["includes-licenses"],
        "products": new_buckets["includes-products"],
        "features": new_buckets["includes-features"],
        "unresolved": skipped_unresolved,
    }
    return summary


def main():
    types_by_basename, alias_to_basename, type_by_path = build_index()
    license_paths = sorted(p for p, t in type_by_path.items() if t == "license"
                           and LICENSE_ROOT in p.parents)

    changed = 0
    for p in license_paths:
        result = process_file(p, types_by_basename, alias_to_basename)
        if result.get("changed"):
            changed += 1
            rel = p.relative_to(VAULT)
            print(f"{rel}")
            print(f"  licenses: {result['licenses']}")
            print(f"  products: {len(result['products'])} entries")
            print(f"  features: {len(result['features'])} entries")
            if result["unresolved"]:
                print(f"  unresolved: {result['unresolved']}")
    print()
    print(f"Changed {changed} of {len(license_paths)} license notes")


if __name__ == "__main__":
    main()
