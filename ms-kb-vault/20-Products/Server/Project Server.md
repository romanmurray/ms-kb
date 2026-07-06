---
type: product
suite: Server
category: project-management
status: ga
pillars: [Office-365]
deployment-model: [on-prem, hybrid]
aliases: [Microsoft Project Server, Project Server SE, Project Server Subscription Edition, PSSE, Project Server 2019, Project Server 2016, Project Server 2013, PWA, Project Web App]
related:
  - "[[SharePoint Server]]"
  - "[[Microsoft Planner]]"
  - "[[Dynamics 365 Project Operations]]"
  - "[[SQL Server]]"
  - "[[Windows Server]]"
  - "[[Active Directory]]"
  - "[[Microsoft Entra ID]]"
  - "[[Software Assurance]]"
tags: [product, server, on-prem, project-management, sunset]
url: https://learn.microsoft.com/en-us/project/planning-project-server-and-project-online-for-business-decision-makers
---

# Project Server

> **Microsoft's on-premises Project / Portfolio Management (PPM) platform** — schedule, resource, timesheet, and portfolio management running on top of [[SharePoint Server]] with a **Project Web App (PWA)** site collection as the user surface. **2026 is the year of the double sunset for Microsoft PPM:** Project Server 2019 reaches end of extended support **July 14, 2026** (same day as [[SharePoint Server]] 2016 / 2019), and **Microsoft Project Online retires September 30, 2026** — both Microsoft PPM platforms ending within ~10 weeks of each other. **Project Server Subscription Edition (PSSE)** — GA November 2 2021, runs on top of [[SharePoint Server]] SE under the **Modern Lifecycle Policy** — is the only on-prem PPM path remaining. Microsoft's named cloud destinations are **[[Microsoft Planner]]** (formerly Project for the Web / Project Plan 1 / 3 / 5), **[[Dynamics 365 Project Operations]]** (for project-revenue / time-and-materials shops), and **Microsoft Project Desktop** (for individual schedulers). **2026 is the forced-decision year for every Microsoft PPM customer.**

## What it is

Project Server is the **on-premises** member of Microsoft's Project / Portfolio Management family — installed as an extension to [[SharePoint Server]], surfaced through a SharePoint site collection called **Project Web App (PWA)**, and powered by Microsoft's scheduling / resource-management engine. PWA is where project managers publish schedules, where resource managers pool resource availability and accept assignments, where executives consume portfolio dashboards, and where team members report timesheet hours and task progress. The on-prem PPM scenarios that justify Project Server cluster around **regulatory / sovereign data residency, deeply customized PWA configurations from the 2010s that have not migrated, federal / defense customers running air-gapped or sovereign-cloud-only**, and integration patterns where PPM data must live next to other on-prem systems (ERP, MES, schedulers).

In 2026, the active Project Server estate splits into two populations:

- **Project Server 2019 customers** — running the perpetual edition that reaches extended end of support **July 14, 2026**. No paid ESU program. Hard sunset.
- **Project Server SE customers** — running the subscription / Modern Lifecycle edition on top of [[SharePoint Server]] SE. Continuously supported as long as customers stay current with feature updates. Microsoft's only forward-going on-prem PPM SKU.

**Microsoft's product investment in PPM is unambiguously cloud-first.** Microsoft Project Online (the SharePoint-Online-based hosted PPM platform) **is itself retiring September 30, 2026** — Microsoft is consolidating PPM on **[[Microsoft Planner]]** (the unified Planner / To Do / Project for the Web surface, with Plan 1 / 3 / 5 SKUs covering basic through enterprise PPM capability), **[[Dynamics 365 Project Operations]]** (for service-business / revenue-recognition / time-and-materials scenarios), and **Microsoft Project Desktop** (for individual schedulers without team-collaboration needs). **There is no cloud equivalent to Project Server's enterprise-PPM feature depth in 2026** — Planner Plan 5 is the most capable cloud PPM SKU but does not match Project Server's 2010-era enterprise PPM feature set on portfolio analysis, complex dependency types, or deep workflow customization.

## Releases and lifecycle

| Release | GA | Mainstream end | Extended end | Status |
|---|---|---|---|---|
| **Project Server Subscription Edition (PSSE)** | Nov 2 2021 | n/a — Modern Lifecycle Policy | n/a | **Current.** Twice-yearly feature updates aligned with [[SharePoint Server]] SE cadence (22H2 → 23H1 → 23H2 → 24H1 → 24H2 → 25H1 → 25H2). **Each build supported ~1 year after release**; out-of-support builds trigger Central Admin warnings. **The only forward-going on-prem PPM SKU.** |
| **Project Server 2019** | Oct 22 2018 | Jan 9 2024 | **Jul 14 2026** | **In extended support; security-only.** Direct database-attach upgrade path to PSSE. Same Jul 14 2026 extended-support end as [[SharePoint Server]] 2019. |
| **Project Server 2016** | May 1 2016 | Jul 13 2021 | Jul 14 2026 | **In extended support; security-only.** Database-attach upgrade path to PSSE. Same Jul 14 2026 end-date as Project Server 2019. |
| **Project Server 2013** | Jan 9 2013 | Apr 10 2018 | Apr 11 2023 | Retired. Cannot upgrade directly to PSSE; must hop through 2016 or 2019 first. |
| **Project Server 2010 / 2007 / 2003** | retired | retired | retired | Retired; any deployment is unsupported. |

## The 2026 double sunset

Two sunset dates collide in the same calendar year:

1. **July 14, 2026 — Project Server 2019 extended end of support** (same date as SharePoint Server 2016 + 2019). **No paid ESU.** Customers running Project Server 2019 have a hard date. Three paths: (a) database-attach upgrade to **Project Server SE** on top of [[SharePoint Server]] SE; (b) migrate PWA content to a cloud destination ([[Microsoft Planner]] Plan 3 / Plan 5, Microsoft Project Online — but see #2 below, [[Dynamics 365 Project Operations]] for service-revenue customers); (c) run unsupported.
2. **September 30, 2026 — Microsoft Project Online retires.** End of sale was **October 1, 2025** (no new Project Online tenants for new customers). **Existing Project Online customers continue with full support through Sep 30, 2026, then the service stops.** Microsoft's named successors: **[[Microsoft Planner]]** (Plan 1 basic / Plan 3 with Project for the Web / Plan 5 with portfolio capability), **[[Dynamics 365 Project Operations]]** (for project-revenue / T&M shops), **Project Server SE** (for customers needing on-prem PPM continuity), and **Microsoft Project Desktop** (for individual schedulers).

**The cumulative effect:** by October 2026, **Microsoft has retired both its on-prem perpetual PPM SKUs (Project Server 2019 + 2016) AND its cloud PPM SKU (Project Online)**, leaving Project Server SE as the only on-prem option and Microsoft Planner as the only cloud option for sub-D365 PPM. Customers with deep PPM customization face the harder migration in both directions.

## Project Server Subscription Edition

Project Server SE shares the same lifecycle, deployment, and licensing shape as [[SharePoint Server]] SE — it's effectively a SharePoint Server SE add-on requiring its own subscription:

- **Modern Lifecycle Policy** — no fixed end-of-support date for the product overall. **Each individual feature-update build supported ~1 year** after release; in-product warnings escalate as builds age out.
- **Twice-yearly feature update cadence** — H1 (typically March-April) and H2 (typically September-October), aligned with SharePoint Server SE feature updates. Customers must install at least one feature update per year to remain on a supported build.
- **Subscription-only.** No perpetual SE SKU. Active subscription required to install and operate; expiration disables service.
- **Runs on SharePoint Server SE.** Project Server SE installs on top of an existing SharePoint Server SE farm — same Windows Server / SQL Server / Active Directory prerequisites; PWA site collection extends the SharePoint Server farm.
- **Modern auth via OIDC 1.0** (inherited from SharePoint Server SE) — modern auth against [[Microsoft Entra ID]], AD FS 2016+, or any OIDC-compliant identity provider.
- **Database-attach upgrade from Project Server 2016 / 2019** — direct upgrade path; same database-attach mechanics as the underlying SharePoint Server SE upgrade.

Project Server SE is **the bridge SKU**, not the destination. Microsoft's investment trajectory is unambiguously cloud-first; PSSE exists to keep regulated / sovereign / customized customers on a supported on-prem PPM platform during multi-year migration projects, not to compete with cloud PPM for greenfield PMOs.

## Architecture and deployment

- **PWA (Project Web App)** — a SharePoint site collection extended with Project-specific lists (Project Center, Resource Center, Timesheet, Issues, Risks, Status Reports), web parts, and the **Project Server Service Application**. **PWA is the user surface for everything** — project publishing, timesheet entry, resource leveling, portfolio dashboards.
- **Project Server Service Application** — the SharePoint service application that hosts scheduling engine logic, resource-management calculations, timesheet processing, and the Project Server Interface (PSI) web service layer.
- **Scheduling engine** — Microsoft's PERT / CPM-based scheduling logic; same engine that ships in Microsoft Project Desktop. Recalculates schedule changes server-side when projects publish.
- **Resource Breakdown Structure (RBS)** — hierarchical resource classification used for resource-pool browsing, team-builder filtering, and security trimming.
- **Project Server reporting database** — denormalized read-side database for reporting tools (SSRS, Power BI) to consume project / resource / timesheet data without contending with the operational write path.
- **Workflow integration** — projects flow through stages governed by SharePoint Designer 2013 workflows or **Project Server-aware workflows**. Customers with deep workflow investment face significant rework in any migration.
- **Project Server Interface (PSI)** — SOAP web service layer for programmatic access; LOB integration historically built on PSI.
- **Client Side Object Model (CSOM)** — modern programmatic access surface; preferred for new integration work over PSI.
- **High availability** — inherits SharePoint Server SE HA topology (multi-server farm with redundant Front-end / App / Distributed Cache, plus SQL HA via Always On AGs).
- **Patching cadence** — twice-yearly feature updates aligned with SharePoint Server SE; monthly cumulative security updates.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Project Server** (this note) | On-prem enterprise PPM platform; subscription license, runs on top of [[SharePoint Server]] SE | Microsoft Project Online | **Project Online is the SharePoint-Online-based hosted PPM platform** — same PWA UX but cloud-hosted by Microsoft. **Retiring September 30, 2026.** End of sale Oct 1 2025. Existing Project Online customers should plan the migration to [[Microsoft Planner]] / [[Dynamics 365 Project Operations]] / Project Server SE before that date. |
| **Microsoft Project Online** | Hosted PPM platform on top of SharePoint Online | Project Server | **Retiring Sep 30, 2026.** Same PWA UX but Microsoft-hosted; included historically in Project Plan 3 + Plan 5 (now superseded by Planner Plan 3 + Plan 5). Microsoft's discontinued cloud PPM SKU. |
| **Microsoft Project Desktop** | Windows desktop application for project scheduling — single-user authoring | Project Server | **Microsoft Project Desktop is the authoring tool**; Project Server is the **server platform** for publishing, sharing, resource pooling, timesheets, and portfolio views across many schedulers. **Project Desktop continues unaffected** by the Project Online retirement — Microsoft has explicitly confirmed Project Desktop remains available. Project Plan 1 / Project Plan 3 / Project Plan 5 historically bundled Project Desktop with Project Online; the new Planner SKUs continue to bundle Project Desktop where appropriate. |
| **[[Microsoft Planner]]** | Lightweight task and work management surface inside [[Microsoft 365]] — unified with To Do and Project for the Web ("the new Planner" since 2024) | Project Server / Project Online | **Microsoft Planner Plan 1 / Plan 3 / Plan 5 are Microsoft's named cloud successors** to Project Online and the cloud destination for sub-PPM and entry-PPM scenarios. **Plan 1** = basic premium projects with timelines / Gantt; **Plan 3** = Plan 1 + Project for the Web with dependencies / baselines / Gantt; **Plan 5** = Plan 3 + portfolio / Power BI report templates / scenario modeling / what-if analysis. **Plan 5 is the closest cloud equivalent to Project Server / Project Online** but does not match enterprise Project Server's 2010-era PPM depth on resource modeling, complex dependency types, or deep workflow customization. |
| **[[Dynamics 365 Project Operations]]** | End-to-end project-business platform (sales, project planning, resource management, time / expense, project accounting, billing) inside [[Dynamics 365]] | Project Server | **D365 Project Operations is Microsoft's cloud destination for project-revenue / time-and-materials / professional-services-automation scenarios** — built on the Power Platform / Dataverse, not on SharePoint. The right answer for **services businesses** (consulting, IT services, marketing agencies, AEC firms) where projects generate billable revenue. **Wrong answer for IT-internal PMOs / cost-center project management** where Planner Plan 5 fits better. |
| **[[SharePoint Server]] SE** | On-prem collaboration platform; Project Server SE installs on top of it | Project Server | Project Server SE is **a separate subscription** that requires SharePoint Server SE underneath. **Both subscriptions are required** — there is no Project-Server-only SKU. SharePoint CAL economics apply on top. |
| **PWA (Project Web App)** | The user-facing SharePoint site collection that surfaces Project Server functionality | Project Server | **PWA is the surface, Project Server is the platform.** Customers say "PWA" to mean the user-facing app; the underlying server-side bits (Project Server Service Application, scheduling engine, reporting database) are what's actually being licensed and operated. |
| **Microsoft Project for the Web** | The SharePoint-Online-era cloud project tool that became part of Microsoft Planner in the 2024 unification | [[Microsoft Planner]] | **"Project for the Web" is now the project capability inside Microsoft Planner** — included in Planner Plan 3 + Plan 5. The standalone "Project for the Web" branding has been retired in favor of the unified Planner brand. Customers and old documentation still use the old name. |

**Rule of thumb:** in 2026, **Microsoft's PPM lineup is**: Project Server SE for on-prem; Microsoft Planner Plan 3 / Plan 5 for cloud PPM; D365 Project Operations for project-revenue / services-business scenarios; Microsoft Project Desktop for individual schedulers. **There is no greenfield reason to deploy Project Server 2019** in 2026 — the lifecycle is over July 14 2026.

## Licensing

Project Server SE uses a **subscription-only licensing model** purchased through Microsoft Volume Licensing programs — same shape as [[SharePoint Server]] SE. Project Server SE **does not include** a SharePoint Server SE subscription; both are required.

- **Project Server license** — one Project Server SE subscription per Project Server in the farm; required on every server hosting the Project Server service application or PWA front-end.
- **Project Server CALs** — every user accessing PWA requires a **Project Server CAL** on top of the SharePoint CAL. Single CAL SKU (no Standard / Enterprise split on the Project Server side); SharePoint CALs underneath are still Standard or Enterprise.
- **[[SharePoint Server]] SE prerequisites** — full SharePoint Server SE licensing (Server license + SharePoint CALs Standard or Enterprise) required underneath.
- **[[SQL Server]] back-end** — separate licensing. Project Server reporting database adds load on top of SharePoint content databases; verify SQL sizing.
- **[[Windows Server]] CALs** — separate; required for users accessing the Project Server hosts.
- **No public MSRP.** Microsoft does not publish list pricing for Project Server SE — pricing is contracted via VAR / Microsoft seller through the volume-licensing program of choice. **Quote pricing at order time**; do not rely on legacy Open NL prices for Project Server 2019.
- **Subscription-only on SE.** No perpetual licensing. Active subscription required to install and operate.
- **Channels** — EA, MCA-E, CSP, Open Value Subscription. No Web Direct path.
- **Project Server 2019 perpetual licenses with Software Assurance** — customers with active SA on Project Server 2019 have **upgrade rights to Project Server SE**; the database-attach upgrade is the technical path. Customers without SA face re-purchase to move to PSSE.

## VAR positioning

- **2026 is the forced-decision year for every Project Server / Project Online customer.** Project Server 2019 ends extended support **July 14, 2026** (no paid ESU). Project Online retires **September 30, 2026** (end of sale was Oct 1, 2025). **Both Microsoft PPM platforms sunset within ~10 weeks of each other.** Every PPM conversation in 2026 is a forced-decision conversation.
- **The four migration destinations Microsoft names are not interchangeable.** Diagnose customer use case before recommending: **[[Microsoft Planner]] Plan 3 / Plan 5** for cloud-friendly internal PMOs (IT, marketing, ops); **[[Dynamics 365 Project Operations]]** for services businesses (consulting, IT services, AEC) with project-revenue / billing requirements; **Project Server SE** for on-prem-mandatory customers (sovereign / regulated / heavily customized PWA estates); **Microsoft Project Desktop** for individual schedulers without team-collaboration / portfolio needs. Picking the wrong destination is the most common mistake — most "we need PPM" requests fit Planner Plan 3 or Plan 5, not the heavier alternatives.
- **Project Server SE is the answer only for genuine on-prem requirements.** Sovereign / regulated environments with data-residency mandates, air-gapped networks, federal / defense customers, large customer-owned PWA deployments with deep customization that doesn't trivially port to Planner. **Don't quote PSSE reflexively for "we want on-prem"** — verify the actual constraint first; many "we need on-prem" requests dissolve under scrutiny once Microsoft Planner Plan 5's capability matrix is reviewed.
- **Database-attach upgrade is the standard migration from Project Server 2016 / 2019 → PSSE.** Detach project + reporting databases from the source farm, attach to the target PSSE farm (running on top of [[SharePoint Server]] SE), run upgrade procedure. **PWA customizations, custom workflows, custom fields, lookup tables, departmental hierarchies, and timesheet line classifications all need re-validation per content database.** Quote the migration as a services engagement — the subscription line is the small line item; the project is the big one.
- **Migration to Microsoft Planner has more friction than migration to SharePoint Online.** Planner Plan 3 / Plan 5 doesn't support every Project Server PWA feature one-for-one. Resource calendar exceptions, complex dependency types beyond Finish-to-Start with lag, Project Server-specific custom fields, deep workflow customization, custom OLAP cubes, departmental security trimming, and Project Server's 2010-era enterprise resource pool model — **all need rethinking, not just porting**. Quote a Planner migration as a multi-month services engagement with a real discovery phase first.
- **Project Online migration is the underrated complexity.** Existing Project Online customers face the same rethinking work as Project Server 2019 customers — the PWA UX is the same, the data model is the same, the customization patterns are the same. **Microsoft's "Planner is the successor" framing understates the migration project size** for Project Online customers with mature PMO investments. Plan for Q3 2025 → Q3 2026 multi-quarter projects.
- **Resource-management is the most commonly under-served migration target.** Customers using Project Server's enterprise resource pool with RBS-based security trimming, resource calendar exceptions, generic resources, cost-resource modeling, and material-resource tracking will find Planner Plan 5's resource model meaningfully lighter. **Inventory resource-management complexity early** in any migration scope; if it's central to the customer's PPM practice, the migration target may need to be **D365 Project Operations** rather than Planner.
- **D365 Project Operations is the right destination for services businesses.** Consulting firms, system integrators, IT services shops, AEC firms, marketing agencies — anywhere projects generate billable revenue and the customer needs **time-and-materials billing, milestone billing, contract management, project accounting, expense reimbursement, and resource utilization reporting**. **Don't pitch Planner Plan 5 to a services business** — they need the financial / billing surface that only D365 Project Operations provides. **Don't pitch D365 Project Operations to an internal IT PMO** — they don't need the financial surface and Project Operations' Power Platform / Dataverse complexity is overkill.
- **Microsoft Project Desktop survives.** Microsoft has explicitly confirmed Project Desktop continues unaffected by the Project Online retirement. **Customers with individual schedulers who don't need team collaboration / portfolio surfaces can stay on Project Desktop alone** — Project Plan 1 / 3 / 5 (historically) and the new Planner Plan SKUs continue to include Project Desktop where appropriate. Quote Project Desktop standalone where the use case is single-user scheduling, not team / portfolio PPM.
- **Subscription billing for Project Server is a real change in cash-flow shape.** Customers who bought perpetual Project Server + SA in the 2010s are accustomed to a 3-year true-up cycle. PSSE's subscription model is annual / monthly, more predictable, and cumulatively more expensive over a 5+ year horizon. **Set expectations early** — "Project Server is now a subscription, like Microsoft 365" is the framing.
- **Workflow re-implementation is the friction point in PSSE migrations.** SharePoint Designer 2013 workflows (the dominant Project Server workflow technology through SP 2019) **don't carry forward modern**. Customers with deep workflow customization in Project Server 2019 face workflow re-authoring during the move to PSSE. Quote the workflow inventory + re-implementation phase as its own scope item.
- **Competitive landscape:**
  - **[[Microsoft Planner]] Plan 3 / Plan 5 (Microsoft, cloud)** — the dominant migration destination for internal PMO use cases. Same product team, same data model as Project for the Web — the easiest competitive answer to most Project Server inquiries.
  - **[[Dynamics 365 Project Operations]] (Microsoft, cloud)** — Microsoft's cloud destination for project-revenue / time-and-materials services businesses. Built on Dataverse / Power Platform, not on SharePoint.
  - **Smartsheet (cloud)** — the most common third-party PPM competitor in mid-market accounts; spreadsheet-shape PPM with portfolio / resource-management add-ons.
  - **Asana / Monday.com / ClickUp (cloud)** — work-management platforms competing with Planner Plan 1; less PPM-shaped than Project Server; right for agile / collaborative team work but lacking enterprise PPM depth.
  - **Workfront (Adobe, cloud)** — enterprise work-management platform; deep in marketing-ops and creative-services accounts.
  - **Planview / Clarity PPM (Broadcom) / OpenAir (NetSuite) / Mavenlink (Kantata)** — enterprise-PPM and PSA platforms competing with Project Server / D365 Project Operations on the heavier end. Common in financial services, large enterprise, and consulting accounts.
  - **Primavera P6 (Oracle)** — heavy enterprise PPM, especially construction, engineering, and capital-projects portfolios. Different problem-shape than Microsoft PPM (resource-loaded schedules at industrial scale); rare overlap in Microsoft-shop accounts.
  - **Jira Software + Jira Align (Atlassian)** — agile / SAFe portfolio management; common in development-led organizations.
- **Position vs alternatives:** for **Microsoft-shop internal PMOs**, **[[Microsoft Planner]] Plan 3 or Plan 5** is Microsoft's named cloud successor and typically the right answer. For **services businesses with project-revenue requirements**, **[[Dynamics 365 Project Operations]]** is the destination. For **regulated / sovereign / heavily-customized on-prem estates**, **Project Server SE** is the only on-prem option remaining. **For everyone with Project Server 2019 in production today, the migration deadline is real and dated July 14, 2026.**

## Related

- [[SharePoint Server]] — required prerequisite; Project Server SE installs on top of SharePoint Server SE
- [[Microsoft Planner]] — Microsoft's cloud PPM destination; Plan 3 / Plan 5 are the named successors to Project Online
- [[Dynamics 365 Project Operations]] — Microsoft's cloud destination for project-revenue / professional-services scenarios
- Microsoft Project Online — retiring Sep 30, 2026; the cloud counterpart to Project Server, now end-of-sale
- Microsoft Project Desktop — the desktop authoring application; continues unaffected by the cloud sunset
- [[SQL Server]] — required back-end for Project Server reporting databases
- [[Windows Server]] — required host OS (inherited from SharePoint Server SE prerequisites)
- [[Active Directory]] — required forest backbone for Windows / Claims authentication
- [[Microsoft Entra ID]] — OIDC modern auth provider (added in PSSE via SharePoint Server SE)
- [[Software Assurance]] — provides upgrade rights from Project Server 2019 perpetual to Project Server SE

## External links

- [Project Server 2019 lifecycle (Microsoft Learn)](https://learn.microsoft.com/en-us/lifecycle/products/project-server-2019)
- [Project Server Subscription Edition lifecycle (Microsoft Learn)](https://learn.microsoft.com/en-us/lifecycle/products/project-server-subscription-edition)
- [Software requirements for Project Server Subscription Edition (Microsoft Learn)](https://learn.microsoft.com/en-us/project/software-requirements-project-server-subscription-edition)
- [Microsoft Project Online is retiring — what you need to know (Microsoft Tech Community)](https://techcommunity.microsoft.com/blog/plannerblog/microsoft-project-online-is-retiring-what-you-need-to-know/4450558)
- [Planning Project Server and Project Online for business decision makers (Microsoft Learn)](https://learn.microsoft.com/en-us/project/planning-project-server-and-project-online-for-business-decision-makers)
- [SharePoint Server Subscription Edition (Microsoft 365)](https://www.microsoft.com/microsoft-365/sharepoint/sharepoint-server-subscription-edition)
