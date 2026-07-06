---
type: license
suite: Power Platform
sku-family: Fabric
billing: per-capacity-per-hour
aliases: [F SKUs, F-SKUs, Fabric F SKU, Fabric capacity SKUs, F2, F4, F8, F16, F32, F64, F128, F256, F512, F1024, F2048]
prerequisites: []
tags: [license, capacity, fabric, power-bi, analytics]
url: https://azure.microsoft.com/en-us/pricing/details/microsoft-fabric/
---

# Fabric F-SKUs (license)

> Capacity-priced license family for [[Microsoft Fabric]] — the successor to [[Power BI Premium Per Capacity]] (P-SKUs). Eleven tiers from **F2** (smallest) through **F2048** (largest), priced per-CU/hour with pay-as-you-go OR annual capacity reservation (40.5% discount vs. PAYG).

**Price:** variable per tier, per-CU/hour (see Azure pricing). Pay-as-you-go OR annual reservation. Billing granularity: **per-second with a one-minute minimum** — capacities can be paused (no charge for paused hours) and scaled up/down through the Azure portal.
**Prerequisites:** none — Fabric capacity is a standalone commerce offering. Publishers writing Power BI content need [[Power BI Pro]] or [[Power BI Premium Per User]]; viewers of capacity-backed content need only a Microsoft Fabric Free license when the workspace is on F64+.
**Channels:** **Azure portal only** — F SKUs are purchased through an Azure subscription (Azure RBAC required: `Microsoft.Fabric/capacities/read|write|suspend|resume`). Underlying Azure subscription billing flows through whatever Azure agreement the customer has — EA Azure, MCA-E (Microsoft Customer Agreement Enterprise), MCA-X / MCA-D (web-direct or partner-led MCA), or Azure CSP. **Not in any Power Platform Availability table** in MCA / EAEASSCE / MPSA / OVOVS / EES Product Terms — Fabric capacity is governed by Azure terms, not Power Platform terms (Microsoft Fabric is referenced separately under "Microsoft Fabric" headers in MCA + EAEASSCE PT, deferring to Power BI service-specific terms). Reservations can be purchased through Azure Reservations under any of those Azure agreement shapes.

**Cross-agreement notes:** Because Fabric is an Azure-billed offering, channel coverage is inherited from the customer's Azure agreement, not separately published per program. The legacy P-SKU footprint was Microsoft 365 commerce (purchased monthly/yearly with a monthly commitment under EA only — see [[Power BI Premium Per Capacity]]); F-SKU is Azure commerce — different billing surface, different commitment shape, different pause/scale semantics. Reservation discount is **40.5% vs. PAYG** (1-year term). One-year reservations are the standard production posture; PAYG fits pilots, bursty workloads, and cutover periods. For PBIRS hybrid deployments, **F64+ reserved instance** is required (PAYG does not grant PBIRS; reservation does — verify in Microsoft Learn before quoting). The other PBIRS path is SQL Server Standard or Enterprise Core Licenses (SQL 2025 dropped the SA-only requirement; pre-2025 still requires Enterprise + SA).

## VAR positioning

- **F64 is the single most-important number in Fabric sizing.** It's the smallest tier that unlocks (1) viewer-without-Pro semantics — free-licensed users can consume Power BI content on an F64+ workspace — and (2) [[Power BI Report Server]] hybrid-deployment rights (reserved instance required for PBIRS). Below F64, capacity provides Fabric compute but each Power BI viewer still needs Pro, PPU, or a trial.
- **Reservation vs. pay-as-you-go:** annual capacity reservation saves **40.5%** vs. PAYG list. PAYG is right for pilots, bursty workloads, and capacities that can be paused (F-SKUs can pause — you don't pay for paused hours, unique vs. legacy P-SKUs); reservation is right for steady-state production.
- **P-SKU mapping (for migration conversations):** the official Microsoft v-core mapping is F64 = P1, F128 = P2, F256 = P3, F512 = P4, F1024 = P5. Migrating P-SKU customers typically land one tier above their historical P-SKU because F-SKUs also cover non–Power BI Fabric workloads (Data Factory, Warehouse, Data Engineering, Real-Time Intelligence), which weren't part of the P-SKU scope.
- **Inflection-point math:** a customer with 100+ Power BI Pro seats ($14/u/mo × 100 = $1,400/month) is near F64 reservation break-even on viewing-side licensing alone. Authors still need Pro/PPU; capacity replaces the viewer-licensing cliff, not the author-licensing cost.
- **Fabric ≠ Power BI Premium per Capacity:** F-SKUs are not P-SKUs with a new name. Capacity pausing, multi-workload scope (Data Factory, Data Engineering, Data Warehouse, Real-Time Intelligence, Data Science, Power BI, Databases), and OneLake as the unified store are all Fabric-specific — they did not exist in the P-SKU world.

## Tier lineup

| F-SKU | Capacity Units | Power BI v-cores | Notes |
|---|---:|---:|---|
| F2, F4 | 2, 4 | 0.25, 0.5 | Entry / pilot; no Pro-free viewing; no PBIRS |
| F8, F16, F32 | 8–32 | 1–4 | Below F64 threshold; Power BI viewers still need Pro/PPU |
| **F64** | 64 | 8 | **First tier with Pro-free viewing + PBIRS hybrid rights** |
| F128 | 128 | 16 | = P2 v-core equivalent |
| F256 | 256 | 32 | = P3 |
| F512 | 512 | 64 | = P4 |
| F1024 | 1024 | 128 | = P5 |
| F2048 | 2048 | 256 | Largest tier; no legacy P-SKU equivalent |

## What F-SKUs include

- All [[Microsoft Fabric]] workloads: Data Factory, Data Engineering (Spark), Data Warehouse (T-SQL), Real-Time Intelligence, Data Science, [[Power BI]], Databases (Fabric SQL DB, mirroring)
- OneLake as unified storage (no per-GB workload charges within a capacity)
- Copilot in Fabric (F64+)
- [[Power BI Report Server]] hybrid deployment rights (F64+ reserved instance only)
- Pro-free viewing of Power BI content by Free-license users (F64+ only)

## Best for

- Any organization beyond ~100 Pro seats where viewer-without-Pro economics apply
- Multi-workload analytics estates needing Data Factory / warehouse / real-time / Power BI under one capacity budget
- Customers currently on legacy [[Power BI Premium Per Capacity]] (P-SKUs) — F-SKUs are the official successor; migrate on the P→F v-core map
- Organizations needing [[Power BI Report Server]] hybrid deployments (F64+ reservation is one of the two licensing paths)

## External links

- [Fabric pricing (Azure)](https://azure.microsoft.com/en-us/pricing/details/microsoft-fabric/)
- [Understand Microsoft Fabric licenses (Microsoft Learn)](https://learn.microsoft.com/en-us/fabric/enterprise/licenses)
- [Fabric capacity planning and sizing (Microsoft Learn)](https://learn.microsoft.com/en-us/fabric/enterprise/plan-capacity)
