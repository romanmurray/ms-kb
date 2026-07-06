---
type: schema
tags: [project]
aliases: [Vault schema]
---

# Vault Schema

Reference for vault metadata plus live health checks. Covers note types, frontmatter properties per type, controlled vocabularies, naming conventions, and Dataview queries for batch close.

## Note types

| Type | What it represents | Lives in |
|---|---|---|
| `product` | A Microsoft product or service (Teams, Defender for Cloud, Azure OpenAI) | `20-Products/<pillar>/` |
| `license` | A purchasable SKU (M365 E3, Defender for Endpoint P1, Power BI Pro) | `40-Licensing/<family>/` |
| `feature` | A capability inside a product or shared across products (Conditional Access, DLP, Copilot Chat) | `30-Features/` (and `30-Features/Service-Plans/` for service-plan atoms) |
| `suite` | A bundled product family (M365 Copilot family, Entra Suite, Power Platform) — lean note, narrative lives in matching MOC | `10-Suites/` |
| `architecture` | A reference architecture or deployment pattern (Copilot Readiness, Zero Trust) | `70-Architectures/` |
| `role` | A buyer persona (Frontline Worker, Field Engineer, Knowledge Worker) | `50-Roles/` |
| `industry` | A vertical (Healthcare, Education, Government) | `60-Industries/` |
| `moc` | A Map of Content (curated index of related notes) | `00-MOCs/` and `80-Resources/` |

Folder typically matches type. Exceptions exist (e.g. a few features and architectures live under `20-Products/<pillar>/` because they're tightly tied to a product family) and are flagged with an inline cross-posting sentence in the note body.

## Frontmatter properties

### product

Always: `type`, `suite`, `category`, `pillars`, `deployment-model`, `tags`.

Usually: `aliases`, `url`.

Common: `related`, `part-of`, `in-skus` (script-generated).

Optional / when applicable: `status`, `prerequisites`, `included-in`, `vendor`, `provides`, `best-for-roles`, `best-for-industries`, `retired-date`, `replaced-by`.

### license

Always: `type`, `suite`, `aliases`, `tags`.

Usually: `sku-family`, `url`, `billing`, `price-usd`.

Common: `includes-products`, `compatible-addons`, `step-up`, `best-for-roles`, `seat-cap`, `includes-features`, `prerequisites`.

Optional / when applicable: `includes-licenses`, `step-down`, `best-for-industries`, `part-of`, `status`, `related`, `price-usd-2026-07-01`, `retired-date`, `replaced-by`.

#### license — body inline metadata (Channels & cross-agreement notes)

License notes carry inline body metadata (not frontmatter) directly under the price line:

- **`**Channels:**`** — partner-led agreements first, direct after. Standard form: `CSP/NCE, MPSA, EA (+EAS, SCE), MCA-E, Web Direct (MOSA)`. Add `, OVOVS (legacy)` for SKUs sold there. Add `, EES` for SKUs available academically (or note the academic equivalent SKU in cross-agreement notes).
- **`**Variants:**`** — With Teams / No Teams (EU/EEA, Switzerland) variants if applicable, with the no-Teams price.
- **`**Cross-agreement notes:**`** — bullet list, **only when meaningful per-agreement differences exist** (e.g. Office Server install rights only granted by EA/MPSA/OVOVS, not CSP; academic equivalent SKU; per-agreement prereq differences). Skip the line entirely if there are no differences worth flagging.

Sources for cross-agreement validation: `ms-product-terms-text/ProductTerms(MCA|MPSA|EAEASSCE|OVOVS|EES)(English)(MMDDYYYY).md`. Partner-led prio order: MCA (CSP/NCE) > MPSA > EAEASSCE (EA family) > OVOVS (legacy) > EES (academic). Direct-only agreements (MOSA, OV-ES, SS+, OL) read only when SKU-specific need arises.

### feature

Always: `type`, `tags`.

Usually: `category`, `aliases`, `provided-by`, `url`, `included-in`, `related-features`.

Common: `in-skus` (script-generated).

Service-plan atoms (`30-Features/Service-Plans/`) also carry: `pillars`, `deployment-model`.

Optional / when applicable: `status`, `suite`, `part-of`, `related`.

### suite

Always: `type`, `suite`, `aliases`, `tags`, `url`.

Optional: `includes-licenses`.

### architecture

Always: `type`, `deployment-model`, `tags`.

Usually: `aliases`, `suggested-licenses`.

Optional: `uses-products`, `url`, `suite`.

### role

Always: `type`, `aliases`, `typical-licenses`, `typical-products`, `tags`, `url`.

### industry

Always: `type`, `aliases`, `relevant-products`, `common-licenses`, `tags`, `url`.

### moc

Always: `type`, `tags`.

Optional: `suite`, `aliases`.

## Controlled vocabularies

### `pillars` (list)

Applies to: `product`, `feature` (service-plan atoms only). Hand-tagged.

Allowed values: `Office-365`, `EMS`, `Windows`, `Power-Platform`, `Security`, `Dynamics-365`, `Copilot`, `Azure`, `Server`.

Multi-pillar valid. `M365` is not a pillar — M365 SKUs bundle pillar atoms; use `in-skus` to filter to "what's in M365 E3."

### `deployment-model` (list)

Applies to: `product`, `architecture`, `feature` (service-plan atoms only). Hand-tagged.

Allowed values: `cloud`, `on-prem`, `hybrid`.

List form so multi-shape products carry every value that applies.

### `in-skus` (list)

Applies to: `product`, `feature`. **Script-generated by `_scripts/in_skus_index.py` — don't hand-edit.**

Values derived from `40-Licensing/` titles via deterministic transform: `Microsoft 365 E3` → `M365-E3`, `Office 365 E5` → `O365-E5`, etc. Re-run the script any time license bundling changes (idempotent).

## Naming conventions

### Wikilinks

- Product vs license disambiguation: `[[Teams Phone]]` = the license, `[[Microsoft Teams Phone]]` = the product. Same convention for any product+license pair. Don't alias the short name on the product note.
- `[[Microsoft Fabric]]` is intentionally tagline-only (no body content).
- First wikilink per bullet is canonical — `_scripts/enrich.py` promotes only the first link per bullet into typed-link arrays.
- No self-links.

### Aliases

Used for renamed products (Azure AD → Entra ID), shorthand forms, and common alternate names. Set in frontmatter `aliases:` list.

### File names

Spaces preserved (`Microsoft Defender for Cloud.md`). Em-dashes (—) used in titles and disambiguators where Microsoft does. No underscores.

## Health queries

Live Dataview queries for batch close. Open this note, let Dataview render, scan for surprises.

> [!note] If a query below shows raw text instead of a table, the Dataview plugin isn't enabled. Enable it in **Settings → Community plugins**.

### 1 — Notes missing external links

Each in-scope note should have at least one external link. Notes that look content-complete but fail this check are usually one Microsoft Learn URL away.

```dataview
TABLE WITHOUT ID
  file.link AS "Note",
  type AS "Type",
  file.folder AS "Folder"
FROM ""
WHERE !contains(file.path, "90-Templates")
  AND !contains(file.path, "_project")
  AND !contains(file.path, "_archive")
  AND !contains(file.path, "_scripts")
  AND type != "moc"
  AND type != "schema"
  AND type != "vision"
  AND type != "roadmap"
  AND !econtains(file.outlinks.path, "http")
  AND length(filter(file.lists, (l) => contains(l.text, "http"))) = 0
SORT file.folder ASC, file.name ASC
```

### 2 — Dangling `prerequisites:` targets

`prerequisites:` should only reference notes that exist. Broken targets either mean a typo (fix in place) or a missing stub (fix via `stubs.py --plan`).

```dataview
TABLE WITHOUT ID
  file.link AS "Note",
  prerequisites AS "Prerequisites (check each)"
FROM ""
WHERE prerequisites
  AND !contains(file.path, "90-Templates")
SORT file.name ASC
```

### 3 — Dangling `part-of:` targets

Same check, for the parent-relationship edge. Sub-products bundled in a larger SKU use `part-of:`, never `prerequisites:`.

```dataview
TABLE WITHOUT ID
  file.link AS "Note",
  part-of AS "Part of (check each)"
FROM ""
WHERE part-of
  AND !contains(file.path, "90-Templates")
SORT file.name ASC
```

### 4 — Per-folder note counts

Surface-level sanity check.

```dataview
TABLE WITHOUT ID
  rows.file.folder AS "Folder",
  length(rows) AS "Notes",
  length(filter(rows, (r) => r.type = "product")) AS "product",
  length(filter(rows, (r) => r.type = "feature")) AS "feature",
  length(filter(rows, (r) => r.type = "license")) AS "license",
  length(filter(rows, (r) => r.type = "moc")) AS "moc"
FROM ""
WHERE !contains(file.path, "90-Templates")
  AND !contains(file.path, "_project")
  AND !contains(file.path, "_archive")
  AND !contains(file.path, "_scripts")
GROUP BY file.folder
SORT rows[0].file.folder ASC
```
