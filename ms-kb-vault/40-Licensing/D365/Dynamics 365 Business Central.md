---
type: license
suite: D365
sku-family: BC
aliases: [BC, D365 BC, Dynamics 365 Business Central license]
best-for-industries:
  - "[[Manufacturing]]"
includes-products:
  - "[[Dynamics 365 Business Central]]"
compatible-addons:
  - "[[Power BI Pro]]"
  - "[[Microsoft 365 Business Premium]]"
tags: [license, d365, smb, erp]
url: https://www.microsoft.com/en-us/dynamics-365/products/business-central
---

# Dynamics 365 Business Central (licensing)

> SMB ERP (NAV lineage — distinct from F&O family). Three named-user types: Essentials (financials), Premium (Essentials + manufacturing + service management), Team Members (light/read-only).

**Tiers & price (per user/month):**
- **Essentials:** $80 — financials, sales, purchasing, inventory, projects
- **Premium:** $110 — Essentials + service management + manufacturing
- **Team Members:** $8 — read + light edit (timesheets, expense, lookups)

**Channels:** **CSP/NCE and Web Direct (MCA-E) only.** Per EAEASSCE Product Terms footnote: BC is "*Only available for Microsoft Cloud Agreement (MCA)*" — the only D365 application family with this restriction. **Not carried in MPSA, EA/EAS/SCE, OVOVS, or EES Availability.** Volume-licensing customers cannot acquire BC via their existing EA or MPSA agreement; they must add an MCA agreement specifically for BC.
**Cross-agreement notes:**
- **MCA-only restriction** is the most important sales gate for BC: any customer asking for BC under their existing EA needs to be redirected to a parallel MCA agreement (or CSP partner). This is also the reason BC is heavily channel-led (small partner ecosystem owns most BC deployments).
- **BC on-premises dual-use rights**: customers with active BC cloud subscriptions may install BC on-premises server software on a network/shared server for users assigned a qualifying SL (per MCA Product Terms).
- **Country-specific compliance**: BC complies with Danish Business Authority bookkeeping registration (`fob467715`) and Spanish billing-system declaration. Reseller responsibility for local versions where Microsoft does not provide one.
- **Prices verified** against live BC pricing page (April 2026). Essentials raised from $70 → $80 and Premium from $100 → $110 since the previous note iteration; Team Members $8 unchanged.

## VAR positioning
- **The SMB ERP default quote.** BC is the go-to for 10–500 employee businesses replacing QuickBooks Enterprise, NetSuite, Sage Intacct, or Acumatica. The ISV ecosystem (LSRetail for retail, Insight Works for manufacturing, Tasklet for warehouse, etc.) is deep and sustains this SKU in verticals where BC out-of-the-box is insufficient.
- **Premium upsell.** The tier gap is $30/user/month. When manufacturing, service management, or job costing comes into scope, Premium pays for itself quickly. Watch for BC customers on Essentials who've grown into manufacturing — the upsell opportunity is usually latent.
- **Team Members economy.** Execs, managers, warehouse associates, and timekeepers who only need read + light-edit should be on $8 Team Members, not full seats. Common over-licensing trap in existing BC tenants — worth auditing on renewals.
- **BC vs F&O positioning.** Do NOT pitch BC against [[Dynamics 365 Finance]] / [[Dynamics 365 Supply Chain Management]]. BC is NAV lineage (SMB); F&O is AX lineage (enterprise). They share almost no code. Customers exceeding ~500 employees or needing multi-entity / multi-currency / complex inter-company should be on F&O. The wrong choice at purchase time is a very expensive migration later.

## Step-up paths
- **Essentials → Premium** — when service management, manufacturing, or advanced job costing needs appear.
- **Team Members → Essentials** — when a user's scope expands from read/light to transactional work.
- **BC → F&O family** — when the customer outgrows SMB scale; this is a platform migration, not a tier step-up. See [[Dynamics 365 Finance and Operations]] license note.

## Compatible add-ons
- 🎫 [[Power BI Pro]] — custom reporting beyond BC's built-in analytics
- 🎫 [[Microsoft 365 Business Premium]] — common pairing for sub-300-seat SMBs

## Includes (products)
- [[Dynamics 365 Business Central]]

## Includes (key features)
**Essentials**
- General ledger, AP / AR, cash management, fixed assets
- Sales + purchasing (order management, quotes, invoices)
- Inventory + basic warehouse
- Project accounting (time + expense against jobs)

**Premium (adds to Essentials)**
- Service management (service orders, contracts, dispatch)
- Manufacturing (BOMs, production orders, shop floor, capacity planning)

**Team Members (limited-rights tier)**
- Read across all modules
- Personal time + expense entry
- Approvals (but not initiation) for AP / expense / time

## Best for
- **Company size:** 10–500 employees
- **Industries:** [[Manufacturing]] (Premium), distribution, professional services, SMB retail (common pairing with LS Retail ISV)
- **Replacing:** QuickBooks Enterprise, NetSuite, Sage Intacct, Acumatica, Xero+add-ons

## External links
- [D365 Business Central pricing](https://www.microsoft.com/en-us/dynamics-365/products/business-central/pricing)
- [D365 Business Central docs](https://learn.microsoft.com/en-us/dynamics365/business-central/)
