---
type: product
suite: D365
category: erp
pillars: [Dynamics-365]
deployment-model: [cloud]
in-skus: [D365-Finance-and-Operations]
aliases: [D365 Commerce]
related:
  - "[[Dynamics 365 Customer Insights]]"
  - "[[Microsoft Cloud for Retail]]"
tags: [product, d365, retail]
url: https://learn.microsoft.com/en-us/dynamics365/commerce/
---

# Dynamics 365 Commerce

> Unified commerce for retail — POS, ecommerce, call center, clienteling, and back-office inventory/merchandising. Part of the F&O family (formerly "Dynamics AX"); shares infrastructure with Finance, SCM, and Project Operations.

## Tiers
- 🎫 **Dynamics 365 Commerce** — $210/user/month (paid yearly) — full store, ecommerce, call center, HQ merchandising
- 🎫 **e-Commerce Add-on** — $4,000/user/month (paid yearly) — separate add-on listed on the Commerce pricing page for ecommerce management functionality
- 🎫 **Commerce Scale Unit** — infrastructure meter, not a user SKU — scales the transactional layer (POS + ecom) independently from HQ. Priced per unit; sized by concurrent-peak transactions.

> Prices verified against [Commerce pricing page](https://www.microsoft.com/en-us/dynamics-365/products/commerce/pricing), April 2026. Licensing details (channels, attach math, cross-agreement notes) on [[40-Licensing/D365/Dynamics 365 Finance and Operations|the F&O license note]].

## Attach pricing
Subsequent qualifying D365 apps for the same user attach at **$30/user/month** (per MCA Product Terms). Commerce is commonly bought alongside [[Dynamics 365 Finance]] and [[Dynamics 365 Supply Chain Management]] as part of a full F&O deployment.

## F&O family
Commerce shares infrastructure with the rest of the F&O (Finance & Operations) family:
- [[Dynamics 365 Finance]]
- [[Dynamics 365 Supply Chain Management]]
- [[Dynamics 365 Project Operations]]

These are typically licensed together for mid-market-to-enterprise retail and are deployed on a shared Dataverse + Commerce Scale Unit footprint.

## Built on
- [[Microsoft Dataverse]]

## Where it surfaces

- **Modern POS / Cloud POS / Store Commerce app** — point-of-sale clients running on Windows + iOS + Android tablets in physical retail locations
- **e-Commerce storefront** — Microsoft-hosted Commerce storefront for direct-to-consumer web sales; multi-site, multi-language, multi-currency
- **Call center** — order-taking, customer service, returns processing for catalog/phone-order channels
- **HQ merchandising client** — F&O web client (`*.dynamics.com`) — assortment, pricing, promotions, sourcing, store management
- **Customer support center** — clienteling app for in-store associates (customer history, recommendations, save-the-sale)
- **Hardware Station** — local Windows service that bridges POS to retail peripherals (receipt printers, barcode scanners, payment terminals, scales)
- **[[Power BI]]** — pre-built Commerce content for sales-by-channel, inventory aging, top SKU reporting
- **[[Microsoft 365 Copilot]] / Commerce Copilot** — assortment-planning + product-content drafting per release wave (verify GA at quote time)

## Not the same as

| | What it is | Relationship to D365 Commerce |
|---|---|---|
| **Shopify Plus** | Mid-market SaaS e-commerce platform | Shopify wins on e-commerce-only deployments + theme ecosystem + lower per-store TCO. D365 Commerce wins on **unified commerce** (POS + ecom + back-office on one ledger) — the wedge for retailers running both physical and digital |
| **SAP Commerce Cloud (Hybris)** | Enterprise omnichannel e-commerce | Direct competitor for unified commerce in enterprise retail. SAP Commerce wins for SAP-shop retailers; D365 Commerce wins for Microsoft-shop retailers + tighter F&O finance integration |
| **Salesforce Commerce Cloud (Demandware)** | Enterprise e-commerce SaaS | Strong on B2C personalization + headless deployments. D365 Commerce wins on unified POS + back-office; loses on standalone e-commerce sophistication |
| **Oracle Retail (Xstore + RMS)** | Enterprise retail suite | Direct competitor for tier-1 retail. Oracle wins on tier-1-retailer reference customers; D365 Commerce wins on cloud-native + Microsoft 365 integration |
| **[[Dynamics 365 Business Central]] retail** | BC's light retail extensions / partner add-ons | BC handles SMB retail (single-store, low SKU count); D365 Commerce is for multi-store / multi-channel / enterprise retail |
| **Microsoft Dynamics RMS / AX for Retail (legacy)** | Pre-D365 retail products | RMS was end-of-lifed years ago; AX for Retail is the codebase ancestor of D365 Commerce. Customers on legacy AX retail upgrade to D365 Commerce as the cloud successor |
| **e-Commerce Add-on** ($4,000/user/month listed) | Separate Commerce add-on for ecom management | The "$4,000/user/month" label on the pricing page is suspicious for a tenant-level add-on — verify at quote time whether this is per-user or a Microsoft pricing-template artifact for a flat tenant fee |

## VAR positioning

- **Unified-commerce wedge.** The product's strongest argument is **one ledger across POS + ecom + back-office** — order created in any channel posts to the same F&O GL. Retailers running separate ERP + e-commerce + POS systems with batch reconciliation spend a meaningful portion of finance ops on channel reconciliation; unified commerce eliminates that. Lead with this.
- **Always quoted with [[Dynamics 365 Finance]] + [[Dynamics 365 Supply Chain Management]].** Commerce on its own is rare — the typical retail F&O deal is Finance + SCM + Commerce, with attach math making the additional apps $30/u/mo each after the first.
- **e-Commerce Add-on pricing needs verification at quote time.** Per R1, the "$4,000/user/month" Microsoft pricing-page label on the e-Commerce Add-on is anomalous for an add-on that historically was a flat tenant fee. Always confirm with channel quoting tools before pricing a Commerce deal — getting the e-Commerce Add-on wrong is a deal-breaker order of magnitude.
- **Commerce Scale Unit is an infrastructure meter, not a per-user SKU.** Sized by concurrent-peak transactions; commonly under-quoted because partners think of it like CRM Online capacity. For retailers with seasonal peak (Black Friday, holiday) the right Scale Unit sizing matters — under-sized Scale Unit = checkout failures during peak. Verify with the retail-implementation partner.
- **Microsoft Cloud for Retail wrapper.** [[Microsoft Cloud for Retail]] bundles Commerce + Customer Insights for retail + adjacent retail-specific Microsoft tooling. Position as the "modern retail platform" for retailers RFP'ing against Salesforce / SAP / Oracle. The wrapper is mostly orchestration over D365 Commerce + Customer Insights — the value-add is industry-specific accelerators, not new core product.
- **Clienteling is a real wedge in luxury / specialty retail.** Save-the-sale workflows (associate sees the customer's history + recommendations + can ship-from-store / ship-from-DC) are increasingly required in tier-1 and tier-2 specialty retail. Commerce's clienteling is competitive; pitch hard against Salesforce Commerce Cloud + Tulip in this segment.
- **Competitive landscape:** Shopify Plus (mid-market), SAP Commerce Cloud, Salesforce Commerce Cloud, Oracle Retail, Aptos, Manhattan Active Omni (specialty), commercetools (headless). Commerce wins on **unified commerce** (POS + ecom + back-office) and Microsoft-shop integration. Loses on tier-1 retailer reference base + headless-only deployments + theme ecosystem maturity vs Shopify.

## Related
- [[Dynamics 365 Customer Insights]] — CDP + journey orchestration layered on Commerce transactional data
- [[Microsoft Cloud for Retail]] — industry-cloud wrapper that bundles Commerce with adjacent retail-specific capabilities

## External links
- [D365 Commerce pricing](https://www.microsoft.com/en-us/dynamics-365/products/commerce-pricing)
- [D365 Commerce docs](https://learn.microsoft.com/en-us/dynamics365/commerce/)
