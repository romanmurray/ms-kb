---
type: product
suite: Power-Platform
category: bi
pillars: [Office-365, Power-Platform, Azure]
deployment-model: [cloud, hybrid]
status: ga
in-skus: [Power-BI-Premium-Per-User, Power-BI-Pro, Visual-Studio-Enterprise]
aliases: [Power BI, Microsoft Power BI, PBI]
related:
  - "[[Microsoft Fabric]]"
  - "[[Microsoft Excel]]"
  - "[[Microsoft 365 Copilot]]"
  - "[[Copilot Studio]]"
  - "[[Microsoft Teams]]"
  - "[[Microsoft Purview]]"
  - "[[Microsoft Loop]]"
  - "[[Power BI Report Server]]"
tags: [product, power-platform, analytics, bi]
url: https://learn.microsoft.com/en-us/power-bi/
---

# Power BI

> Microsoft's BI platform — interactive reports, dashboards, semantic models. Now one of seven workloads inside [[Microsoft Fabric]] (Power BI service and the Fabric portal converged in 2024-2025) but still sold as standalone per-user SKUs ([[Power BI Pro]], [[Power BI Premium Per User]]) and as the analytics surface on [[Fabric F-SKUs]] capacity. Six entitlement paths drive the most-asked Power BI quoting question: Free (consumption-only), Pro (per-user authoring + sharing), PPU (Premium-tier per-user), F-SKU capacity (workspace-on-capacity with viewer-without-Pro semantics from F64 up), legacy P-SKU (retiring; existing customers only), and bundled-in [[Microsoft 365 E5]] / [[Office 365 E5]] / [[Microsoft 365 E7]] (Pro tier included).

## What it is

Power BI is Microsoft's mainstream BI platform: data modeling (semantic models, formerly "datasets"), interactive report authoring ([[Power BI Desktop]] on Windows + web authoring in the service), dashboard publishing, paginated reports (the SSRS-derived pixel-perfect engine), Q&A natural-language querying, and a per-user / per-capacity sharing model. Since the [[Microsoft Fabric]] re-platforming announced May 2023, Power BI is one of seven Fabric workloads sharing the OneLake storage layer — the Power BI service surface and the Fabric portal converged in 2024-2025, so today's `app.powerbi.com` is the Fabric service with the Power BI experience scoped on top.

The product is unusually deep on entitlement paths because the customer base spans five flavors:

- **Free analyst** — `*.pbix` desktop authoring + personal-workspace consumption only (no shared sharing)
- **Pro author + Pro viewer** — sub-100-seat departments authoring and sharing
- **Premium-tier author** (PPU) — individuals needing paginated reports / Copilot / 100 GB models / XMLA write
- **Capacity-backed workspace** ([[Fabric F-SKUs]], formerly P-SKUs) — production analytics scale where viewer-without-Pro economics matter
- **Bundled-in via E5** — organizations that picked up Pro as part of a larger M365 / O365 productivity suite

The decision is rarely "which Power BI SKU" — it's "where does this customer's actual usage pattern land across the six paths."

## Where it surfaces

- **Power BI service** (`app.powerbi.com`) — primary web surface. Convergence with the Fabric portal means the service tabs include all Fabric workloads when the tenant has F-SKU capacity assigned.
- **Power BI Desktop** — Windows-only authoring tool for `*.pbix` files; loads data, builds semantic models, designs reports. Free download. Mac users either run Desktop in a VM, use the web authoring experience for lighter work, or run Desktop via [[Azure Virtual Desktop]] / [[Windows 365]].
- **Power BI Mobile** — iOS / Android consumption.
- **Power BI in [[Microsoft Teams]]** — Power BI app for Teams surfaces reports in chat and channels.
- **Power BI in [[Microsoft 365 Copilot]]** — Copilot Chat can answer Q&A questions over semantic models the user has access to (semantic-model grounding, requires Pro / PPU / F64+ entitlement on the model).
- **Power BI Embedded** (ISV pattern) — dedicated A-SKU capacities or F-SKU pause / resume capacities for embedding reports in custom apps.
- **[[Power BI Report Server]]** — on-prem hybrid surface. Hosts Power BI and paginated reports on customer-managed Windows Server. License paths: F64+ reservation, [[SQL Server]] 2025 Standard or Enterprise core licenses, or pre-2025 SQL Enterprise + SA (legacy).

## License paths

| Path | Type | Best for | Anchor |
|------|------|----------|--------|
| **Free** | Per-user, no commercial sharing | Personal analysis, evaluation | n/a |
| **[[Power BI Pro]]** | Per-user license | Sub-100-seat departments authoring + sharing | $14/u/mo standalone or bundled in [[Microsoft 365 E5]] / [[Office 365 E5]] / [[Microsoft 365 E7]] |
| **[[Power BI Premium Per User]]** (PPU) | Per-user, Premium tier | Premium-tier individual authoring under ~250 users | $24/u/mo, add-on only — NOT bundled in any base SKU |
| **[[Fabric F-SKUs]]** | Capacity license | 100+ seats, viewer-without-Pro semantics, full Fabric workload set | Capacity-priced; F64 is the inflection point |
| **[[Power BI Premium Per Capacity]]** (P-SKUs) | Legacy capacity | Existing customers only — no new sales since July 1, 2024 | Migrate to F-SKUs |
| **Bundled in base SKU** | Implicit (Pro tier) | E5 customers get Pro; E7 inherits via E5 | [[Microsoft 365 E5]] / [[Office 365 E5]] / [[Microsoft 365 E7]] |

Cross-link the corresponding license notes for current $ figures and channel availability — pricing has moved twice in 18 months and full $ depth lives there, not here.

### Pro vs PPU vs F64 decision math

The most-asked Power BI quoting question. Rule of thumb:

- **Sub-100 seats, Pro-tier features only** → per-user [[Power BI Pro]] is cheapest. No Premium features (paginated reports, Copilot, 100 GB models) but covers authoring + sharing for small departments.
- **Premium features for a few authors, viewers stay in Pro** → mixed pattern: PPU on the small author group + Pro on viewers. Microsoft's heuristic is PPU is cost-effective for Premium features under ~250 users; above that, capacity wins.
- **100+ viewers OR Premium features org-wide OR full Fabric workload set** → [[Fabric F-SKUs]] capacity, F64 minimum if viewer-without-Pro semantics matter. Annual reservation is **40.5% off PAYG** — only commit to reservation if usage is steady-state.
- **F64 is the inflection point**, not just a price point. It's the smallest F-SKU that unlocks (a) **unlicensed-user viewing** of Power BI content placed on the capacity-backed workspace, AND (b) [[Power BI Report Server]] hybrid-deployment rights. Below F64 (F2-F32), viewers still need Pro / PPU / E5; at F64+, free-viewing semantics apply.

Always model viewer count before quoting. The classic mistake is licensing 5,000 viewers on Pro at $14 = $70K/month when an F64 reservation costs a fraction. **Audit the consumption pattern first; quote second.**

## Fabric integration

Power BI is now one of seven [[Microsoft Fabric]] workloads sharing OneLake (the Fabric tenant-wide data lake on top of [[Azure Data Lake Storage]] Gen2). The integration shape:

- **Workspace = Fabric workload host.** Any Fabric-enabled workspace can host Power BI semantic models, reports, paginated reports, AND Data Engineering / Data Warehouse / Real-Time Intelligence / Data Factory / Data Science items in the same workspace. Power BI is no longer the only thing in a "Power BI Premium workspace."
- **Direct Lake semantic models.** Fabric Data Warehouse and Lakehouse tables expose **Direct Lake mode** — Power BI reports query Delta Parquet files directly from OneLake without import or DirectQuery overhead. The strategic Fabric pattern is: ELT into OneLake → Direct Lake semantic model → Power BI report. Supersedes the import / DirectQuery / Live Connection split for Fabric-backed sources.
- **Semantic models stay portable.** Existing import-mode and DirectQuery semantic models continue to work on F-SKU capacity unchanged. Customers can stay on import mode and gradually migrate to Direct Lake as data lands in OneLake.
- **Pause / resume capacity economics.** Fabric F-SKUs (unlike legacy P-SKUs) support per-hour pause and resume — useful for dev / test / pre-prod capacities that don't need 24×7 availability.
- **Embedded re-platforming.** Power BI Embedded targets Fabric F-SKUs for new deployments; legacy A-SKUs remain available but new investment lands on F-SKU capacities.

## P-SKU retirement (in flight)

Microsoft announced P-SKU retirement in **March 2024**. Key dates and current state (April 2026):

- **July 1, 2024** — no new P-SKU purchases. New customers go to F-SKU capacity.
- **April 2026 Product Terms reality** — only **MPSA still publishes P1-P3** for existing-customer renewals. **EAEASSCE / MCA / OVOVS Availability tables no longer carry any P-SKU.** Embedded EM1-EM3 still available (different SKU lane); academic EM1 A-EM3 A in EES.
- **P → F vCore mapping** — F64 = P1, F128 = P2, F256 = P3, F512 = P4, F1024 = P5.
- **Migration support** — 90-day data-access window during cutover + 30 days of free Power BI Premium capacity (matched to prior P-SKU tier) after subscription end, to bridge without double-paying.
- **PBIRS rights transferred** — F64+ reserved instances inherit the [[Power BI Report Server]] hybrid rights that P-SKUs originally carried.

VAR rule of thumb: any customer still asking about P-SKUs is either an existing customer due for migration or working from stale guidance. The conversation today is F-SKUs.

## Copilot for Power BI

Copilot for Power BI is the AI authoring + Q&A surface inside the Power BI service. Available on:

- **[[Power BI Premium Per User]]** (PPU) — included in the $24/u/mo SKU
- **[[Fabric F-SKUs]] at F64 and above** — per Microsoft's current Copilot-eligible-capacity threshold; F2-F32 don't surface Copilot today
- **Trial Fabric capacity** — for evaluation

Capabilities:

- **Generate report pages** from a prompt against a published semantic model
- **Generate semantic-model summaries** + DAX measure suggestions
- **Q&A in natural language** over a semantic model — answer-as-a-visual
- **Narrative summaries** for existing visuals (auto-generated narrative cards explaining what a chart shows)
- **Data Q&A in [[Microsoft 365 Copilot]] Chat** — Copilot Chat can ground over Power BI semantic models the user has access to. **Different entitlement pool**: this consumes M365 Copilot, not Copilot for Power BI capacity. The two surfaces share the underlying semantic-model access but bill through different licenses.

Don't promise Copilot to a Pro-only customer — that's the most common quoting mistake. The path is PPU per author or F64+ capacity for org-wide.

## Integrates with

- [[Microsoft Fabric]] — Power BI is a Fabric workload; F-SKUs are the consolidated capacity successor to P-SKUs
- [[Microsoft Excel]] — analyze-in-Excel workflow for semantic models, Excel data types over OneLake shortcuts, Power Query shared engine
- [[Microsoft 365 Copilot]] — Copilot Chat grounds over Power BI semantic models (separate entitlement from Copilot for Power BI inside the service)
- [[Copilot Studio]] — Power BI semantic models as a knowledge source for Copilot Studio agents
- [[Microsoft Teams]] — Power BI app for Teams surfaces reports in chat and channels; meets users where they collaborate
- [[Microsoft Purview]] — DLP for Power BI workspaces, sensitivity labels on semantic models, audit
- [[Microsoft Loop]] — embed Power BI reports inside Loop pages and components
- [[Power BI Report Server]] — on-prem hybrid surface for organizations that need Power BI artifacts on customer-managed servers

## Talking points

- **Pro vs PPU vs F64 is volume-driven, not feature-driven.** Anchor every quote on viewer count, refresh frequency, and whether Premium features (paginated, Copilot, 100 GB models) matter. Microsoft's own break-even heuristic is ~250 seats: below that, per-user math wins; above that, capacity math wins.
- **F64 is the inflection point**, not a price tier. It unlocks unlicensed-viewer access to capacity-backed workspaces AND [[Power BI Report Server]] hybrid rights. Below F64, viewers still need Pro / PPU / E5.
- **Don't quote P-SKUs to new customers.** P-SKUs haven't been sold since July 1, 2024. Customers asking about Premium per Capacity are either renewing existing P-SKUs (MPSA only in April 2026) or working from stale guidance — the conversation is F-SKUs.
- **E5 customers get Pro "free" — the upsell isn't more Pro seats; it's Fabric capacity.** Watch for E5 customers approaching the viewer-licensing cliff (mass sharing of Pro reports). F64 reservation typically beats per-seat Pro on TCO around 100-150 viewers depending on refresh patterns.
- **Copilot for Power BI requires PPU or F64+ capacity.** Don't promise Copilot to a Pro-only customer. The path is PPU per author or F64+ for org-wide.
- **Copilot for Power BI ≠ Power BI grounding in M365 Copilot.** Different entitlement pools. Customers asking "does my M365 Copilot license cover Power BI Q&A" need both: M365 Copilot for the Chat-side grounding, AND PPU / F64+ for the in-service Copilot experience.
- **Fabric integration is the strategic pitch.** Power BI on F-SKU capacity gets the full Fabric workload set (Data Factory, Data Warehouse, Real-Time Intelligence, Data Engineering, Data Science) under the same capacity. For data-heavy customers, F-SKU consolidates analytics spend that would otherwise span Synapse + Power BI Premium + Data Factory.
- **PBIRS hybrid story** — for organizations that need on-prem report hosting (regulatory, sovereignty, or data-residency reasons), F64+ reservation OR [[SQL Server]] 2025 Standard / Enterprise core licenses both grant [[Power BI Report Server]] rights. Pre-2025 SQL Enterprise + SA still works for renewal customers but the new path is the recommended modernization.
- **Annual reservation = 40.5% off PAYG.** Quote PAYG only for migration dry-runs or burst scenarios; production capacity should reserve.
- **Competitive landscape** — Tableau (Salesforce; the historic best-of-breed), Qlik (associative model), Looker (Google Cloud, semantic-layer-first), Sigma (cloud-native spreadsheet UX), ThoughtSpot (search-driven), Domo (cloud-first dashboards), AWS QuickSight (AWS-native), Snowflake-native dashboards. Power BI's pitch against all of them is bundled-with-M365-E5 economics + the Fabric one-platform consolidation story for data-heavy customers.

## Not the same as

| Power BI is... | Not... | Why it matters |
|----------------|--------|----------------|
| The BI platform (reports, dashboards, semantic models) | [[Microsoft Fabric]] (the umbrella analytics platform) | Power BI is one of seven Fabric workloads. F-SKUs cover all workloads; Pro / PPU cover only Power BI. |
| Per-user [[Power BI Pro]] for shared authoring | Per-capacity [[Fabric F-SKUs]] for org-wide consumption | Pro is per-recipient (every viewer needs Pro); F64+ capacity grants viewer-without-license. Different cost models. |
| Per-user [[Power BI Premium Per User]] (PPU) | Per-capacity Premium | PPU is a per-user SKU; Premium-as-capacity is F-SKU. PPU author + Pro viewers + F64 capacity is the common mixed pattern. |
| Bundled-in via [[Microsoft 365 E5]] / [[Office 365 E5]] (Pro tier) | Bundled in E3 / E1 | E5 customers get Pro; E3 / E1 customers buy Pro standalone. M365 E7 inherits Pro via E5. |
| F-SKU capacity (current) | Legacy P-SKU capacity (retiring) | P1=F64, P2=F128, P3=F256. P-SKU sales ended July 1, 2024; existing customers migrate. |
| Tableau / Qlik / Looker / Sigma / ThoughtSpot / Domo / QuickSight | Power BI's BI competitive lane | Different vendors, different pricing models. Power BI's wedge is M365-E5 bundling + Fabric platform consolidation. |
| Copilot for Power BI in PPU / F64+ | Copilot Chat grounding over Power BI in [[Microsoft 365 Copilot]] | Different entitlement pools. Copilot for Power BI uses PPU / F-SKU; M365 Copilot's Power BI grounding uses the M365 Copilot license. |
| [[Power BI Report Server]] (hybrid on-prem) | Power BI service (cloud) | PBIRS is customer-managed Windows Server hosting; service is `app.powerbi.com`. PBIRS license paths: F64+ reservation, [[SQL Server]] 2025 cores, or legacy SQL Ent + SA. |

**Rule of thumb:** "Power BI" the product spans six entitlement paths. The buying decision is about which path fits the customer's volume + feature mix, not which product to pick.

## External links

- [Power BI docs](https://learn.microsoft.com/en-us/power-bi/)
- [Power BI pricing](https://www.microsoft.com/en-us/power-platform/products/power-bi/pricing)
- [Fabric licenses (P → F mapping)](https://learn.microsoft.com/en-us/fabric/enterprise/licenses)
- [Copilot in Power BI overview](https://learn.microsoft.com/en-us/power-bi/create-reports/copilot-introduction)
- [Power BI Premium Per User FAQ](https://learn.microsoft.com/en-us/power-bi/enterprise/service-premium-per-user-faq)
