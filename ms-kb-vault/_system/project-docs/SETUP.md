# Vault Setup

Start-here for a coworker. How to open the vault, what it's for, and how to read a note.

---

## What this vault is

A purpose-built [Obsidian](https://obsidian.md) knowledge base for selling and architecting Microsoft. It maps **suites → products → features → licenses → roles → industries → architectures** as interlinked notes so you can answer real VAR questions: *what's in M365 E3, how do these two SKUs differ, which add-on attaches here, what does this customer need for Zero Trust*.

It is **not** a Microsoft documentation mirror. Notes stay short and link out to Microsoft Learn for depth. The value is the connective tissue — typed links, graph view, license inclusions — not duplicated marketing copy.

---
## Required plugins

One plugin is load-bearing for reading the vault:

| Plugin | Why |
|---|---|
| **Dataview** | Queries embedded in MOCs and dashboards (e.g. "list every license that includes Defender for Endpoint"). |

Optional but recommended:

| Plugin | Why |
|---|---|
| **Supercharged Links** | Pre-configured to color wikilinks by target `type:` (product / license / feature / suite / architecture / role / industry / moc) so license-vs-product references are visually distinct in dense prose. Ships in `.obsidian/plugins/` with `data.json` pre-configured — the type-based selectors activate as soon as you enable community plugins. |
| **Metadata Menu** | Frontmatter editing UI — useful when authoring or cleaning up notes by hand. |
| **Omnisearch** | Better full-text search than the default. |
| **Advanced Tables** | Keeps Markdown tables aligned while editing. |

The plugins folder (`.obsidian/plugins/`) **ships with the vault** — enable community plugins when Obsidian asks and everything is pre-configured. The vault's content does not depend on any of them; they're reading conveniences.

Useful default hotkeys: `Ctrl+P` command palette, `Ctrl+O` quick switcher, `Ctrl+Shift+F` full-text search, `Ctrl+G` graph view, `Ctrl+Click` on a wikilink to open in a new pane.

---

## Folder structure

| Folder | What's in it |
|---|---|
| `00-MOCs/` | Maps of Content — start here for navigation |
| `10-Suites/` | Top-level product families (M365, D365, Azure, Power Platform, Security, Copilot) |
| `20-Products/` | Individual products — what they are, what features they provide |
| `30-Features/` | Cross-cutting features (Conditional Access, MFA, DLP, Sensitivity Labels) |
| `40-Licensing/` | License SKUs (M365 / O365 / D365 / Azure / Add-Ons) |
| `50-Roles/` | Personas — Information Worker, Frontline, IT Admin, Security Analyst |
| `60-Industries/` | Healthcare, FSI, Retail, Manufacturing, Government, Education, Nonprofit |
| `70-Architectures/` | Reference patterns (Zero Trust, Copilot Readiness, Hybrid Identity) |
| `80-Resources/` | Curated external links library |

Folders are for navigation, not classification. The `type:` frontmatter field is what graph view and Dataview read — folder location is just where the file lives.

---

## How to read a note

Every note has a YAML frontmatter block (between the `---` fences) and a markdown body. The frontmatter is what Obsidian's graph and Dataview see — **read it first** to understand what kind of note you're on and how it connects.

**`type:`** tells you the kind: `suite`, `product`, `feature`, `license`, `role`, `industry`, `architecture`, `moc`. Each type carries a different set of typed-link fields.

The most common typed links you'll see on a license note: `includes-products:` (products in this SKU), `includes-features:` (service plans / features in this SKU), `step-up:` (next SKU up), `compatible-addons:` (what attaches). On a product or feature: `included-in:` (which SKUs bundle it), `provides:` / `provided-by:` (the product↔feature relationship), `pillars:` (Security, EMS, etc.).

**`status:`** marks lifecycle. Notes without a `status:` are GA by default. Other values: `preview`, `ga-with-preview-components`, `retiring`, `retired`. Any sales claim against `preview` should be treated with caution.

**Symbols in body prose:** 🎫 marks a license link, ⬆ / ⬇ mark step-up / step-down paths, ⚠️ marks a retirement notice.

---

## How to find things

- **Home MOC** (`00-MOCs/🏠 Home.md`) — table of contents to every suite MOC and quick-reference comparison.
- **Quick switcher** (`Ctrl+O`) — type a SKU or product name (`M365 E3`, `Defender for Office 365 P2`) and jump straight there.
- **Graph view** (`Ctrl+G`) — the pre-configured filter groups (by type, pillar, deployment-model, `in-skus:` bundle) light up the constellation around any selection.
- **Full-text search** (`Ctrl+Shift+F`) — for anything you can't get to by name.
