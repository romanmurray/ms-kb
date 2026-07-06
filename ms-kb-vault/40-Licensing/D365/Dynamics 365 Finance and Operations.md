---
type: license
suite: D365
sku-family: ERP
aliases: [D365 F&O, D365 Finance, D365 SCM, Dynamics 365 F&O]
best-for-industries:
  - "[[Manufacturing]]"
  - "[[Retail]]"
  - "[[Financial Services]]"
includes-products:
  - "[[Dynamics 365 Finance]]"
  - "[[Dynamics 365 Supply Chain Management]]"
  - "[[Dynamics 365 Commerce]]"
  - "[[Dynamics 365 Project Operations]]"
  - "[[Dynamics 365 Human Resources]]"
compatible-addons:
  - "[[Power BI Pro]]"
  - "[[Power Apps]]"
  - "[[Microsoft Fabric]]"
  - "[[Microsoft Cloud for Manufacturing]]"
  - "[[Microsoft Cloud for Retail]]"
  - "[[Microsoft Cloud for Financial Services]]"
tags: [license, d365, erp, finance]
url: https://www.microsoft.com/en-us/dynamics-365/products/finance
---

# Dynamics 365 Finance & Operations (licensing)

> Enterprise ERP family (AX lineage — distinct from [[Dynamics 365 Business Central]] SMB). Modular per-user pricing across five apps (Finance, SCM, Project Operations, Commerce, HR) plus two light-use tiers (Activity user, Team Members). Apps share a unified F&O backbone + Dataverse — attach math is central to the VAR conversation.

**Full-user tiers (per user/month, per app):**
- **Finance:** $210 — standard tier
- **Finance Premium:** $300 — adds advanced business performance management capabilities (Microsoft Copilot-driven planning + analytics)
- **Supply Chain Management:** $210 — standard tier
- **Supply Chain Management Premium:** $300 — adds Copilot-driven demand-planning capabilities
- **Commerce:** $210 — retail/POS/ecom
- **Commerce e-Commerce Add-on:** $4,000 — separate add-on for e-commerce management functionality (per MS pricing page)
- **Project Operations:** $135
- **Human Resources:** $135
- **Human Resources Self Service:** $4 — manager/employee self-service tier

**Light-use tiers (per user/month, covers all F&O apps):**
- **Activity user:** $50 — light/operations tasks across any F&O module (shop floor, warehouse, AP entry); does not include full transactional rights
- **Team Members:** $12 — read-only + self-service (time/expense/approvals)

**Subsequent qualifying app:** $30/user/month — a user's first F&O app is full price; apps 2+ attach at $30/user/month each (per MCA Product Terms "Prerequisites for Base and Attach user subscription licenses").

**Channels:** CSP/NCE, Web Direct (MCA-E), MPSA (Finance/SCM/Commerce/Project Operations/HR + Activity/Team Members + Sandbox + Operations Device), EA/EAS/SCE (full F&O family + Premium tiers + light-use + sandbox + capacity packs), EES (Student Offering — academic-priced for school admin/research). **Not in OVOVS Availability**.
**Cross-agreement notes:**
- **D365 Plan for Government exclusion** (per MCA Product Terms): SCM, Finance, Commerce, and Human Resources are **not available** in Dynamics 365 Plan for Government. Public-sector customers requiring these workloads must use the standard commercial cloud (or evaluate the GCC tenancy path).
- **F&O on-premises dual-use rights** (per EAEASSCE): customers with cloud SLs may install Dynamics 365 for Operations on-premises Server software for development/test/disaster-recovery contexts; rights apply per-app (Finance SL → Finance security roles, etc.).
- **F&O X++ source code modification** (per MCA): customers may modify the X++ application layer source code for SCM/SCM Premium, Finance/Finance Premium, Commerce, and Project Operations for internal use only.
- **Bookkeeping registration**: D365 Finance is registered as a Digital Standard Bookkeeping System with Danish Business Authority (registration `fob314877`); BC has a separate Spain compliance declaration.
- **OVOVS exclusion**: customers on Open Value/OVS/Open License do not get D365 server use rights regardless of tier.
- **Prices verified** against live MS pricing pages (April 2026). Finance Premium and SCM Premium tiers and Commerce e-Commerce Add-on were not in the previous note iteration; HR Self Service tier added.

## VAR positioning
- **The enterprise ERP default quote.** F&O is the go-to for customers evaluating SAP S/4HANA, Oracle Cloud ERP, Infor CloudSuite, NetSuite OneWorld, or JD Edwards. Customers outgrowing BC or replacing a legacy on-prem ERP at enterprise scale are the primary audience.
- **Attach math drives the quote.** A typical F&O deployment has Finance + SCM + Project Operations = $210 + $30 + $30 = $270 for a full-spectrum power user, NOT $555 if each were priced standalone. Always model the attach cost, not the headline per-app price.
- **Light-use tier discipline.** Activity users ($50) and Team Members ($12) are significant TCO levers. A typical mid-enterprise deployment has 5–10% power users (full tier) and 90%+ Activity + Team Members. Under-using these tiers is the #1 F&O over-licensing pattern on renewals.
- **Commerce = retail only.** Commerce is NOT a general-purpose ERP module; it's specifically for retail/POS/ecom. Don't quote Commerce unless the customer has a retail footprint.
- **vs BC upgrade framing.** Customers migrating from BC to F&O should be prepared for a full reimplementation — the code bases don't share anything. Pitch as platform migration + transformation opportunity, not tier step-up. See [[Dynamics 365 Business Central]] license note for SMB positioning.
- **Industry clouds.** [[Microsoft Cloud for Manufacturing]] / [[Microsoft Cloud for Retail]] / [[Microsoft Cloud for Financial Services]] wrap F&O with industry-specific capabilities and are natural upsell framing when the customer fits one of those verticals.

## Step-up paths
- **Team Members → Activity user** — when a light-use person needs transactional rights (AP entry, warehouse receiving, shop-floor execution).
- **Activity user → full app tier** — when the user's role expands to full transactional and configuration rights.
- **Single app → multi-app attach** — the central F&O economics motion; add apps at $30/user/month rather than full-price standalone.
- **BC → F&O** — platform migration, not tier step-up (see VAR positioning above).

## Compatible add-ons
- 🎫 [[Power BI Pro]] — custom reporting beyond F&O's built-in analytics
- 🎫 [[Power Apps]] — low-code extensions on the F&O Dataverse
- 🎫 [[Microsoft Fabric]] — for analytics on F&O data via OneLake
- 🎫 [[Microsoft Cloud for Manufacturing]] / [[Microsoft Cloud for Retail]] / [[Microsoft Cloud for Financial Services]] — industry-cloud wrappers

## Includes (products)
- [[Dynamics 365 Finance]]
- [[Dynamics 365 Supply Chain Management]]
- [[Dynamics 365 Commerce]]
- [[Dynamics 365 Project Operations]]
- [[Dynamics 365 Human Resources]]

## Includes (key features)
**Finance**
- GL, AP, AR, fixed assets, cash management
- Multi-entity, multi-currency
- Budgeting + planning
- Regulatory / statutory reporting

**Supply Chain Management**
- Manufacturing execution
- Warehouse management (Premium tier adds advanced WMS)
- Inventory + procurement
- Master planning
- Transportation management

**Commerce (retail-specific)**
- POS (in-store + mobile)
- Ecommerce storefront
- Call center
- Clienteling + loyalty
- Commerce Scale Unit (infrastructure meter for transactional scaling)

**Project Operations**
- Project pipeline (opportunity → quote → project)
- Resource management
- Time + expense capture
- Project accounting + revenue recognition
- Deployable on Dataverse standalone OR F&O-integrated

**Human Resources**
- Employee records, org structure, position management
- Benefits administration
- Leave / absence
- Compensation
- (Talent acquisition / LMS delivered via partner integrations, not built-in)

**Light-use tiers**
- **Activity user:** transactional data entry in a bounded scope (shop floor, warehouse, AP); no configuration rights
- **Team Members:** read across all modules; personal time/expense; approvals (not initiation) for AP / expense / time

## Best for
- **Company size:** mid-market to enterprise (typically 500+ employees)
- **Industries:** [[Manufacturing]], [[Retail]] (Commerce), [[Financial Services]], professional services (Project Operations), distribution
- **Replacing:** SAP ECC / S/4HANA, Oracle EBS / Cloud ERP, Infor, JD Edwards, NetSuite OneWorld

## External links
- [D365 Finance pricing](https://www.microsoft.com/en-us/dynamics-365/products/finance-pricing)
- [D365 Supply Chain Management pricing](https://www.microsoft.com/en-us/dynamics-365/products/supply-chain-management-pricing)
- [D365 Commerce pricing](https://www.microsoft.com/en-us/dynamics-365/products/commerce-pricing)
- [D365 Project Operations pricing](https://www.microsoft.com/en-us/dynamics-365/products/project-operations-pricing)
- [D365 Human Resources pricing](https://www.microsoft.com/en-us/dynamics-365/products/human-resources-pricing)
- [F&O docs](https://learn.microsoft.com/en-us/dynamics365/finance/)
