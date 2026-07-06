---
type: product
suite: Copilot
category: ai
pillars: [Copilot]
deployment-model: [cloud]
aliases: [Copilot for Finance, Microsoft 365 Copilot for Finance, M365 Copilot for Finance, Finance agent]
best-for-roles:
  - "[[Information Worker]]"
part-of:
  - "[[Microsoft 365 Copilot]]"
prerequisites:
  - "[[Microsoft 365 Copilot]]"
tags: [product, copilot, finance, role-based]
url: https://www.microsoft.com/en-us/microsoft-365/business/microsoft-365-copilot-for-finance
---

# Finance in Microsoft 365 Copilot

> **Role-scoped finance capability inside [[Microsoft 365 Copilot]].** Excel-first experience for variance analysis, data reconciliation, close prep, audit support, and customer risk review. Connects to D365 Finance, SAP, Oracle NetSuite, Sage. As of October 2025 this is INCLUDED in M365 Copilot at no additional cost — it is no longer a standalone SKU.

## Licensing

- **Included in [[Microsoft 365 Copilot]]** at no additional cost (October 2025 onward)
- Previously sold as "Microsoft 365 Copilot for Finance" — standalone or add-on tier alongside the Sales / Service variants. **Those SKUs are retired.**
- A supporting ERP / ledger connector license may still be required — see "Works with"

## Rename history

- **Copilot for Finance**
- → **Microsoft 365 Copilot for Finance**
- → **Finance in Microsoft 365 Copilot**
- → **Finance agent** (current — Microsoft has applied the same "agent" rename pattern as [[Sales in Microsoft 365 Copilot|Sales agent]] across the role-Copilot family; verify per-customer naming at quote time)

## What it does

An Excel-centric AI assistant focused on the finance workflow:

- **Variance analysis** — paste actuals vs budget into Excel; the capability surfaces the outlier rows with narrative explanations
- **Reconciliation** — AP/AR reconciliation (invoice vs ledger, customer payment matching)
- **Customer risk review** — synthesizes collections history, payment patterns, and flagged invoices for AR teams
- **Close / audit prep** — builds workpaper summaries, ties out balances, generates audit-ready documentation
- Integrates as a task-pane app inside [[Microsoft Excel]] — feels Excel-native rather than separate

## Works with

- **[[Microsoft Excel]]** — primary surface
- **ERP connectors:** [[Dynamics 365 Finance]], SAP, Oracle NetSuite, Sage Intacct
- **Data sources:** Excel files in OneDrive/SharePoint, structured ledger exports, [[Microsoft Purview Data Governance|Purview]]-indexed finance datasets

## Prerequisites

- [[Microsoft 365 Copilot]] license on the assigned user
- Supported commercial M365 plan (E3/E5/Business Premium baseline)
- Excel desktop or web with Copilot enabled
- Connector licensing if pulling from SAP / Oracle (separate contractual pieces)

## VAR positioning

- **Bundled ≠ free.** The Copilot capability is now no-additional-cost inside [[Microsoft 365 Copilot]], but finance-team ERP / ledger connectors and the underlying ERP license remain priced separately. **The VAR motion is the M365 Copilot line and any connector licenses — not a separate Copilot-for-Finance add-on.**
- **Lead with workflow, not price.** The question isn't the old "$30 vs $50" math — it's whether the finance team's month-end close (historically 7–10 days) gets compressed. Customers who measure close-time reduction close faster than customers comparing price sheets.
- **Procurement trap (still real):** enterprise finance teams often try to scope this as an Excel add-in purchase and dodge the underlying [[Microsoft 365 Copilot]] license. It doesn't work that way — the Finance capability rides on the M365 Copilot entitlement. Surface the full stack (M365 Copilot + ERP connectors where required) early.
- **Legacy quotes:** any proposal or renewal still showing "Copilot for Finance $30/user/month" or "$20 add-on" needs re-paper. Customers should NOT be paying a standalone line item for this anymore.
- **Evaluate against SAP Joule, Oracle Fusion AI, Workday AI.** Customers with non-Microsoft ERPs often already have vendor-native AI roadmaps. Finance in M365 Copilot wins on Excel depth and cross-ERP flexibility; loses when the customer is standardizing on their ERP vendor's AI stack.

## External links

- [Microsoft 365 Copilot Enterprise pricing](https://www.microsoft.com/en-us/microsoft-365-copilot/pricing/enterprise) — explicitly lists Sales, Service, and Finance agents as included in the $30 tier
- The standalone `business/microsoft-365-copilot-for-finance` marketing URL has been retired — Finance capability is now folded into the M365 Copilot agent surface
