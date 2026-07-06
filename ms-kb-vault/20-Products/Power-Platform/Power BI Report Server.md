---
type: product
suite: Power-Platform
category: bi
pillars: [Power-Platform]
deployment-model: [hybrid, on-prem]
aliases: [PBIRS, Power BI Report Server]
part-of: "[[Power BI]]"
tags: [product, power-platform, analytics, bi, on-prem, reporting]
url: https://learn.microsoft.com/en-us/power-bi/report-server/get-started
---

# Power BI Report Server

> On-prem report server for Power BI, paginated (SSRS-style), mobile, and KPI reports. A **superset of SQL Server Reporting Services** — everything SSRS does, PBIRS does, plus Power BI (.pbix) reports. Acquired through either SQL Server Core licenses or a [[Fabric F-SKUs|Fabric F64+]] reserved instance — not a standalone SKU.

## What it is

PBIRS is the on-prem deployment of the Power BI report-server runtime. Installed on Windows Server, managed via a web portal, stores reports on disk or in a SQL Server database. Authors use the specialized Report-Server-optimized version of Power BI Desktop, publish to the server, and users consume via browser, mobile app, or email subscription.

It's the **only** Microsoft path for running Power BI content entirely behind a corporate firewall with no cloud dependency — for customers with data-sovereignty requirements, air-gapped networks, or regulatory regimes that preclude SaaS analytics.

## Licensing paths

PBIRS is **not** a standalone SKU. It's acquired as an entitlement through one of two current paths:

**Path 1: SQL Server Core licenses**

- SQL Server 2025 **Standard OR Enterprise Edition** Core Licenses (Standard eligibility added with SQL 2025; prior versions required Enterprise + SA).
- Core-based model: PBIRS runs on up to the number of cores equal to the SQL Core Licenses assigned to the Licensed Server, minimum 4 cores per OSE.
- Azure VM: one SQL Core License per virtual core, minimum 4 per OSE.
- For **pre-SQL-2025 Enterprise Edition** customers, PBIRS rights apply only to EE Core Licenses with active **Software Assurance** — rights expire when SA lapses.

**Path 2: Fabric F64+ reserved instance**

- [[Fabric F-SKUs]] F64 or higher, purchased under an annual capacity reservation.
- PBIRS core-count = Power BI v-cores included with the Fabric tier (8 v-cores at F64, 16 at F128, etc.).
- **PBIRS is NOT included** with F-SKUs below F64, EM SKUs, A SKUs, or PAYG F-SKU consumption — reservation required.
- Enables hybrid cloud + on-prem deployment under one license umbrella.

**Publishing vs. viewing** (same on both paths unless noted):

- **Viewers never need [[Power BI Pro]]** — regardless of path or report type. Unconditional.
- **Power BI (.pbix) report publishers need Pro** — both paths.
- **Paginated (.rdl) report publishers** — need Pro only on the Fabric F64+ path. On the SQL-cores path, paginated-report authors don't need Pro.

**Legacy path:** [[Power BI Premium Per Capacity]] (P-SKUs) historically included PBIRS rights. Microsoft is retiring P-SKUs in favor of F-SKUs — existing P-SKU customers retain PBIRS rights until their P-SKU lifecycle ends; new customers can't purchase P-SKUs.

## Capabilities

- **Power BI reports (.pbix)** — authored in the PBIRS-optimized Power BI Desktop build; published to the on-prem server
- **Paginated reports (.rdl)** — authored in Report Builder or Report Designer (SSDT); fixed-layout, print-ready
- **Mobile reports** — optimized layouts for phone/tablet consumption
- **KPIs** — simple metric visualizations created directly in the web portal
- **Excel workbook hosting** — SSRS-style Excel report storage
- **Scheduled processing, subscriptions, email delivery** — standard SSRS report-distribution features
- **Web portal** — branded, permission-scoped; favorites, folders, shared datasets/data sources
- **Developer APIs** — extensibility for custom report-processing and embedding

## Best for

- Data-sovereignty / regulatory customers who can't place analytics content in the cloud (defense, classified, certain healthcare + financial verticals)
- Air-gapped or firewalled environments with no internet egress
- Existing SQL Server Standard or EE+SA customers who want a no-additional-cost analytics server — path 1 treats PBIRS as a SQL entitlement, not a separate purchase
- [[Fabric F-SKUs|Fabric F64+]] reservation customers wanting hybrid deployment — some content on-prem, some in the Fabric-backed cloud workspace

## Not the same as

| | PBIRS | SQL Server Reporting Services (SSRS) | Power BI service (cloud) | Power BI Embedded |
|---|---|---|---|---|
| Where it runs | Customer on-prem (Windows Server) | Customer on-prem; part of SQL Server | Microsoft SaaS at powerbi.microsoft.com | Azure multi-tenant |
| Power BI (.pbix) reports | ✅ | ❌ | ✅ | ✅ |
| Paginated (.rdl) reports | ✅ | ✅ | ✅ (with PPU or F64+) | ✅ |
| Separate download | ✅ | ❌ (ships with SQL Server) | n/a | n/a |

## External links

- [Power BI Report Server overview (Microsoft Learn)](https://learn.microsoft.com/en-us/power-bi/report-server/get-started)
- [Comparing PBIRS and the Power BI service (Microsoft Learn)](https://learn.microsoft.com/en-us/power-bi/report-server/compare-report-server-service)
- [Power BI Report Server download (Microsoft)](https://www.microsoft.com/en-us/download/details.aspx?id=56722)
