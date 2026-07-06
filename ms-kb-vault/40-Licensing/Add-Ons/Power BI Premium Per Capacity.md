---
type: license
status: retiring
suite: Power Platform
sku-family: Power BI
billing: per-capacity-per-month
aliases: [P SKUs, P-SKUs, Power BI Premium P SKUs, P1, P2, P3, P4, P5, Power BI Premium per Capacity]
prerequisites: []
tags: [license, capacity, power-bi, analytics, retiring, legacy]
url: https://powerbi.microsoft.com/blog/important-update-coming-to-power-bi-premium-licensing/
---

# Power BI Premium Per Capacity (license)

> **Legacy capacity-SKU family** (P1 / P2 / P3 / P4 / P5). Microsoft announced the retirement of P-SKUs in March 2024; [[Fabric F-SKUs]] are the official successor. Not sold to new customers since **July 1, 2024**. **Renewal availability today is narrower than published guidance suggests**: per April 13, 2026 Product Terms, **only MPSA still publishes P1-P3** in its Power Platform Availability table; **EAEASSCE, MCA, and OVOVS no longer carry any P-SKU** (only the smaller embedded **EM1-EM3** in EAEASSCE/MCA/MPSA, and academic **EM1 A-EM3 A** in EES). In practice, P-SKU customers are on a renewal countdown to F-SKU migration regardless of program.

**Price:** legacy — P-SKUs were per-month capacity SKUs (P1 $4,995/month at list; P2–P5 scaled up from there). Not purchasable at current pricing. Migrate to [[Fabric F-SKUs]].
**Status:** retiring — new purchases ended July 1, 2024. **Active in April 2026 Product Terms only via MPSA P1-P3** for existing customer renewals. EAEASSCE / MCA / OVOVS Availability tables no longer list P SKUs (Microsoft Learn still references "Power BI Premium per Capacity" as a workspace type, but there's no purchase path through those programs now).
**Channels (April 2026):** MPSA only (P1-P3, for existing customer renewals). Embedded **EM1-EM3** still available in EAEASSCE / MPSA / MCA. Academic **EM1 A-EM3 A** in EES.
**Successor:** [[Fabric F-SKUs]] (see [[Microsoft Fabric]]).

**Cross-agreement notes:** the Product Terms PBIRS clause still references P SKU rights ("For each Microsoft Power BI Premium P subscription license, Customer may run any number of Instances of the Power BI Report Server software...") in MCA / EAEASSCE / MPSA / OVOVS / EES — preserved for renewal customers but not for new purchases. P SKUs uniquely allowed Pro-free viewer access via apps, email subscriptions, AND Power BI Report Server — F SKUs preserve viewer-without-Pro semantics through F64+ but require Pro to publish *both* paginated and Power BI reports to PBIRS (P SKUs only required Pro for Power BI reports).

## VAR positioning

- **Don't quote P-SKUs to new customers.** If a customer asks about Power BI Premium per Capacity, they're either (a) an existing P-SKU customer due for migration or (b) working from stale guidance. In either case, the conversation is about [[Fabric F-SKUs]] now. The P→F v-core mapping: F64 = P1, F128 = P2, F256 = P3, F512 = P4, F1024 = P5.
- **Existing P-SKU customers are on a migration countdown.** EA renewals still work, but new content investments should land on F-SKU-backed workspaces to avoid double-migration later. Microsoft's published transition allows existing capacity to coexist with new Fabric capacity during cutover.
- **Grandfathering terms (transition support):** customers transitioning from P-SKU to F-SKU get 90 days of data access during migration AND 30 days of free Power BI Premium capacity (matched to their prior P-SKU tier) after subscription end, to bridge the cutover without double-paying.
- **Why Microsoft did it:** P-SKUs were Power-BI-only; F-SKUs cover the full [[Microsoft Fabric]] workload set (Data Factory, Data Warehouse, Data Engineering, Real-Time Intelligence, Data Science, Power BI, OneLake) under one capacity. Consolidation simplifies commerce AND unifies the analytics-workload billing surface. F-SKUs also added per-hour pause/resume economics that P-SKUs never had.
- **On-prem continuity:** P-SKUs included [[Power BI Report Server]] rights. That right transferred to F64+ reserved instances under the F-SKU regime. P-SKU customers running PBIRS need to move to the F64+ reservation path (or switch to SQL Server Core licensing) as their P-SKU lifecycle ends.

## P-SKU tier lineup (historical)

| P-SKU | Power BI v-cores | Fabric F-SKU equivalent | Historical list price |
|---|---:|---|---:|
| P1 | 8 | F64 | ~$4,995/month |
| P2 | 16 | F128 | ~$9,995/month |
| P3 | 32 | F256 | ~$19,995/month |
| P4 | 64 | F512 | — (enterprise) |
| P5 | 128 | F1024 | — (enterprise) |

Exact historical prices vary by agreement type and region. F-SKU equivalents come from Microsoft's official v-core mapping (see Microsoft Learn on Fabric licenses).

## What P-SKUs included (historical)

- Power BI Premium features for an organization (paginated reports, AI, large semantic models, XMLA endpoints, deployment pipelines)
- Viewer-without-Pro semantics for consumers of content in Premium workspaces
- [[Power BI Report Server]] hybrid-deployment rights (a major lift for on-prem customers)
- Did NOT include non–Power BI Fabric workloads; those require F-SKUs or a Fabric enablement toggle on the P-capacity

## Best for

- **Nobody new.** Any net-new analytics capacity investment goes on [[Fabric F-SKUs]].
- Existing P-SKU customers should be in migration-planning mode, not expansion mode.

## Migration path

1. **Map your P-SKU to the equivalent F-SKU** (F64 for P1, F128 for P2, etc.) — or size up if Fabric's non–Power BI workloads will land on the new capacity.
2. **Decide PAYG vs. reservation.** Reservation = 40.5% off PAYG; pick reservation for steady-state production, PAYG for migration dry-runs.
3. **Stand up new F-SKU capacity alongside the P-SKU** during the 90-day data-access window.
4. **Reassign workspaces** from P-capacity to F-capacity.
5. **Retire the P-SKU** at the end of the renewal cycle.

## External links

- [Important update coming to Power BI Premium licensing (Microsoft blog, March 2024)](https://powerbi.microsoft.com/blog/important-update-coming-to-power-bi-premium-licensing/)
- [Power BI Premium FAQ (Microsoft Learn)](https://learn.microsoft.com/en-us/fabric/enterprise/powerbi/service-premium-faq)
- [Understand Microsoft Fabric licenses — P→F tier mapping (Microsoft Learn)](https://learn.microsoft.com/en-us/fabric/enterprise/licenses)
