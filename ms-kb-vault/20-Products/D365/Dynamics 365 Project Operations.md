---
type: product
suite: D365
category: erp
pillars: [Dynamics-365]
deployment-model: [cloud]
in-skus: [D365-Finance-and-Operations]
aliases: [D365 Project Operations, Project Operations]
related:
  - "[[Dynamics 365 Sales]]"
  - "[[Microsoft 365]]"
tags: [product, d365, erp, professional-services]
url: https://learn.microsoft.com/en-us/dynamics365/project-operations/
---

# Dynamics 365 Project Operations

> End-to-end project management for services organizations — pipeline, resourcing, time and expense capture, project accounting, billing, and revenue recognition. Competes with Kantata (formerly Mavenlink/Kimble), NetSuite SRP, and SAP S/4HANA Professional Services.

## Tiers
- 🎫 **Project Operations** — $135/user/month (paid yearly) — full product for project managers, resource managers, and practice leaders
- 🎫 **Team Members** — $12/user/month (paid yearly) — F&O light-use tier covering time/expense entry and status updates across all F&O modules (consultants/contractors)

> Prices verified against [Project Operations pricing page](https://www.microsoft.com/en-us/dynamics-365/products/project-operations), April 2026. Licensing details (channels, attach math, cross-agreement notes) on [[40-Licensing/D365/Dynamics 365 Finance and Operations|the F&O license note]].

## Deployment flavors
Project Operations is deployed in two configurations depending on the backing ERP:

- **Project Operations on Dataverse** — standalone; no F&O backbone required. Faster to implement; suitable for professional-services firms that don't need enterprise ERP.
- **Project Operations integrated with F&O** — deployed on the [[Dynamics 365 Finance]] + [[Dynamics 365 Supply Chain Management]] backbone. Required for complex multi-entity, multi-currency project accounting.

## Attach pricing
Subsequent qualifying D365 apps for the same user attach at **$30/user/month** (per MCA Product Terms). Project Operations is commonly bundled with Finance and SCM as part of an F&O deployment.

## F&O family
Project Operations shares infrastructure with the rest of the F&O family when deployed in the integrated configuration:
- [[Dynamics 365 Finance]]
- [[Dynamics 365 Supply Chain Management]]
- [[Dynamics 365 Commerce]]

## Built on
- [[Microsoft Dataverse]]

## Where it surfaces

- **Project Operations web client** — `*.dynamics.com`; primary admin and PM interface for project planning, resourcing, billing
- **[[Project for the web]]** — task / schedule planning surface (the modern successor to Microsoft Project Online); Project Operations integrates with Project for the web for scheduling visualizations
- **Outlook integration** — calendar-based time entry, expense submission via Outlook add-in
- **[[Microsoft Teams]] timesheet entry** — weekly time entry routed through a Teams app for consultants and contractors; replaces the old Project Online timesheet UX
- **[[Power BI]]** — pre-built Project Operations content (utilization, project margin, pipeline-to-billing, resource demand)
- **[[Microsoft 365 Copilot]] / Project Copilot** — project status updates, resource recommendations, billing assistance per release wave (verify GA at quote time)
- **[[Power Apps]]** — custom approval flows and side apps (timesheet approvers, expense reviewers, project-creation portals) backed by Dataverse-stored Project entities
- **Microsoft Project Server / Microsoft Project Online (legacy)** — separate product; not the same as Project Operations (see Not-the-same-as)

## Not the same as

| | What it is | Relationship to D365 Project Operations |
|---|---|---|
| **[[Project for the web]]** | Modern Microsoft Project (planning + scheduling); replaces Project Online | Project for the web is the **task/scheduling surface**; Project Operations is the **billing / finance / resourcing system** that sits on top. Project for the web ≠ Project Operations — they integrate but cover different scope |
| **Microsoft Project Online (legacy)** | Older Microsoft Project Server cloud version | Microsoft Project Online is being de-emphasized in favor of Project for the web. Project Operations is its successor for the project-accounting use case; Project for the web is its successor for scheduling-only use cases |
| **Microsoft Project Server (on-prem)** | On-premises Project Server | On-prem product; Microsoft is steering customers to Project for the web + Project Operations for cloud. Project Server still ships but no clean successor for on-prem-only customers |
| **Kantata** (formerly Mavenlink + Kimble) | Services-firm SaaS PSA | Direct competitor for professional-services firms. Kantata wins on UX maturity + services-firm-only references; Project Operations wins on Microsoft 365 integration + F&O attach for services firms also needing finance |
| **NetSuite SRP / OpenAir** | NetSuite's services-resource-planning module | Direct competitor in NetSuite-shop accounts. Common selection criterion: which ERP family the customer is on. NetSuite-shop = OpenAir; Microsoft-shop = Project Operations |
| **SAP S/4HANA Professional Services** | SAP services-firm tier of S/4HANA | SAP-shop competitor. SAP wins for SAP-shop services firms; Project Operations wins for Microsoft-shop services firms |
| **Project Operations on Dataverse** vs **Project Operations integrated with F&O** | Two deployment configurations | Dataverse: standalone, faster implementation, no F&O backbone. Integrated: full F&O backbone for complex multi-entity / multi-currency / inter-company project accounting. Decide deployment configuration **before** quoting — they have materially different implementation scopes |
| **Team Members tier ($12/u/mo)** | F&O-family light-use tier | Covers time / expense entry across **all** F&O modules, not just Project Operations. Earlier note framed this as $8 (BC Team Members price) — corrected to $12 (F&O Team Members) |

## VAR positioning

- **The deployment-flavor decision is the leading question on every quote.** Project Operations on Dataverse vs Integrated with F&O — different implementation scope, different price, different timeline. Services firms with simple project accounting belong on Dataverse; services firms inside enterprise customers needing multi-entity / multi-currency belong on Integrated. Customers asking "Project Operations or Project for the web?" usually need Project Operations on Dataverse — surface the decision tree early.
- **Sales-to-Project handoff is a real wedge.** Opportunity in [[Dynamics 365 Sales]] flows directly to a Project Operations project quote without re-keying. Selling Project Operations to a customer already on Sales is the cleanest motion; standalone Project Operations against Kantata is harder.
- **Team Members at $12 is significant cost savings** for occasional users (timesheet-only consultants, expense submitters, status updaters). On a 100-employee services firm with 20 PMs + 80 consultants, full Project Operations licensing ($135 × 100) vs PMs full + consultants Team Members ($135 × 20 + $12 × 80) is $13,500 vs $3,660 — a $9,840/month difference.
- **Microsoft Project Online is being wound down.** Customers on Project Online evaluating the Microsoft cloud roadmap should hear: scheduling moves to Project for the web; project-accounting moves to Project Operations. Microsoft has not announced a hard end-of-life date but the product is in deprecation posture.
- **Microsoft does not ship a native PSA-grade resource-utilization optimizer.** For services firms running deep resource-optimization workflows (skills-matching at scale, multi-objective utilization optimization, predictive bench analytics), Kantata and Mavenlink (now Kantata) have more mature tooling. Project Operations + Power BI + a partner-built optimization layer is the typical workaround.
- **Tier-1 GSI implementation pattern.** Avanade, Deloitte, EY, Hitachi Solutions, HSO, Sikich, RSM. Greenfield Project Operations 4–9 months on Dataverse; 9–15 months Integrated with F&O.
- **Competitive landscape:** Kantata (services-firm PSA leader), NetSuite SRP / OpenAir, SAP S/4HANA Professional Services, FinancialForce PSA (now Certinia), Workday Professional Services Automation, Replicon, BigTime. Project Operations wins on Microsoft 365 integration + Sales-to-Project handoff + F&O attach. Loses on services-firm-only UX maturity (Kantata) and tier-1 SAP-shop accounts (S/4HANA PS).

## Related
- [[Dynamics 365 Sales]] — opportunity-to-project handoff (opportunity becomes project quote)
- [[Microsoft 365]] — time/expense entry surfaces in Outlook and Teams

## External links
- [D365 Project Operations pricing](https://www.microsoft.com/en-us/dynamics-365/products/project-operations-pricing)
- [D365 Project Operations docs](https://learn.microsoft.com/en-us/dynamics365/project-operations/)
