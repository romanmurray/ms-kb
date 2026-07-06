---
type: license
suite: Power Platform
sku-family: Power BI
price-usd: 24.00
billing: per-user-per-month
aliases: [PPU, Power BI Premium Per User license, Power BI PPU]
prerequisites: []
includes-products:
  - "[[Power BI]]"
step-up:
  - "[[Microsoft Fabric]]"
includes-licenses:
  - "[[Power BI Pro]]"
tags: [license, addon, power-bi, analytics, premium]
url: https://www.microsoft.com/en-us/power-platform/products/power-bi
---

# Power BI Premium Per User (license)

> Per-user license that supersedes [[Power BI Pro]] with Premium-tier authoring features. **Standalone SKU** — PPU is not bundled into any M365 or Fabric SKU; it's an add-on stacked on top of whatever base the customer has.

**Price:** $24.00 /user/month — not affected by the July 2026 M365 suite packaging changes (PPU is a standalone SKU). Current price has been in effect since **April 1, 2025** (raised from $20). _List price verified 2026-04-26 against the [Microsoft Power BI pricing page](https://www.microsoft.com/en-us/power-platform/products/power-bi/pricing)._
**Prerequisites:** none — PPU supersedes Pro (every PPU user has Pro-equivalent sharing rights plus Premium features). Recipients of PPU-authored content in non-capacity workspaces need PPU themselves OR [[Fabric F-SKUs|Fabric F64+]] capacity coverage on the workspace.
**Channels:** CSP/NCE, EA (+EAS, SCE) [as "Power BI Premium (User SL)"], MCA-E [as "Power BI Premium (User SL)"], Web Direct. **NOT in MPSA, OVOVS, EES, or Open License April 2026 Availability tables** — narrower channel footprint than [[Power BI Pro]]. EES carries only academic embedded variants (Power BI Premium EM1 A-EM3 A) and Power BI Pro A — no PPU equivalent for academic. MPSA / OVOVS / EES customers needing per-user Premium features must route through MCA-E or CSP.

**Cross-agreement notes:** PPU is tagged "Additional Product" in EAEASSCE and MCA — explicit per-user attach required (not bundled into any base SKU). The Product Terms SKU name is **"Power BI Premium (User SL)"** — distinct from the legacy "Power BI Premium Add-On (User SL)" which is a separate add-on for capacity-attached scenarios with Pro / M365 A5/E5 / O365 A5/E5 as prerequisites. Don't conflate the two: PPU = standalone Premium-features-per-user; Premium Add-On = supplements an existing capacity-tied license. Bundled-in detection: **NOT in any base SKU** — PPU is add-on only, even for E5 customers.

## VAR positioning

- **Step-up motion:** [[Power BI Pro]] → PPU when an individual author needs Premium-tier features: paginated-report authoring, Copilot for Power BI, semantic models up to 100 GB, XMLA endpoint read+write, deployment pipelines, and up to 48 scheduled refreshes/day. Step further to [[Microsoft Fabric]] capacity ([[Fabric F-SKUs]]) when consumption scales — **F64 is the threshold** where capacity-based math beats per-user math AND where unlicensed viewers can consume PPU-authored content placed on capacity.
- **Common misconception:** PPU is **not** a premium capacity. It's a per-user SKU. If the goal is "let 5,000 viewers consume without per-seat licenses," the path is Fabric F64+, not mass-licensing PPU. PPU solves the *authoring* side; F-SKUs solve the *viewing* side.
- **Mixed-licensing pattern:** a common real-world VAR configuration is a handful of PPU authors + [[Power BI Pro]] for the rest of the org + Fabric F64+ reservation on the shared workspace. PPU authors publish Premium content; Pro users consume from the capacity-backed workspace. This beats licensing everyone to PPU or over-provisioning Fabric.
- **250-seat rule of thumb:** Microsoft's own guidance is that PPU is cost-effective for Premium features under ~250 users; above that, F-SKU capacity wins on TCO. Use 250 as a rough planning heuristic, not a hard line — actual break-even depends on refresh frequency, model sizes, and viewer counts.
- **Not in any base SKU:** unlike Pro (bundled in [[Office 365 E5]] / [[Microsoft 365 E5]]), PPU is an add-on only. E5 customers needing Premium-tier authoring stack PPU on top — there's no "free via E5" path.
- **On-prem note:** PPU does *not* confer [[Power BI Report Server]] rights. For PBIRS deployments, the license paths are SQL Server Standard or Enterprise with Core Licenses or [[Fabric F-SKUs|Fabric F64+]] reservation — PPU alone doesn't cover on-prem.

## Step-up paths

- ⬆ [[Microsoft Fabric]] capacity ([[Fabric F-SKUs]], F64+ for PPU-equivalent viewer experience) — moves from per-user to capacity-priced model; unlocks viewer-without-license

## Includes (licenses)

- [[Power BI Pro]] — full superset of Pro-tier features (workspace collaboration, report publishing/sharing, dashboard sharing, Teams/Loop/SharePoint embedding); PPU adds Premium authoring on top

## Includes (products)

- [[Power BI]] Premium Per User tier — all Pro-tier features + Premium authoring

## Includes (key features)

- Paginated reports authoring and viewing
- Copilot for Power BI (AI-generated narratives, Q&A, semantic-model Copilot)
- Large semantic models (up to 100 GB per model)
- XMLA endpoint read + write (tabular-model developer tooling)
- Deployment pipelines (dev → test → prod promotion)
- Advanced refresh (up to 48 scheduled refreshes/day)
- AI insights with Azure Cognitive Services (text analytics, vision, auto-ML)

## Best for

- Individual analysts or small analytics teams who need Premium-tier authoring but whose organization doesn't justify a Fabric capacity reservation
- Pilots evaluating Premium features before committing to F64+ capacity
- Organizations below the ~250-seat / F64 inflection point where per-user math beats capacity math
- E5 customers needing to uplift a few authors from Pro to Premium without committing to Fabric

## External links

- [Power BI pricing (Microsoft)](https://www.microsoft.com/en-us/power-platform/products/power-bi/pricing)
- [Power BI Premium Per User FAQ (Microsoft Learn)](https://learn.microsoft.com/en-us/power-bi/enterprise/service-premium-per-user-faq)
- [Copilot in Power BI overview (Microsoft Learn)](https://learn.microsoft.com/en-us/power-bi/create-reports/copilot-introduction)
