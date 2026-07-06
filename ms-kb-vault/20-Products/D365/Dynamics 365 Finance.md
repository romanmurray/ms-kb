---
type: product
suite: D365
category: erp
pillars: [Dynamics-365]
deployment-model: [cloud]
in-skus: [D365-Finance-and-Operations]
aliases: [D365 Finance]
related:
  - "[[Dynamics 365 Supply Chain Management]]"
  - "[[Microsoft Cloud for Financial Services]]"
tags: [product, d365, erp, finance]
url: https://learn.microsoft.com/en-us/dynamics365/finance/
---

# Dynamics 365 Finance

> Enterprise ERP — GL, AP, AR, fixed assets, budgeting, cash management, multi-entity, multi-currency. Part of the F&O family (formerly "Dynamics AX"); enterprise-tier — distinct lineage from [[Dynamics 365 Business Central]] (SMB ERP, NAV lineage).

## Tiers
- 🎫 **Dynamics 365 Finance** — $210/user/month (paid yearly) — full enterprise finance: GL, AP, AR, fixed assets, multi-entity/multi-currency, budgeting, statutory reporting
- 🎫 **Dynamics 365 Finance Premium** — $300/user/month (paid yearly) — adds Copilot-driven business performance management (planning, analytics, forecasting)

> Prices verified against [Finance pricing page](https://www.microsoft.com/en-us/dynamics-365/products/finance), April 2026. Licensing details (channels, attach math, cross-agreement notes) on [[40-Licensing/D365/Dynamics 365 Finance and Operations|the F&O license note]].

## Attach pricing
Subsequent qualifying D365 apps for the same user attach at **$30/user/month** (per MCA Product Terms). Finance is most often the first F&O app on a quote, with SCM/Project Operations/Commerce attaching at $30 each.

## F&O family
Finance shares infrastructure with the rest of the F&O family:
- [[Dynamics 365 Supply Chain Management]]
- [[Dynamics 365 Project Operations]]
- [[Dynamics 365 Commerce]]
- [[Dynamics 365 Human Resources]]

These share a unified F&O backbone + Dataverse and are typically bought together.

## Built on
- [[Microsoft Dataverse]]

## Where it surfaces

- **F&O web client** — `*.dynamics.com`; primary admin and power-user interface for GL, AP, AR, fixed assets, multi-entity workflows
- **F&O mobile app** — iOS and Android; expense submission, approvals, time entry
- **Excel data add-in** — read/write Excel integration for journal entries, budget uploads, master-data maintenance — heavily used by finance power users
- **[[Power BI]]** — Finance Insights workspace + pre-built financial-reporting content (consolidated balance sheet, P&L, cash flow); ledger-level slicers for multi-entity reporting
- **[[Microsoft 365 Copilot]] / Finance Copilot** — month-end-close acceleration, anomaly detection, narrative drafting per release wave (verify GA at quote time)
- **[[Power Automate]] / [[Power Apps]]** — Dataverse-backed F&O entities accessible via Power Platform connectors for custom approval flows and side-app extensions
- **Outlook integration** — approvals routing for invoice / vendor / journal approvals via Outlook adaptive cards
- **Electronic Reporting framework** — country-localized statutory reports (tax filings, e-invoicing, regulatory submissions) generated from F&O directly

## Not the same as

| | What it is | Relationship to D365 Finance |
|---|---|---|
| **[[Dynamics 365 Business Central]]** | SMB ERP (NAV lineage) | Different product, different codebase, different segment. BC is sub-$50M revenue / single-entity / NAV upgrade path. Finance is enterprise / multi-entity. They share almost no code |
| **SAP S/4HANA Finance** | Enterprise ERP, SAP's flagship | The primary enterprise competitor. SAP wins on tier-1 reference customers + manufacturing depth + SAP-shop ecosystem; Finance wins on Microsoft 365 integration + Power Platform extensibility + lower TCO for non-SAP-shop enterprises |
| **Oracle Cloud ERP (Fusion Applications)** | Enterprise cloud ERP | Direct enterprise competitor. Strong on financial-services + government verticals; Finance wins on Microsoft-shop integration + Copilot integration |
| **NetSuite (Oracle)** | Cloud ERP for SMB-to-mid-market | NetSuite competes below Finance's range; the BC vs NetSuite conversation is more common than Finance vs NetSuite. Finance becomes relevant for NetSuite customers exceeding NetSuite's multi-subsidiary depth |
| **Workday Financial Management** | Cloud ERP, Workday HCM-adjacent | Workday wins on services-firm + higher-education references; Finance wins on manufacturing + retail + commercial enterprise. Workday-shop customers (already on Workday HCM) often select Workday Financials by default |
| **Sage Intacct** | Cloud financials for SMB-to-mid-market | Below Finance's range; common in nonprofit and SaaS-revenue-recognition use cases |
| **Microsoft Dynamics AX (legacy)** | Pre-D365 enterprise ERP | AX is the codebase ancestor of F&O / Finance. Customers on AX 2009 / AX 2012 upgrade to D365 Finance as the cloud successor — partner-led migration projects |
| **Dynamics 365 Finance Premium** | $300/user/month Premium tier | Adds Copilot-driven business performance management (planning, analytics, forecasting) on top of base Finance. Most customers buy base Finance and add Premium for the FP&A team only — not whole-company entitlement |

## VAR positioning

- **Premium tier ($90 gap from base) is FP&A-team scoped, not whole-company.** Customers commonly mis-quote Premium as a tenant-wide upgrade. The right model: base Finance for accounting (~all GL/AP/AR users) + Premium for the FP&A team (planning, forecasting, analytics — typically 5–20 users). The Copilot-driven business-performance-management features in Premium are valuable for that audience specifically; over-quoting Premium tenant-wide inflates the deal needlessly.
- **Multi-entity / multi-currency is the sharpest BC-vs-Finance differentiator.** If a customer has 2+ legal entities, multi-currency consolidation, inter-company eliminations, or country-specific statutory reporting requirements, Finance is correct. BC handles single-entity workflows well; multi-entity requires partner-built BC extensions that often cost more than Finance's $30 attach.
- **Always paired with [[Dynamics 365 Supply Chain Management]]** for manufacturing / distribution / retail customers. The full F&O footprint is Finance + SCM + (Project Operations or Commerce or HR depending on industry). Finance alone is rare outside services firms.
- **Implementation is partner-led and substantial.** Tier-1 GSI partners (Avanade, EY, Deloitte, KPMG, PwC, HSO, Sikich, RSM) run multi-quarter implementations. Greenfield F&O implementation typically 6–18 months. Quote partner services explicitly; "Microsoft will set this up" is incorrect framing.
- **Channel availability matters.** F&O is sold through MCA / EA / EAEASSCE / MPSA per [[40-Licensing/D365/Dynamics 365 Finance and Operations|F&O license note]]. Customers on EA renewing into NCE need to plan channel transition explicitly.
- **Microsoft Cloud for Financial Services wrapper** — [[Microsoft Cloud for Financial Services]] bundles Finance + Customer Insights + adjacent FSI-specific Microsoft tooling. Position for FSI customers RFP'ing against SAP S/4HANA + Oracle Cloud ERP. The wrapper adds industry accelerators on top of Finance's core.
- **AX-to-D365 Finance migration is a real motion.** Many customers still on AX 2012 (mainstream support ended October 2021; extended support October 2024). The migration to D365 Finance is the only Microsoft-recommended cloud path. Partner-led tooling exists; full re-implementation is more common than lift-and-shift.
- **Competitive landscape:** SAP S/4HANA, Oracle Cloud ERP, Workday Financial Management, NetSuite (low end), Infor CloudSuite, Acumatica, IFS Cloud (asset-intensive industries). Finance wins on Microsoft 365 integration depth + Power Platform extensibility + Copilot integration + lower TCO outside SAP-shop accounts. Loses on tier-1 manufacturing reference base (SAP) + financial-services + government reference base (Oracle) + Workday-shop captive accounts.

## Related
- [[Dynamics 365 Supply Chain Management]] — almost always paired with Finance in enterprise deployments
- [[Microsoft Cloud for Financial Services]] — industry-cloud wrapper for FSI deployments

## External links
- [D365 Finance pricing](https://www.microsoft.com/en-us/dynamics-365/products/finance)
- [D365 Finance docs](https://learn.microsoft.com/en-us/dynamics365/finance/)
