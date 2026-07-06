"""Apply pillars + deployment-model frontmatter tags per ADR 001 (MB-graph-tags).

Idempotent: skips files that already carry both keys. Inserts before `aliases:`
if present, otherwise before `tags:`. Sorts multi-value lists alphabetically.

Source-of-truth: _reference/adrs/001-graph-filter-property-expansion.md
                 _reference/filter-taxonomies.md
"""
from pathlib import Path
import re
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

ROOT = Path("ms-kb-vault")  # run from repo root

# Folder defaults: pillars + deployment-model
FOLDER_DEFAULTS = {
    "20-Products/M365":              (["Office-365"],       ["cloud"]),
    "20-Products/Security":          (["Security"],         ["cloud"]),
    "20-Products/Copilot-and-Agents":(["Copilot"],          ["cloud"]),
    "20-Products/D365":              (["Dynamics-365"],     ["cloud"]),
    "20-Products/Azure":             (["Azure"],            ["cloud"]),
    "20-Products/Power-Platform":    (["Power-Platform"],   ["cloud"]),
}

# Per-note overrides keyed by filename stem (no .md). Lists must be alpha-sorted.
PRODUCT_OVERRIDES = {
    # Identity / Entra family
    "Microsoft Entra ID":                  (["EMS", "Security"],     ["cloud"]),
    "Microsoft Entra ID Protection":       (["EMS", "Security"],     ["cloud"]),
    "Microsoft Entra Suite":               (["EMS", "Security"],     ["cloud"]),
    # Intune family
    "Microsoft Intune":                    (["EMS", "Security"],     ["cloud"]),
    "Microsoft Configuration Manager":     (["EMS", "Security"],     ["hybrid", "on-prem"]),
    # Windows / on-prem
    "Active Directory":                    (["Windows"],             ["on-prem"]),
    # Defender outliers
    "Microsoft Defender for Identity":     (["Security"],            ["hybrid"]),
    "Microsoft Defender for Cloud":        (["Azure", "Security"],   ["cloud"]),
    # Azure outliers
    "Azure Arc":                           (["Azure"],               ["hybrid"]),
    "Azure Local":                         (["Azure"],               ["hybrid"]),
    "Microsoft Fabric":                    (["Azure", "Power-Platform"], ["cloud"]),
    "Azure AI Foundry":                    (["Azure", "Copilot"],    ["cloud"]),
    "Azure Information Protection":        (["EMS", "Security"],     ["cloud"]),
    # Power-Platform outliers
    "Power BI Report Server":              (["Power-Platform"],      ["hybrid", "on-prem"]),
    "Power BI":                            (["Office-365", "Power-Platform"], ["cloud"]),
}

# 30-Features/Service-Plans/ — match parent product's pillars + [cloud]
SERVICE_PLAN_TAGS = {
    "Microsoft Entra ID P1":         (["EMS", "Security"], ["cloud"]),
    "Microsoft Entra ID P2":         (["EMS", "Security"], ["cloud"]),
    "Microsoft Intune Plan 1":       (["EMS", "Security"], ["cloud"]),
    "Exchange Online Plan 1":        (["Office-365"],      ["cloud"]),
    "Exchange Online Plan 2":        (["Office-365"],      ["cloud"]),
    "SharePoint Online Plan 1":      (["Office-365"],      ["cloud"]),
    "SharePoint Online Plan 2":      (["Office-365"],      ["cloud"]),
    "OneDrive for Business Plan 1":  (["Office-365"],      ["cloud"]),
    "OneDrive for Business Plan 2":  (["Office-365"],      ["cloud"]),
}

# Architectures — deployment-model only, no pillars
ARCHITECTURE_TAGS = {
    "Modern Workplace Reference Architecture": ["cloud"],
    "Zero Trust Reference Architecture":       ["cloud"],
    "Data Estate with Microsoft Fabric":       ["cloud"],
    "Agent Governance with Agent 365":         ["cloud"],
    "Copilot Readiness Pattern":               ["cloud"],
    "Hybrid Identity with Entra Connect":      ["hybrid"],
    "Teams Phone Deployment Patterns":         ["cloud", "hybrid"],
    "Azure Landing Zones":                     ["cloud"],
}

# Files that MUST be skipped even though they live in a scope folder
SKIP_STEMS = {
    "GitHub Enterprise",              # inventory-exempt
    "Microsoft Customer Agreement",   # type: license
    "Azure Hybrid Benefit",           # type: feature outside Service-Plans
    "Azure Reservations",             # type: feature outside Service-Plans
    "Azure Savings Plan for Compute", # type: feature outside Service-Plans
    "Power Platform Connectors",      # type: feature outside Service-Plans
    "Power Platform Seeded Use Rights", # type: feature outside Service-Plans
}


def parse_frontmatter(text):
    """Return (frontmatter_lines, body_offset) — lines is list of strings without trailing newline."""
    if not text.startswith("---"):
        return None, None
    end = text.find("\n---", 3)
    if end < 0:
        return None, None
    fm = text[4:end]   # skip leading ---\n
    return fm.split("\n"), end + 4  # body starts after \n---\n


def get_field(fm_lines, key):
    """Return the value of a top-level scalar field, or None."""
    prefix = f"{key}:"
    for line in fm_lines:
        if line.startswith(prefix):
            return line[len(prefix):].strip()
    return None


def has_field(fm_lines, key):
    prefix = f"{key}:"
    return any(line.startswith(prefix) for line in fm_lines)


def insert_position(fm_lines):
    """Find index to insert new fields. Prefer before `aliases:`, else before `tags:`."""
    for i, line in enumerate(fm_lines):
        if line.startswith("aliases:"):
            return i
    for i, line in enumerate(fm_lines):
        if line.startswith("tags:"):
            return i
    return len(fm_lines)  # end of frontmatter


def folder_key(path):
    """Return the first-two-segment relative folder key for FOLDER_DEFAULTS lookup."""
    rel = path.relative_to(ROOT).as_posix()
    parts = rel.split("/")
    if parts[0] == "20-Products" and len(parts) >= 2:
        return f"20-Products/{parts[1]}"
    return None


def determine_tags(path, type_value):
    """Return (pillars_list_or_None, deployment_model_list)."""
    stem = path.stem

    # Architecture: deployment-model only
    if type_value == "architecture":
        if stem in ARCHITECTURE_TAGS:
            return None, ARCHITECTURE_TAGS[stem]
        return None, ["cloud"]  # safe default

    # Service-Plans
    rel = path.relative_to(ROOT).as_posix()
    if rel.startswith("30-Features/Service-Plans/"):
        if stem in SERVICE_PLAN_TAGS:
            return SERVICE_PLAN_TAGS[stem]
        # No mapping — skip
        return None, None

    # 20-Products/ — overrides win, then folder default
    if stem in PRODUCT_OVERRIDES:
        return PRODUCT_OVERRIDES[stem]

    fk = folder_key(path)
    if fk and fk in FOLDER_DEFAULTS:
        return FOLDER_DEFAULTS[fk]

    return None, None


def render_list(values):
    """Sorted alpha, flow-style."""
    return "[" + ", ".join(sorted(values)) + "]"


def process_file(path):
    text = path.read_text(encoding="utf-8")
    fm_lines, body_off = parse_frontmatter(text)
    if fm_lines is None:
        return ("no-frontmatter", path)

    # Skip lists
    if path.stem in SKIP_STEMS:
        return ("skip-explicit", path)

    # Inventory-exempt check
    exempt = get_field(fm_lines, "inventory-exempt")
    if exempt and exempt.lower() == "true":
        return ("skip-inventory-exempt", path)

    # Type check
    type_value = get_field(fm_lines, "type")
    if type_value not in ("product", "feature", "architecture"):
        return ("skip-wrong-type", path)

    # Service-Plans only allows feature; outside Service-Plans, feature is skipped
    rel = path.relative_to(ROOT).as_posix()
    if type_value == "feature" and not rel.startswith("30-Features/Service-Plans/"):
        return ("skip-feature-outside-service-plans", path)

    pillars, deployment = determine_tags(path, type_value)

    # If both already present, skip (idempotent)
    has_pillars = has_field(fm_lines, "pillars")
    has_deploy = has_field(fm_lines, "deployment-model")
    if (pillars is None or has_pillars) and (deployment is None or has_deploy):
        return ("already-tagged", path)

    insert_idx = insert_position(fm_lines)

    new_lines = []
    if pillars is not None and not has_pillars:
        new_lines.append(f"pillars: {render_list(pillars)}")
    if deployment is not None and not has_deploy:
        new_lines.append(f"deployment-model: {render_list(deployment)}")

    if not new_lines:
        return ("no-change", path)

    fm_lines = fm_lines[:insert_idx] + new_lines + fm_lines[insert_idx:]
    new_fm = "\n".join(fm_lines)
    body = text[body_off:]
    path.write_text(f"---\n{new_fm}\n---\n{body[1:] if body.startswith(chr(10)) else body}", encoding="utf-8")
    return ("tagged", path)


def main():
    candidates = []
    for folder in ["20-Products", "30-Features/Service-Plans", "70-Architectures"]:
        candidates.extend((ROOT / folder).rglob("*.md"))

    counts = {}
    for path in sorted(candidates):
        result, _ = process_file(path)
        counts.setdefault(result, []).append(path)

    print(f"Processed {len(candidates)} candidates\n")
    for category in ["tagged", "already-tagged", "no-change",
                     "skip-explicit", "skip-inventory-exempt",
                     "skip-wrong-type", "skip-feature-outside-service-plans",
                     "no-frontmatter"]:
        items = counts.get(category, [])
        print(f"{category}: {len(items)}")
        if category.startswith("skip") or category in ("no-frontmatter",):
            for p in items:
                print(f"  {p.relative_to(ROOT).as_posix()}")
    print()


if __name__ == "__main__":
    main()
