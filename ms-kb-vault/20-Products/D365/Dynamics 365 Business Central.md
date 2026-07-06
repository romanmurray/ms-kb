---
type: product
suite: D365
category: erp
pillars: [Dynamics-365]
deployment-model: [cloud]
in-skus: [D365-Business-Central]
aliases: [BC, Business Central, NAV]
related:
  - "[[Dynamics 365 Finance and Operations]]"
  - "[[Microsoft Dataverse]]"
  - "[[Power BI]]"
  - "[[Power Automate]]"
  - "[[Power Apps]]"
  - "[[Microsoft Teams]]"
  - "[[Microsoft Outlook]]"
  - "[[Microsoft Excel]]"
  - "[[Microsoft 365 Copilot]]"
tags: [product, d365, erp, smb]
url: https://learn.microsoft.com/en-us/dynamics365/business-central/
---

# Dynamics 365 Business Central

> SMB ERP — successor to Dynamics NAV. Different lineage from D365 Finance and the rest of the F&O family — BC's codebase descends from NAV (acquired by Microsoft 2002, originally Navision); F&O descends from Axapta (acquired 2002, originally Damgaard). Customers commonly conflate the two; they are separate products with separate ISV ecosystems and migration paths.

## Tiers
- 🎫 **Essentials** — $80/user/month (paid yearly) — financials, sales, purchasing, inventory, projects
- 🎫 **Premium** — $110/user/month (paid yearly) — adds service management, manufacturing
- 🎫 **Team Members** — $8/user/month (paid yearly) — read + light edit (timesheets, expense, lookups, approvals)

> Prices verified against [BC pricing page](https://www.microsoft.com/en-us/dynamics-365/products/business-central/pricing), April 2026. Licensing details (channels, MCA-only restriction, cross-agreement notes) on [[40-Licensing/D365/Dynamics 365 Business Central|the BC license note]].

## Built on
- [[Microsoft Dataverse]] — shared data plane

## Where it surfaces

- **BC web client** — `businesscentral.dynamics.com`; primary admin and power-user interface
- **BC mobile app** — iOS and Android; expense entry, approvals, key-record lookups
- **Outlook integration** — BC Outlook add-in surfaces customer / vendor records inline in Outlook for quote-to-invoice context; quote-from-email is a common workflow
- **[[Microsoft Teams]] integration** — BC records embeddable in Teams channels; approvals route to Teams adaptive cards
- **Excel integration** — Edit-in-Excel for bulk record updates; Excel data add-in for budgets and journals
- **[[Power BI]]** — pre-built BC content packs for financials and inventory analytics
- **[[Power Automate]] / [[Power Apps]]** — Dataverse-backed BC entities accessible via Power Platform connectors for custom workflows

## Not the same as

| | What it is | Relationship to BC |
|---|---|---|
| **[[Dynamics 365 Finance]]** | Enterprise ERP, multi-entity / multi-currency, F&O lineage (Axapta) | Distinct codebase + ecosystem; BC is SMB, F&O is enterprise. Migrating from BC to F&O is effectively re-implementation, not a tier step-up |
| **[[Dynamics 365 Finance and Operations]]** | Umbrella over the F&O family | BC is NOT part of the F&O family — different product lineage |
| **QuickBooks (Intuit)** | SMB accounting; sub-$10M typical | QuickBooks is the volume incumbent below BC's range; common upgrade target when companies outgrow QuickBooks's multi-entity / inventory limits |
| **NetSuite (Oracle)** | Cloud ERP for SMB-to-mid-market | Closest direct competitor in BC's range. NetSuite wins on multi-subsidiary depth and revenue recognition complexity; BC wins on Microsoft 365 integration depth and partner-led-implementation pricing |
| **Sage Intacct** | Cloud financials for SMB-to-mid-market | Strong on financial-services and SaaS-revenue-recognition use cases; BC is broader (inventory, manufacturing in Premium) |
| **SAP Business One** | SAP's SMB ERP product | Direct competitor in BC's range; loses on Microsoft 365 integration; wins on SAP brand recognition for SAP-shop subsidiaries |
| **Microsoft Dynamics NAV / Microsoft Dynamics GP** | Legacy on-prem ERP products | NAV → BC is a real upgrade path Microsoft markets actively. GP support continues but no clean Microsoft-recommended cloud upgrade path; many GP customers migrating to BC via partner-led tooling |

## VAR positioning

- **Most underrated D365 SKU for sub-$50M revenue companies.** BC is genuinely competitive against NetSuite + Sage Intacct + SAP Business One — Microsoft 365 integration depth is the wedge most customers under-weight. Lead with the Outlook + Teams + Excel + Power BI integration story, not the feature checklist.
- **Premium adds manufacturing — common upsell.** $30/user/month tier gap (Essentials $80 → Premium $110). Customers running light manufacturing (kitting, assembly, light job costing) often buy Essentials and try to extend; pulling them to Premium up front is cleaner than partner-built Essentials extensions.
- **Team Members are a real cost saver — surface them up front.** $8/user/month for read + light-edit users (executives, timesheet-only, approvers). On a 200-employee deployment with 20 BC power users + 180 occasional users, Team Members ($1,440/mo) vs full Essentials ($14,400/mo) is a $13K/month difference — a deal-defining number that VARs sometimes don't quote because the cost is in their interest.
- **NAV-to-BC migration is partner-led.** Microsoft has tooling but the lift is real (custom NAV objects, ISV add-ons, data migration). Quote partner services explicitly; "BC is just NAV in the cloud" is a misleading frame that creates implementation surprises.
- **MCA-only channel restriction** (per [[40-Licensing/D365/Dynamics 365 Business Central|BC license note]]) — BC cannot be sold through legacy EA/MPSA/OVOVS channels; only MCA / NCE / partner CSP. Surface this proactively with EA-renewal customers who expect to add BC mid-term.
- **ISV ecosystem is the second-order value prop.** Mature partner-built extensions for industry-specific functionality (food and beverage, distribution, manufacturing verticals, real estate) are often the deciding factor against NetSuite. Always check AppSource for vertical fit before pitching base BC.
- **Don't pitch BC against F&O for the same customer.** They serve different segments. If a customer is genuinely between BC Premium and F&O, that's a sub-$100M revenue company with multi-entity / multi-currency complexity — F&O is correct. Below ~$50M revenue or single-entity, BC is correct. The $50–100M zone is the only legitimate BC-vs-F&O conversation.
- **Competitive landscape:** NetSuite (Oracle), Sage Intacct, SAP Business One, Acumatica, Odoo, QuickBooks Enterprise (uplift), SYSPRO. BC wins on Microsoft 365 integration + Microsoft brand trust + partner ecosystem. Loses on multi-subsidiary depth (NetSuite), SaaS revenue recognition (Intacct), and verticalized prebuilt content (Acumatica, SYSPRO).

## Related
- [[Dynamics 365 Finance and Operations]] — distinct enterprise ERP family (different lineage)
- [[Microsoft Dataverse]] — shared data plane
- [[Power BI]] / [[Power Automate]] / [[Power Apps]] — Power Platform integration via Dataverse
- [[Microsoft Teams]] / [[Microsoft Outlook]] / [[Microsoft Excel]] — primary M365 integration surfaces
- [[Microsoft 365 Copilot]] — Copilot in BC (preview / GA per release wave; verify at quote time)

## External links
- [Business Central docs](https://learn.microsoft.com/en-us/dynamics365/business-central/)
- [BC pricing page](https://www.microsoft.com/en-us/dynamics-365/products/business-central/pricing)
