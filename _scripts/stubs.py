"""
Scan the enriched vault for dangling wikilink targets and plan resolution.

Produces two outcome lists:
  - alias_fix    : target is a short form of an existing note → add alias
  - stub_create  : no existing note → new file from a template

Extended over v1:
  - Alias detection tries prefix-strip for "Microsoft Purview ",
    "Microsoft Defender ", "Microsoft Entra ", "Microsoft ".
  - OVERRIDES dict hard-codes the classifications the user approved.
  - Service-plan subtype gets its own template (type:feature, category:service-plan).
  - Special product stubs (Entra Internet Access, Entra Private Access,
    Microsoft Entra Agent ID, Privileged Access Management) get tailored body.

Usage:
  python stubs.py --plan
  python stubs.py --write
"""

from __future__ import annotations

import argparse
import io
import os
import re
import sys
from pathlib import Path

# Force UTF-8 stdout so the "→" in plan output doesn't crash cp1252 on Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

VAULT = Path("ms-kb-vault")  # run from repo root
TEMPLATES_DIR = VAULT / "90-Templates"
SKIP_DIR_PARTS = {"90-Templates", ".obsidian"}

WIKILINK_RE = re.compile(r"\[\[(\s*[^\]\s][^\]]*?)\s*\]\]")
FM_SPLIT_RE = re.compile(r"^(---\r?\n)(.*?)(\r?\n---\r?\n?)", re.DOTALL)

ALIAS_PREFIX_STRIPS = [
    "Microsoft Purview ",
    "Microsoft Defender ",
    "Microsoft Entra ",
    "Microsoft ",
]

FIELD_TARGET_TYPE = {
    "includes-products":   "product",
    "includes-features":   "feature",
    "provides":            "feature",
    "provided-by":         "product",
    "part-of":             "part_of",
    "included-in":         "license",
    "related":             "product",
    "related-features":    "feature",
    "related-suites":      "suite",
    "contains":            "product",
    "includes-licenses":   "license",
    "typical-licenses":    "license",
    "typical-products":    "product",
    "relevant-products":   "product",
    "common-licenses":     "license",
    "uses-products":       "product",
    "suggested-licenses":  "license",
    "compatible-addons":   "license",
    "step-up":             "license",
    "step-down":           "license",
    "best-for-roles":      "role",
    "best-for-industries": "industry",
    "prerequisites":       "license_or_product",
}

SUITE_NAMES = {
    "Microsoft 365", "Dynamics 365", "Microsoft Azure", "Microsoft Copilot",
    "Microsoft Power Platform", "Microsoft Security", "Power Platform",
}

# Explicit classification overrides keyed by target name.
# Value = dict(type=..., folder=..., alias_of=..., category=..., part_of=..., included_in=..., body_note=...)
OVERRIDES = {
    # --- Entra product triplet (was mis-classified as features in v1)
    "Entra Internet Access": {
        "type": "product", "folder": "20-Products/Security",
        "part_of": "Entra Suite", "included_in": ["Entra Suite"],
    },
    "Entra Private Access": {
        "type": "product", "folder": "20-Products/Security",
        "part_of": "Entra Suite", "included_in": ["Entra Suite"],
    },
    # Canonical: "Microsoft Entra Agent ID"; "Entra Agent ID" aliased to it
    "Microsoft Entra Agent ID": {
        "type": "product", "folder": "20-Products/Security",
        "part_of": "Microsoft Agent 365",
        "extra_aliases": ["Entra Agent ID"],
    },
    "Entra Agent ID": {"skip_stub": True, "alias_of": "Microsoft Entra Agent ID"},

    # --- User re-classifications of my v1 guesses
    "Microsoft Syntex":                 {"type": "product",  "folder": "20-Products/M365"},
    "Anthropic Claude in Copilot":      {"type": "feature",  "folder": "30-Features"},
    "Customer Lockbox":                 {"type": "feature",  "folder": "30-Features"},
    "DAX Copilot":                      {"type": "product",  "folder": "20-Products/Copilot-and-Agents"},
    "Premium Encryption with Customer Key": {"type": "feature", "folder": "30-Features"},
    "Privileged Access Management":     {
        "type": "feature", "folder": "30-Features",
        "body_note": ("This is Microsoft 365 PAM — time-bound elevation for privileged tasks in "
                       "Exchange Online / Office 365. NOT Entra Privileged Identity Management "
                       "([[Privileged Identity Management]]), which is the Entra-ID-scoped PIM "
                       "for Azure / Microsoft 365 admin roles. Different products, different scopes."),
    },
    "Windows 11 Enterprise":            {"type": "product",  "folder": "20-Products/Windows"},
    "Work IQ":                          {"type": "feature",  "folder": "30-Features"},

    # --- Standalone Teams SKUs (products, not service plans)
    "Microsoft Teams Essentials":       {"type": "product",  "folder": "20-Products/M365"},
    "Microsoft Teams Enterprise":       {"type": "product",  "folder": "20-Products/M365"},

    # --- Service plans
    "Exchange Online Plan 1":           {"type": "service-plan", "folder": "30-Features/Service-Plans",
                                          "parent": "Exchange Online", "tier": "Plan 1"},
    "Exchange Online Plan 2":           {"type": "service-plan", "folder": "30-Features/Service-Plans",
                                          "parent": "Exchange Online", "tier": "Plan 2"},
    "SharePoint Online Plan 1":         {"type": "service-plan", "folder": "30-Features/Service-Plans",
                                          "parent": "SharePoint Online", "tier": "Plan 1"},
    "SharePoint Online Plan 2":         {"type": "service-plan", "folder": "30-Features/Service-Plans",
                                          "parent": "SharePoint Online", "tier": "Plan 2"},
    "OneDrive for Business Plan 1":     {"type": "service-plan", "folder": "30-Features/Service-Plans",
                                          "parent": "OneDrive for Business", "tier": "Plan 1"},
    "OneDrive for Business Plan 2":     {"type": "service-plan", "folder": "30-Features/Service-Plans",
                                          "parent": "OneDrive for Business", "tier": "Plan 2"},
    "Microsoft Intune Plan 1":          {"type": "service-plan", "folder": "30-Features/Service-Plans",
                                          "parent": "Microsoft Intune", "tier": "Plan 1"},
    "Microsoft Entra ID P1":            {"type": "service-plan", "folder": "30-Features/Service-Plans",
                                          "parent": "Microsoft Entra ID", "tier": "P1"},
    "Microsoft Entra ID P2":            {"type": "service-plan", "folder": "30-Features/Service-Plans",
                                          "parent": "Microsoft Entra ID", "tier": "P2"},

    # --- HoloLens placement (v1 put it in 20-Products/Devices; confirm)
    "HoloLens":                         {"type": "product",  "folder": "20-Products/Devices"},

    # --- Microsoft Defender for Business Servers (v1 misplaced as license)
    "Microsoft Defender for Business Servers": {
        "type": "license", "folder": "40-Licensing/Add-Ons",
    },
}

# -----------------------------------------------------------------------------
# FM helpers
# -----------------------------------------------------------------------------

def split_fm(text):
    m = FM_SPLIT_RE.match(text)
    if not m:
        return None, None, None, text
    return m.group(1), m.group(2), m.group(3), text[m.end():]

def parse_aliases(fm_text):
    m = re.search(r"^aliases:\s*(.+?)\s*$", fm_text, re.MULTILINE)
    if not m:
        return []
    raw = m.group(1)
    if raw.startswith("["):
        inner = raw.strip("[]")
        return [a.strip().strip("\"'") for a in inner.split(",") if a.strip()]
    return []

def get_fm_field(fm_text, key):
    m = re.search(rf"^{re.escape(key)}:\s*(.+?)\s*$", fm_text, re.MULTILINE)
    return m.group(1).strip() if m else None

def parse_typed_field_values(fm_text):
    out = {}
    lines = fm_text.split("\n")
    current_field = None
    for line in lines:
        if not line:
            current_field = None
            continue
        m = re.match(r"^([A-Za-z_][\w-]*)\s*:\s*(.*)$", line)
        if m and not line.startswith(" "):
            key = m.group(1)
            inline = m.group(2).strip()
            if key in FIELD_TARGET_TYPE:
                current_field = key
                out.setdefault(key, [])
                for lm in WIKILINK_RE.finditer(inline):
                    out[key].append(lm.group(1))
            else:
                current_field = None
            continue
        if current_field:
            lm = WIKILINK_RE.search(line)
            if lm:
                out[current_field].append(lm.group(1))
    return out

def iter_vault_files():
    for root, _, files in os.walk(VAULT):
        parts = Path(root).parts
        if any(p in SKIP_DIR_PARTS for p in parts):
            continue
        for f in files:
            if f.endswith(".md"):
                yield Path(root) / f

def scan_vault():
    note_stems = set()
    alias_to_stem = {}
    target_sources = {}
    for p in iter_vault_files():
        note_stems.add(p.stem)
        text = p.read_text(encoding="utf-8")
        fm_open, fm_text, fm_close, body = split_fm(text)
        if fm_text is None:
            continue
        source_type = get_fm_field(fm_text, "type")
        for al in parse_aliases(fm_text):
            alias_to_stem[al] = p.stem
        typed = parse_typed_field_values(fm_text)
        for field, values in typed.items():
            for v in values:
                target = v.split("|", 1)[0].strip()
                target_sources.setdefault(target, []).append((field, p.stem, source_type))
    return note_stems, alias_to_stem, target_sources

# -----------------------------------------------------------------------------
# Alias detection — extended prefix strip
# -----------------------------------------------------------------------------

def find_alias_candidate(target, note_stems):
    """If target is a short form of some existing note stem, return that stem."""
    # Forward: does "<prefix><target>" exist as a stem?
    for prefix in ALIAS_PREFIX_STRIPS:
        cand = prefix + target
        if cand in note_stems:
            return cand
    return None

# -----------------------------------------------------------------------------
# Inference (fallback only — OVERRIDES win when present)
# -----------------------------------------------------------------------------

def infer_target_type(target, sources):
    votes = {}
    for field, _src_stem, _src_type in sources:
        tt = FIELD_TARGET_TYPE.get(field)
        if tt == "part_of":
            tt = "suite" if target in SUITE_NAMES else "product"
        elif tt == "license_or_product":
            tt = "license" if re.search(
                r"\b(E[0-9]|F[0-9]|P[12]|Plan [12]|Premium|Standard|Basic)\b",
                target) else "product"
        votes[tt] = votes.get(tt, 0) + 1
    return max(votes.items(), key=lambda kv: kv[1])[0]

def infer_product_subfolder(name, sources):
    patterns = [
        (re.compile(r"^(Microsoft Defender|Microsoft Sentinel|Microsoft Purview|Microsoft Entra|Microsoft Intune)(\s|$)"), "Security"),
        (re.compile(r"^(Entra |Purview |Defender |Sentinel|Intune )"), "Security"),
        (re.compile(r"^(Microsoft 365 Copilot|Copilot |GitHub Copilot|Microsoft Copilot|Agent |.*Agent$)"), "Copilot-and-Agents"),
        (re.compile(r"^(Dynamics 365|Microsoft Cloud for)"), "D365"),
        (re.compile(r"^(Power |Microsoft Power)"), "Power-Platform"),
        (re.compile(r"^(Azure )"), "Azure"),
        (re.compile(r"^(Microsoft Teams|SharePoint|OneDrive|Exchange|Microsoft (Word|Excel|PowerPoint|Outlook|OneNote|Loop|Stream|Search|Graph|Clipchamp|Bookings|Forms|Planner|Lists|Whiteboard|Viva|Publisher|Access|Mesh|Syntex|Configuration Manager)|Viva )"), "M365"),
        (re.compile(r"^HoloLens"), "Devices"),
    ]
    for rx, folder in patterns:
        if rx.search(name):
            return folder
    return "UNKNOWN"

def infer_license_subfolder(name):
    if re.match(r"^Microsoft 365 (Business|Apps)", name):
        return "M365-Business"
    if re.match(r"^Microsoft 365 (E[0-9]|F[0-9])", name):
        return "M365-Enterprise"
    if re.match(r"^Office 365 ", name):
        return "Office-365"
    if re.match(r"^Dynamics 365 ", name):
        return "D365"
    if re.match(r"^Azure ", name):
        return "Azure"
    return "Add-Ons"

# -----------------------------------------------------------------------------
# Plan
# -----------------------------------------------------------------------------

def build_plan(note_stems, alias_to_stem, target_sources):
    plan = {"alias_fix": [], "stub_create": []}

    for target, sources in sorted(target_sources.items()):
        # Already resolves?
        if target in note_stems or target in alias_to_stem:
            continue

        # Explicit skip (duplicates pointing at a canonical)
        ov = OVERRIDES.get(target, {})
        if ov.get("skip_stub"):
            # Record it as an alias fix (onto the canonical note, even if that
            # canonical note is itself a stub we're about to create)
            plan["alias_fix"].append({
                "target": target,
                "add_to_note": ov["alias_of"],
                "sources": sources,
                "note_may_not_exist_yet": ov["alias_of"] not in note_stems,
            })
            continue

        # Extended short-form detection (before override lookup, so we catch
        # Purview/Defender/Entra short forms automatically)
        cand = find_alias_candidate(target, note_stems)
        if cand:
            plan["alias_fix"].append({
                "target": target, "add_to_note": cand, "sources": sources,
                "note_may_not_exist_yet": False,
            })
            continue

        # If OVERRIDE has a placement, use it verbatim.
        if ov:
            plan["stub_create"].append({
                "target": target,
                "inferred_type": ov["type"],
                "folder": ov["folder"],
                "sources": sources,
                "override": ov,
            })
            continue

        # Fallback: infer
        inferred = infer_target_type(target, sources)
        if inferred == "product":
            sub = infer_product_subfolder(target, sources)
            folder = f"20-Products/{sub}"
        elif inferred == "feature":
            folder = "30-Features"
        elif inferred == "license":
            folder = f"40-Licensing/{infer_license_subfolder(target)}"
        elif inferred == "role":
            folder = "50-Roles"
        elif inferred == "industry":
            folder = "60-Industries"
        elif inferred == "architecture":
            folder = "70-Architectures"
        elif inferred == "suite":
            folder = "10-Suites"
        else:
            folder = "UNKNOWN"
        plan["stub_create"].append({
            "target": target, "inferred_type": inferred, "folder": folder,
            "sources": sources, "override": {},
        })
    return plan

def print_plan(plan):
    print(f"\n=== ALIAS FIXES ({len(plan['alias_fix'])}) ===")
    for row in plan["alias_fix"]:
        flag = "  [pending stub]" if row.get("note_may_not_exist_yet") else ""
        srcs = sorted({s[1] for s in row["sources"]})
        srcs_short = ", ".join(srcs[:2]) + (f", +{len(srcs)-2}" if len(srcs) > 2 else "")
        print(f"  [[{row['target']}]]  →  alias on '{row['add_to_note']}.md'{flag}")

    from collections import defaultdict
    groups = defaultdict(list)
    for row in plan["stub_create"]:
        groups[(row["inferred_type"], row["folder"])].append(row)
    print(f"\n=== STUB CREATION ({len(plan['stub_create'])}) ===")
    for key in sorted(groups):
        t, folder = key
        print(f"\n--- {t}   →   {folder}/   ({len(groups[key])})")
        for row in groups[key]:
            extra = []
            ov = row.get("override", {})
            if ov.get("part_of"):
                extra.append(f"part-of=[[{ov['part_of']}]]")
            if ov.get("included_in"):
                extra.append(f"included-in={ov['included_in']}")
            if ov.get("extra_aliases"):
                extra.append(f"aliases+={ov['extra_aliases']}")
            if ov.get("body_note"):
                extra.append("with body disambiguation note")
            if ov.get("parent"):
                extra.append(f"parent=[[{ov['parent']}]] tier={ov['tier']}")
            extra_s = "  [" + ", ".join(extra) + "]" if extra else ""
            print(f"    [[{row['target']}]]{extra_s}")

# -----------------------------------------------------------------------------
# Writers
# -----------------------------------------------------------------------------

def read_template(t):
    mapping = {
        "product":  TEMPLATES_DIR / "Product Template.md",
        "feature":  TEMPLATES_DIR / "Feature Template.md",
        "license":  TEMPLATES_DIR / "License Template.md",
        "role":     TEMPLATES_DIR / "Role Template.md",
        "industry": TEMPLATES_DIR / "Industry Template.md",
    }
    p = mapping.get(t)
    return p.read_text(encoding="utf-8") if p and p.exists() else None

def find_note_path(stem):
    for p in iter_vault_files():
        if p.stem == stem:
            return p
    return None

def parent_product_url(parent_stem):
    p = find_note_path(parent_stem)
    if not p:
        return None
    text = p.read_text(encoding="utf-8")
    _, fm_text, _, _ = split_fm(text)
    if not fm_text:
        return None
    return get_fm_field(fm_text, "url")

def make_service_plan_content(target, ov):
    parent = ov["parent"]
    tier = ov["tier"]
    url = parent_product_url(parent)
    url_line = f"- [Service description]({url})" if url else "- [Service description]()"
    return f"""---
type: feature
category: service-plan
aliases: []
provided-by:
  - "[[{parent}]]"
tags: [feature, service-plan]
---

# {target}

> TODO: fill in tier-specific details.

## What it is

The {tier} tier of [[{parent}]].

## Part of

- ⬆ Product: [[{parent}]]

## Included in licenses

<!-- Populated by enrich.py from reverse links. -->

## External links

{url_line}
"""

def make_product_content(target, ov):
    """Custom product stub that honours override fields."""
    parts = ["---", "type: product"]
    # suite if the override hints one
    if "part_of" in ov and ov["part_of"] in SUITE_NAMES:
        pass  # suite frontmatter not inferred
    parts.append("aliases: " + (f"[{', '.join(ov.get('extra_aliases', []))}]" if ov.get("extra_aliases") else "[]"))
    tags = ["product"]
    if "Security" in ov.get("folder", ""):
        tags.append("security")
    if "Windows" in ov.get("folder", ""):
        tags.append("windows")
    parts.append(f"tags: [{', '.join(tags)}]")
    if ov.get("part_of"):
        parts.append("part-of:")
        parts.append(f'  - "[[{ov["part_of"]}]]"')
    if ov.get("included_in"):
        parts.append("included-in:")
        for x in ov["included_in"]:
            parts.append(f'  - "[[{x}]]"')
    parts.append("---")
    parts.append("")
    parts.append(f"# {target}")
    parts.append("")
    parts.append("> TODO: stub.")
    parts.append("")
    parts.append("## What it is")
    parts.append("")
    parts.append("TODO.")
    parts.append("")
    parts.append("## Part of")
    parts.append("")
    if ov.get("part_of"):
        parts.append(f"- ⬆ [[{ov['part_of']}]]")
    else:
        parts.append("- ⬆ Suite: [[ ]]")
    parts.append("")
    parts.append("## Provides these features")
    parts.append("")
    parts.append("- TODO")
    parts.append("")
    parts.append("## Included in licenses")
    parts.append("")
    if ov.get("included_in"):
        for x in ov["included_in"]:
            parts.append(f"- 🎫 [[{x}]]")
    else:
        parts.append("- TODO")
    parts.append("")
    parts.append("## External links")
    parts.append("")
    parts.append("- TODO")
    parts.append("")
    return "\n".join(parts)

def make_generic_content(target, inferred_type, ov):
    tmpl = read_template(inferred_type)
    if tmpl:
        content = tmpl.replace("{{title}}", target)
        # Replace the first blockquote line (template tagline) with a TODO marker.
        content = re.sub(r"^>\s*.+$", "> TODO: stub.",
                         content, count=1, flags=re.MULTILINE)
        # Strip empty scalar frontmatter fields the template leaves blank
        # (suite:, category:, url: with no value). Only touches lines inside
        # the frontmatter block.
        fm_open, fm_text, fm_close, body = split_fm(content)
        if fm_text is not None:
            cleaned_fm_lines = []
            for ln in fm_text.split("\n"):
                if re.match(r"^(suite|category|url):\s*$", ln):
                    continue
                cleaned_fm_lines.append(ln)
            content = fm_open + "\n".join(cleaned_fm_lines) + fm_close + body
        # Neutralize empty wikilink placeholders `[[ ]]` everywhere in the body
        # so the next enrich pass doesn't extract whitespace-only targets.
        # Only apply to the body (after frontmatter) to leave frontmatter intact.
        fm_open2, fm_text2, fm_close2, body2 = split_fm(content)
        if fm_text2 is not None:
            body2 = re.sub(r"\[\[\s*\]\]", "TODO", body2)
            content = fm_open2 + fm_text2 + fm_close2 + body2
    else:
        content = f"---\ntype: {inferred_type}\naliases: []\ntags: [{inferred_type}]\n---\n\n# {target}\n\n> TODO: stub.\n"
    if ov.get("body_note"):
        content = content.rstrip("\n") + "\n\n## Note\n\n" + ov["body_note"] + "\n"
    return content

def make_stub_content(target, inferred_type, ov):
    if inferred_type == "service-plan":
        return make_service_plan_content(target, ov)
    if inferred_type == "product" and ov:
        return make_product_content(target, ov)
    return make_generic_content(target, inferred_type, ov)

def add_alias_to_note(note_stem, alias):
    p = find_note_path(note_stem)
    if not p:
        return False, "note-not-found"
    text = p.read_text(encoding="utf-8")
    fm_open, fm_text, fm_close, body = split_fm(text)
    if fm_text is None:
        return False, "no-frontmatter"
    m = re.search(r"^(aliases:\s*)(.+?)\s*$", fm_text, re.MULTILINE)
    if m:
        raw = m.group(2).strip()
        if raw == "[]" or raw == "":
            new_raw = f"[{alias}]"
        elif raw.startswith("["):
            inner = raw.strip("[]").strip()
            if alias in [a.strip() for a in inner.split(",")]:
                return False, "already-present"
            new_raw = f"[{inner}, {alias}]" if inner else f"[{alias}]"
        else:
            return False, "block-style-aliases-unhandled"
        new_fm = fm_text[:m.start(2)] + new_raw + fm_text[m.end(2):]
    else:
        new_fm = re.sub(r"(^type:.*?\n)", rf"\1aliases: [{alias}]\n",
                        fm_text, count=1, flags=re.MULTILINE)
    p.write_text(fm_open + new_fm + fm_close + body, encoding="utf-8", newline="")
    return True, "added"

# -----------------------------------------------------------------------------
# CLI
# -----------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--regenerate", action="store_true",
                    help="Delete planned stub files that still contain the TODO marker, then re-create.")
    args = ap.parse_args()

    # --regenerate: walk the filesystem BEFORE scanning/planning, so that
    # fresh-from-template stubs don't get filtered out as "already resolved".
    STUB_MARKERS = [
        "> TODO: stub.",
        "> TODO: fill in tier-specific details.",
        "> One-line elevator pitch.",
        "> One-line description of the capability.",
        "> Quick description of who it's for.",
    ]
    if args.regenerate:
        n_deleted = 0
        for p in iter_vault_files():
            text = p.read_text(encoding="utf-8", errors="replace")
            if any(m in text for m in STUB_MARKERS):
                p.unlink()
                n_deleted += 1
        print(f"stubs deleted (for regeneration): {n_deleted}")

    note_stems, alias_to_stem, target_sources = scan_vault()
    plan = build_plan(note_stems, alias_to_stem, target_sources)

    if args.plan or not args.write:
        print_plan(plan)
        return

    # --write: order matters — create stubs FIRST so alias targets exist.
    n_stub = 0
    for row in plan["stub_create"]:
        if row["folder"] == "UNKNOWN":
            continue
        folder = VAULT / row["folder"]
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / f"{row['target']}.md"
        if path.exists():
            continue
        content = make_stub_content(row["target"], row["inferred_type"], row.get("override", {}))
        path.write_text(content, encoding="utf-8", newline="")
        n_stub += 1

    n_alias = 0
    for row in plan["alias_fix"]:
        ok, _reason = add_alias_to_note(row["add_to_note"], row["target"])
        if ok:
            n_alias += 1
    print(f"stubs created: {n_stub}")
    print(f"aliases added: {n_alias}")

if __name__ == "__main__":
    main()
