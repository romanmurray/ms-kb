# Microsoft Knowledge Vault

A purpose-built [Obsidian](https://obsidian.md) vault, captures **Microsoft products → features → licensing → roles → industries → architectures**, all interlinked for graph-view navigation.

Open `00-MOCs/🏠 Home.md` first.

---

## Folder layout

| Folder | What's in it |
|---|---|
| `00-MOCs/` | Maps of Content — start here for navigation |
| `10-Suites/` | Top-level product families (M365, D365, Azure, Power Platform, Security, Copilot) |
| `20-Products/` | Individual products — what they are, what features they provide |
| `30-Features/` | Cross-cutting features (Conditional Access, MFA, DLP, etc.) — linked from many products and licenses |
| `40-Licensing/` | License SKUs (M365 Business / Enterprise, Office 365, Add-ons, D365, Azure) — what they include |
| `50-Roles/` | Personas: Information Worker, Frontline, Exec, IT Admin, Security Analyst, Sales, etc. |
| `60-Industries/` | Healthcare, FSI, Retail, Manufacturing, Government, Education, Nonprofit |
| `70-Architectures/` | Reference architectures (Zero Trust, Copilot Readiness, Hybrid Identity, etc.) |
| `80-Resources/` | Curated external links library |
| `90-Templates/` | Note templates |

---

## Conventions

**Frontmatter `type:`** — drives graph-view color groups. One of:

- `suite`, `product`, `feature`, `license`, `role`, `industry`, `architecture`, `moc`

**Backlink directions:**

- Products link **up** to suites, **down** to features, **sideways** to related products, **across** to licenses that include them.
- Licenses list the products and features they include.
- Features list which products provide them and which licenses include them.

**Symbols:**

- 🎫 marks a license link
- ⬆ / ⬇ mark step-up / step-down license paths
- ⬆ before "Suite:" marks the parent suite

**Aliases:** common abbreviations (AAD, MDE, MDO, BC, F&O, EMS, etc.) are set in frontmatter so `[[AAD]]` resolves to the right note.

---

## Recommended Obsidian plugins

Already-enabled core plugins (`core-plugins.json`):

- Graph view, Backlinks, Outgoing links, Tag pane, Templates, Page preview, Outline, Bookmarks, Properties, Canvas

**Suggested community plugins to install:**

- **Dataview** — query frontmatter (e.g., list every license that includes Defender for Endpoint)
- **Excalidraw** — draw architecture diagrams inline
- **Templater** — richer templates than the built-in
- **Iconize** — folder/note icons in the sidebar
- **Breadcrumbs** — explicit hierarchy navigation

---

## Graph view tip

Switch to the **global graph** and use the color groups already defined in `graph.json`:

- 🟢 Suites — green hub nodes
- 🔵 Products — blue major nodes
- 🟣 Features — purple
- 🟠 Licenses — orange
- 🟦 Roles — cyan
- 🔴 Industries — red
- ⚫ Architectures — dark
- ⚪ MOCs — white

Filter by `["type":"license"]` to see only the licensing constellation, or by `tag:#copilot` to isolate the AI graph.

---

## Maintenance

- New products → add to `20-Products/<suite>/`, link up to suite, list features and including licenses
- Pricing change → update license note frontmatter `price-usd` and any narrative
- Quarterly: re-check the m365maps.com pages and Microsoft Learn for SKU changes

---

*Built April 2026; updated June 2026 to reflect the July 1, 2026 pricing and packaging changes — including M365 E5 at $60, M365 E3 at $39, the E7 Frontier Suite at $99, and Microsoft Agent 365 (GA'd May 1, 2026).*
