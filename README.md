# Microsoft Knowledge Vault

A dense, interlinked knowledge base covering Microsoft's commercial ecosystem — every major product, the features inside them, the license SKUs that sell them, and how all of it relates. Built as an Obsidian vault: roughly 400 notes wired together with typed links so the whole thing renders as one navigable graph.

**This project is also a demonstration of producing serious reference material by orchestrating AI agents.** I directed the build; agents did the drafting, cross-validation, and maintenance under a defined schema and source-verification method. It's not perfect — Microsoft's licensing changes monthly and no snapshot survives contact with the next announcement — but it shows what a structured human-plus-agents workflow can produce.

## What's inside

| Folder | Contents |
|---|---|
| `00-MOCs/` | Maps of content — the entry points for each domain |
| `10-Suites/` | Bundled offerings (Microsoft 365 E3/E5, Defender Suite, …) |
| `20-Products/` | ~110 individual products, grouped by family |
| `30-Features/` | ~90 capability anchors that link SKUs to what they include |
| `40-Licensing/` | ~90 license SKU notes: price, channels, what's bundled, step-up paths, cross-agreement differences |
| `50-Roles/` | Buyer personas and their typical license stacks |
| `60-Industries/` | Vertical views (healthcare, government, education, …) |
| `70-Architectures/` | Reference patterns (Zero Trust, Modern Workplace, …) |
| `90-Templates/` | The note templates that enforce the schema |
| `_system/` | Vault schema, color palette, reader's guide |

Start at `ms-kb-vault.md` (the home note) or any MOC.

## The graph view

Open Obsidian's graph and it looks chaotic. That's the point — it's an honest picture of how interconnected Microsoft's technology actually is. One license note touches a dozen products; one feature ships in eight SKUs at three different tiers. The color palette separates note types (suites, products, features, licenses, roles) so the chaos reads as structure once you know the legend.

## How it was built

1. **Schema first.** Note types, required frontmatter, controlled vocabulary, and section order were defined up front (`_system/project-docs/Vault Schema.md`) and enforced by scripts, not discipline.
2. **Agent-drafted content in batches.** Notes were produced in scoped batches (products, then features, then licenses, then server workloads), each batch closed against an inventory tracker.
3. **Cross-validation against primary sources.** Every license claim was verified against Microsoft's official Product Terms documents (refreshed monthly); product and feature claims against Microsoft Learn documentation. License notes carry cross-agreement detail — the same SKU often has different availability under MCA, MPSA, Enterprise Agreement, Open Value, and Education agreements, and the notes say so.
4. **Two full validation rounds.** After the build, every note got a source-verified pass (round 1), then a consistency-and-depth pass (round 2: naming, section order, stub backfills, GA-status tags on every integration claim).
5. **Event-driven maintenance.** Scheduled passes land dated changes — the July 1, 2026 Microsoft pricing/packaging update touched 30+ notes here, executed from the announcements and then verified against live pricing pages after the date landed.

See `CHANGELOG.md` for the full build history, and `_scripts/` for the tooling (frontmatter enrichment, reverse SKU indexing, link checking, palette sync).

## Opening the vault

Open the `ms-kb-vault/` folder as a vault in [Obsidian](https://obsidian.md). Core features work with no plugins; `_system/project-docs/SETUP.md` lists the community plugins (Dataview, Supercharged Links) that light up the dynamic tables and colored links.

## Accuracy

Content was last verified against live Microsoft sources in early July 2026. Prices, packaging, and GA statuses are point-in-time facts — verify at quote time. Notes tag integration claims with GA status (GA / preview / GA-pending / announced-not-shipping) for exactly this reason.
