"""Reverse-index license `includes-*` arrays into per-target `in-skus:` frontmatter.

Walks every `type: license` note in 40-Licensing/, transforms the license title
into a SKU ID per the 7-rule transform from ADR 001, and writes the SKU ID into
`in-skus:` on every wikilink target referenced from `includes-features:` or
`includes-products:`.

Idempotent: clears in-skus: across all feature/product notes at the start of
each run and rebuilds from scratch. Run with --dry-run to preview.

Source-of-truth: _reference/adrs/001-graph-filter-property-expansion.md
"""
import argparse
import re
import sys
import io
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

VAULT = Path("ms-kb-vault")  # run from repo root

# Folders excluded from the alias-resolution scan
SKIP_DIRS = {".obsidian", "_archive", "_project", "_reference", "90-Templates"}

# Wikilink: [[target]] or [[target|alias]]. Use raw left side for resolution.
WIKILINK_RE = re.compile(r"\[\[([^\[\]]+?)\]\]")

# 7 transform rules in order (per ADR 001 §`in-skus` (list))
def title_to_sku(title: str) -> str:
    s = title
    s = s.replace("Microsoft 365 ", "M365-")
    s = s.replace("Office 365 ", "O365-")
    s = s.replace("Dynamics 365 ", "D365-")
    s = s.replace("Enterprise Mobility + Security ", "EMS-")
    if s.startswith("Microsoft "):
        s = s[len("Microsoft "):]
    s = s.replace(" for ", "-")
    s = s.replace(" ", "-")
    return s


def split_frontmatter(text: str):
    """Return (fm_text, body_offset) or (None, None)."""
    if not text.startswith("---"):
        return None, None
    end = text.find("\n---", 3)
    if end < 0:
        return None, None
    return text[4:end], end + 4  # body starts after \n---\n


def parse_scalar(fm: str, key: str):
    m = re.search(rf"^{re.escape(key)}:\s*(.+?)\s*$", fm, re.MULTILINE)
    return m.group(1).strip() if m else None


def parse_list_field(fm: str, key: str):
    """Return list of raw entry strings (between [[ and ]] or quoted scalars).

    Handles both block (`key:\n  - "[[X]]"\n  - [[Y]]`) and flow
    (`key: [A, B]`) forms.
    """
    # Block form
    m = re.search(rf"^{re.escape(key)}:\s*\n((?:[ \t]+-.*(?:\n|$))+)", fm, re.MULTILINE)
    if m:
        block = m.group(1)
        return re.findall(r"-\s*(?:\"|')?(.+?)(?:\"|')?\s*$", block, re.MULTILINE)
    # Flow form
    m = re.search(rf"^{re.escape(key)}:\s*\[(.*?)\]\s*$", fm, re.MULTILINE)
    if m:
        items = m.group(1).split(",")
        return [it.strip().strip("\"'") for it in items if it.strip()]
    return []


def parse_aliases(fm: str):
    """Return list of alias strings declared in frontmatter."""
    return parse_list_field(fm, "aliases")


def extract_wikilink_target(raw: str) -> str | None:
    """From a string like '[[X|alias]]' or '[[X]]', return 'X'."""
    m = WIKILINK_RE.search(raw)
    if not m:
        return None
    return m.group(1).split("|", 1)[0].strip()


def iter_vault_files():
    for p in VAULT.rglob("*.md"):
        # Skip excluded top-level folders
        rel = p.relative_to(VAULT)
        if rel.parts and rel.parts[0] in SKIP_DIRS:
            continue
        yield p


def render_in_skus(skus: list[str]) -> str:
    return "in-skus: [" + ", ".join(sorted(skus)) + "]"


def scan_vault():
    """Return (all_notes, targets_by_stem, alias_to_stem).

    all_notes — every note keyed by full path (handles stem collisions like
                Microsoft 365 Copilot existing as both type:product and type:license).
    targets_by_stem — only type:feature + type:product, keyed by stem. These are
                the legitimate in-skus targets and don't collide with each other.
    alias_to_stem — built from feature/product aliases only (license aliases
                would mis-resolve includes-* references).
    """
    all_notes = {}
    targets_by_stem = {}
    alias_to_stem = {}
    for p in iter_vault_files():
        text = p.read_text(encoding="utf-8")
        fm, _ = split_frontmatter(text)
        if fm is None:
            continue
        ntype = parse_scalar(fm, "type")
        if not ntype:
            continue
        info = {"path": p, "type": ntype, "fm": fm, "stem": p.stem}
        all_notes[p] = info
        if ntype in ("feature", "product"):
            stem = p.stem
            if stem in targets_by_stem:
                # Should not happen — feature/product stems are unique
                print(f"WARNING: feature/product stem collision: {stem}", file=sys.stderr)
            targets_by_stem[stem] = info
            for al in parse_aliases(fm):
                if al and al not in alias_to_stem:
                    alias_to_stem[al] = stem
    return all_notes, targets_by_stem, alias_to_stem


def resolve(target: str, targets_by_stem: dict, alias_to_stem: dict) -> str | None:
    """Resolve a wikilink target to a canonical feature/product stem, or None
    if dangling or pointing at a non-feature/product note (e.g. license)."""
    if target in targets_by_stem:
        return target
    if target in alias_to_stem:
        return alias_to_stem[target]
    return None


def remove_in_skus(fm: str) -> str:
    """Strip any existing in-skus: line (flow form only — we never wrote block)."""
    return re.sub(r"^in-skus:\s*\[.*?\]\s*\n", "", fm, flags=re.MULTILINE)


def insert_in_skus(fm: str, line: str) -> str:
    """Insert an in-skus line. Prefer before `aliases:`, else before `tags:`,
    else at end. Preserves trailing newline structure."""
    lines = fm.split("\n")
    insert_at = None
    for i, l in enumerate(lines):
        if l.startswith("aliases:"):
            insert_at = i
            break
    if insert_at is None:
        for i, l in enumerate(lines):
            if l.startswith("tags:"):
                insert_at = i
                break
    if insert_at is None:
        insert_at = len(lines)
    lines.insert(insert_at, line)
    return "\n".join(lines)


def write_note(path: Path, fm: str, body_offset: int):
    text = path.read_text(encoding="utf-8")
    body = text[body_offset:]
    new = "---\n" + fm + ("\n" if not fm.endswith("\n") else "") + "---\n" + (body[1:] if body.startswith("\n") else body)
    path.write_text(new, encoding="utf-8")


def update_in_skus(path: Path, skus: set[str], dry_run: bool) -> str:
    """Update path's in-skus: frontmatter. Returns 'set' / 'cleared' / 'unchanged'."""
    text = path.read_text(encoding="utf-8")
    fm, body_off = split_frontmatter(text)
    if fm is None:
        return "no-frontmatter"

    # Existing value
    m = re.search(r"^in-skus:\s*\[(.*?)\]\s*$", fm, re.MULTILINE)
    existing = []
    if m:
        existing = sorted(it.strip() for it in m.group(1).split(",") if it.strip())

    new_sorted = sorted(skus)

    if existing == new_sorted:
        return "unchanged"

    new_fm = remove_in_skus(fm)
    if new_sorted:
        new_fm = insert_in_skus(new_fm, render_in_skus(new_sorted))

    if dry_run:
        return "set" if new_sorted else "cleared"

    write_note(path, new_fm, body_off)
    return "set" if new_sorted else "cleared"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true",
                    help="Print what would change; don't write.")
    args = ap.parse_args()

    all_notes, targets_by_stem, alias_to_stem = scan_vault()

    # Build mapping: target_stem -> set(sku_ids)
    # Keyed by path so two licenses with the same stem (none today, but resilient)
    # are still distinguishable. Sort by stem for deterministic walk order.
    licenses = [info for info in all_notes.values() if info["type"] == "license"]
    licenses.sort(key=lambda x: (x["stem"], str(x["path"])))

    # Initialize candidates — every feature/product gets rebuilt from scratch
    candidate_stems = set(targets_by_stem.keys())
    mapping = {s: set() for s in candidate_stems}

    coverage = {}      # sku_id -> {"features": int, "products": int}
    unresolved = []    # (license_stem, raw_target) — wikilink doesn't resolve to any feature/product
    wrong_type = []    # (license_stem, target, target_type) — resolves to license/architecture/etc.
    skipped_no_includes = []

    for lic in licenses:
        lic_stem = lic["stem"]
        sku_id = title_to_sku(lic_stem)
        coverage.setdefault(sku_id, {"features": 0, "products": 0, "license_stem": lic_stem})

        feats = parse_list_field(lic["fm"], "includes-features")
        prods = parse_list_field(lic["fm"], "includes-products")

        if not feats and not prods:
            skipped_no_includes.append(lic_stem)
            continue

        for raw in feats + prods:
            target = extract_wikilink_target(raw)
            if not target:
                continue
            resolved = resolve(target, targets_by_stem, alias_to_stem)
            if resolved is None:
                # Could be a true dangle, or could be a same-stem license reference
                # (e.g. M365 E3 includes-products: [[Office 365 E3]] resolves to the
                # license, not a product). Categorize using all_notes for clarity.
                stem_hits = [n for n in all_notes.values() if n["stem"] == target]
                if stem_hits:
                    # Resolved-but-wrong-type
                    for hit in stem_hits:
                        wrong_type.append((lic_stem, target, hit["type"]))
                else:
                    unresolved.append((lic_stem, target))
                continue
            target_type = targets_by_stem[resolved]["type"]
            mapping[resolved].add(sku_id)
            if target_type == "feature":
                coverage[sku_id]["features"] += 1
            else:
                coverage[sku_id]["products"] += 1

    # Apply updates
    counts = {"set": 0, "cleared": 0, "unchanged": 0, "no-frontmatter": 0}
    for stem in sorted(candidate_stems):
        result = update_in_skus(targets_by_stem[stem]["path"], mapping[stem], args.dry_run)
        counts[result] = counts.get(result, 0) + 1

    # ------- report -------
    print(f"=== {'DRY RUN — ' if args.dry_run else ''}I-3 REVERSE INDEX ===\n")

    print(f"Licenses scanned: {len(licenses)}")
    print(f"  with includes-* arrays: {len(licenses) - len(skipped_no_includes)}")
    print(f"  silently skipped (no includes-*): {len(skipped_no_includes)}")
    for s in skipped_no_includes:
        print(f"    - {s}")
    print()

    print(f"Candidate targets (type:feature + type:product): {len(candidate_stems)}\n")

    print(f"Per-SKU coverage:")
    for sku in sorted(coverage):
        c = coverage[sku]
        if c["features"] or c["products"]:
            print(f"  {sku:35s}  features={c['features']:3d}  products={c['products']:3d}   ({c['license_stem']})")
    print()

    print(f"Unresolved wikilink targets: {len(unresolved)}")
    for lic, t in unresolved[:50]:
        print(f"  [[{t}]]  (referenced by {lic})")
    if len(unresolved) > 50:
        print(f"  ... and {len(unresolved) - 50} more")
    print()

    print(f"Wrong-type targets (license includes-* pointing at non-feature/product): {len(wrong_type)}")
    for lic, t, tt in wrong_type[:50]:
        print(f"  [[{t}]] (type:{tt})  (referenced by {lic})")
    print()

    print(f"Write summary:")
    for k in ("set", "cleared", "unchanged", "no-frontmatter"):
        if counts.get(k):
            print(f"  {k}: {counts[k]}")


if __name__ == "__main__":
    main()
