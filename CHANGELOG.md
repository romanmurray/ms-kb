# Changelog

The build history of the vault, told as phases rather than commits. Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); dates are when each phase closed.

## [1.1.1] — 2026-07-06 — Repo slim-down

### Removed
- All committed plugin code and unused themes (~25MB of vendored JavaScript/CSS). An audit showed the content depends on exactly one plugin — Dataview, which drives the live index tables — plus Homepage for landing on the Home MOC. The repo now tracks only those two plugins' settings and the active theme; Obsidian offers to install the plugins on first open of a cloned vault.

## [1.1.0] — 2026-07-03 — Post-July verification

### Added
- Three license notes for SKUs Microsoft launched after the February announcement: **Microsoft 365 Business Standard with Copilot** ($23.50), **Business Premium with Copilot** ($32.00) — permanent bundle SKUs as of July 1 — and the standalone **Microsoft 365 Copilot Business** SMB attach ($18 promo through December 2026).

### Changed
- Confirmed the July 1, 2026 price increases landed as announced against live Microsoft pricing pages (M365 E3 $39, E5 $60, E7 $99, Business family, Apps SKUs).
- Flipped **Copilot Cowork** from research-preview to GA (June 16, 2026) with its Copilot Credits usage-billing model; recorded the Microsoft Scout announcement (private preview).
- Softened Copilot Chat enhancement claims across ten license notes to reflect Microsoft's June–August rollout window rather than a hard July 1 ship date.

## [1.0.0] — 2026-06-09 — July 2026 pricing & packaging pass

### Changed
- Executed Microsoft's December 2025 / February 2026 pricing-and-packaging announcements across the vault ahead of the July 1 effective date: 16 core license notes re-priced (Enterprise, Frontline, Business, Office 365, no-Teams variants), government phased-increase prose, nonprofit caveats, mailbox bumps, and bundling changes (Defender for Office 365 P1 and Intune Suite components folding into suites).
- Verified the May 1, 2026 GA wave (Agent 365, Microsoft 365 E7, Entra Agent ID) against dated Microsoft Learn pages and flipped preview language accordingly.

### Added
- Five add-on license notes (Windows 11 Enterprise E3/E5, M365 Apps for enterprise, Entra ID P1/P2) and two feature anchors (Quick Machine Recovery, post-quantum security APIs) introduced by the same announcement wave.

## [0.4.0] — 2026-04-28 — Validation round 2: consistency and depth

### Changed
- Normalized section order and naming across all license notes; separated product-vs-license naming collisions.
- Expanded ~60 thin product and feature notes to full editorial depth (Outlook, Exchange Online, Entra ID, Teams, both Copilots, the Purview and Viva families, D365 apps and agents, industry clouds).
- Tagged every integration claim with GA status (GA / preview / GA-pending / announced-not-shipping), verified at write time.
- Rewrote dated phrasing to be time-neutral so notes age without silently going stale.

## [0.3.0] — 2026-04-27 — Validation round 1: source verification

### Changed
- Validated every note against primary sources: license claims against Microsoft's official Product Terms (April 2026 set, nine agreement types), product and feature claims against a local cache of 29 MicrosoftDocs documentation repositories.
- Added cross-agreement licensing detail to every license SKU: channel availability and carve-outs across MCA, MPSA, EA/EAS/SCE, Open Value, and Education agreements — the detail resellers actually need and Microsoft scatters across nine documents.
- Corrected stale prices, retired-SKU references, and renamed products caught by the pass.

## [0.2.0] — 2026-04-25 — Structure, graph, and server expansion

### Added
- Typed-graph frontmatter (pillars, deployment model) across 166 notes, a generated reverse index linking every feature back to the SKUs that include it, graph color groups, and a centralized palette with a sync script.
- Server workload coverage in nine batches: Windows Server, SQL Server, Exchange/SharePoint Server SE, Remote Desktop Services, System Center, Visual Studio, cloud-hosted desktop (AVD, Windows 365), and Defender for Servers.

## [0.1.0] — 2026-04-23 — Initial build

### Added
- The vault: MOCs, suites, ~110 products, ~90 feature anchors, ~90 license SKUs, roles, industries, and reference architectures, drafted by AI agents in 22 scoped content batches against a predefined schema.
- Tooling: frontmatter enrichment, inventory tracking, and link checking scripts that enforce the schema mechanically.
