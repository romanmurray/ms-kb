---
type: license
suite: Power Platform
sku-family: Power BI
price-usd: 14.00
billing: per-user-per-month
aliases: [Power BI Pro license]
prerequisites: []
includes-products:
  - "[[Power BI]]"
compatible-addons:
  - "[[Power BI Premium Per User]]"
step-up:
  - "[[Power BI Premium Per User]]"
  - "[[Microsoft Fabric]]"
tags: [license, addon, power-bi, analytics]
url: https://www.microsoft.com/en-us/power-platform/products/power-bi
---

# Power BI Pro (license)

> Per-user analytics consumption + sharing license. **No prerequisite SKU** — Power BI Pro stands alone (or comes bundled in [[Microsoft 365 E5]] / [[Office 365 E5]]).

**Price:** $14.00 /user/month — **unchanged in the July 2026 update** (standalone SKU, not part of the M365 suite increase). Current price has been in effect since **April 1, 2025** (raised from $9.99). Government / EDU / Nonprofit customers got a separate +10% increase on July 1, 2025. _List price verified 2026-04-26 against the [Microsoft Power BI pricing page](https://www.microsoft.com/en-us/power-platform/products/power-bi/pricing)._
**Prerequisites:** none — Power BI Pro is a standalone per-user SKU. Recipients of shared content also need Power BI Pro (or [[Power BI Premium Per User]], or Fabric F64+ capacity coverage).
**Channels:** CSP/NCE, MPSA, EA (+EAS, SCE), MCA-E, OVOVS (Open Minimum, Non-Organization Wide in Open Value), EES (academic, plus the **Power BI Pro A** Student-Offering variant), Open License (Open Minimum, renewals only — sales-closed program), Web Direct. One of the broadest add-on channel footprints — Pro is in every active Microsoft commercial program.

**Cross-agreement notes:** Pro carries the **USGCC** Program Attribute in CSP / EAEASSCE / MPSA Availability tables — the only Power Platform SKU explicitly tagged for US Government Community Cloud across multiple agreements. **OVOVS restriction**: Open Minimum + Non-Organization Wide — small Open Value purchases only, can't be the sole org-wide purchase. **Qualified User Exemption** in EAEASSCE and OVOVS: Pro doesn't have to be assigned to every Qualified User on an enterprise-wide enrollment (unusual — most Online Services in EAS must be enrollment-wide). **EES**: separate **Power BI Pro A** SKU for student offerings (1 point in the Point Value Chart, same as commercial Pro). Bundled-in detection: O365 E5 / M365 E5 / M365 E7 carry full Pro entitlement (don't quote Pro to E5 customers — quote Fabric capacity if they're hitting the viewer-licensing cliff).

## VAR positioning

- **Step-up motion:** Power BI Pro → [[Power BI Premium Per User]] ($24/u/mo) when an individual analyst needs paginated reports, AI features, larger dataset sizes, or XMLA endpoint write access. Step further to [[Microsoft Fabric]] capacity ([[Fabric F-SKUs]], capacity-priced) when consumption scales — Fabric capacities let *unlicensed users* consume Pro content, breaking the per-recipient cost cliff. **F64 is the practical inflection point**: it's the smallest capacity that unlocks viewer-without-Pro semantics AND enables [[Power BI Report Server]] hybrid deployments. Annual reservation saves 40.5% vs. pay-as-you-go.
- **Common misconception:** customers buy Pro for report authors, then hit the **viewer-licensing cliff** — every recipient of a shared report also needs Pro (or PPU, or F64+ capacity coverage). Audit the consumption pattern: if you have 50 authors and 5,000 viewers, F64+ capacity is dramatically cheaper than 5,000 Pro seats. **Always model the viewer count before quoting.**
- **Already-bundled check:** [[Office 365 E5]] and [[Microsoft 365 E5]] (and [[Microsoft 365 E7]] via E5) include Power BI Pro per user. For E5 customers, Pro is "free" — push them toward Fabric capacity for shared workloads instead.
- **Fabric upsell motion:** Pro is increasingly the doorway to a [[Microsoft Fabric]] conversation. Watch for customers approaching the 100+ Pro seat threshold — that's where an F64 reservation beats per-seat Pro on TCO.
- **On-prem / hybrid story:** on [[Power BI Report Server]], **viewers never need Pro** — any path, any report type. Publishing rules split by path: **Fabric F64+ reservation** requires Pro to publish *both* Power BI and paginated reports; **SQL Server 2025** Standard or Enterprise core licenses entitle PBIRS without an SA requirement, and Pro is required only to publish Power BI reports (paginated-report authors on the SQL-cores path don't need Pro); **pre-2025 SQL Server** PBIRS rights are Enterprise + SA only, expiring with SA. PBIRS hosts the reports; Pro governs who can *put them there*, not who can open them.

## Step-up paths

- ⬆ [[Power BI Premium Per User]] — same per-user model, adds Premium-tier features (paginated reports, AI, larger datasets)
- ⬆ [[Microsoft Fabric]] capacity (F2 → F2048) — capacity-priced, unlocks consumption-without-per-user-license

## Compatible add-ons

- 🎫 [[Power BI Premium Per User]] — per-user upgrade for power authors

## Bundled in

- ✅ [[Office 365 E5]]
- ✅ [[Microsoft 365 E5]]
- ✅ [[Microsoft 365 E7]] (via M365 E5)

## Includes (products)

- [[Power BI]] Pro tier — publish + share reports, workspace collaboration, dashboard sharing, embed in Teams / Loop / SharePoint

## Includes (key features)

- Workspace collaboration (My workspace + shared workspaces)
- Report publishing and sharing
- Dashboard sharing
- Embed in Microsoft Teams / Loop / SharePoint
- Access to data flows / paginated reports (Pro tier)

## Best for

- Any analyst, manager, or business-user who needs to author OR view shared reports
- Departments at sub-100-seat scale (above that, model Fabric capacity)

## External links

- [Power BI pricing (Microsoft)](https://www.microsoft.com/en-us/power-platform/products/power-bi/pricing)
- [Power BI service description (Microsoft Learn)](https://learn.microsoft.com/en-us/power-bi/fundamentals/service-features-license-type)
- [Power BI product page](https://www.microsoft.com/en-us/power-platform/products/power-bi)
