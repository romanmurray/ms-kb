---
type: product
suite: D365
category: industry
status: ga
aliases: [Microsoft Cloud for Retail, Microsoft for Retail, MCfR]
part-of: [Microsoft 365, Dynamics 365, Microsoft Azure]
pillars: [Dynamics-365, Azure]
deployment-model: [cloud]
related:
  - "[[Retail]]"
  - "[[Dynamics 365 Commerce]]"
  - "[[Dynamics 365 Supply Chain Management]]"
  - "[[Dynamics 365 Customer Insights]]"
  - "[[Dynamics 365 Customer Service]]"
  - "[[Dynamics 365 Contact Center]]"
  - "[[Microsoft Fabric]]"
  - "[[Microsoft Teams]]"
tags: [product, d365, industry, retail]
url: https://learn.microsoft.com/en-us/industry/retail/
---

# Microsoft Cloud for Retail

> Industry layer for retailers — unified shopper view across digital + physical, merchandising operations, supply-chain visibility, and frontline workforce tooling. Microsoft rebranded the whole industry-cloud line in 2025 — current marketing is **"Microsoft for Retail"**; "Microsoft Cloud for Retail" persists as the legacy name.

## What it is
Retail-vertical wrapper around [[Dynamics 365]] (Commerce + SCM + Customer Service + Customer Insights + Contact Center), [[Microsoft Power Platform]], [[Microsoft 365]], [[Microsoft Azure]] (AI Foundry + OpenAI + Databricks + Cosmos DB), and [[Microsoft Fabric]]. Released early 2022; rebranded 2025. Like Manufacturing, the cloud's value is heavily **partner-driven** — Microsoft co-sells with Blue Yonder (planning + WMS), o9 (IBP + merchandising), Adobe (CDP + journey + commerce), Sitecore (headless commerce), and SAS (planning).

For the **buyer-side** view (license mix, omnichannel concerns, frontline-worker patterns), see the companion industry note [[Retail]].

## Built on
- [[Dynamics 365 Commerce]] — POS + e-commerce + clienteling unified-commerce platform
- [[Dynamics 365 Supply Chain Management]] — inventory, MRP, store replenishment
- [[Dynamics 365 Customer Insights]] — unified shopper profile + journey orchestration (Data + Journeys sides)
- [[Dynamics 365 Customer Service]] + [[Dynamics 365 Contact Center]] — customer care omnichannel
- [[Microsoft Azure]] — Azure AI Foundry, Azure OpenAI, Azure Databricks, Cosmos DB, AKS, SQL Database
- [[Microsoft Fabric]] — retail data solutions (sales + inventory + customer-360 lakehouse)
- [[Microsoft Power Platform]] — Power Apps store-associate apps, Power Automate flows, [[Copilot Studio]] retail agents
- [[Microsoft 365]] — Microsoft 365 for Frontline Workers stack (F1 + F3) for store associates
- [[Microsoft Teams]] — store-team communications, Teams walkie-talkie
- [[Microsoft 365 Copilot]] — buyer / planner / merchandiser workflows

## Key components (Microsoft pillars)

| Pillar | What it covers | Anchor products |
|---|---|---|
| **Transform the shopper experience** | Personalization, journey orchestration, loyalty, RCS / SMS / email engagement | [[Dynamics 365 Customer Insights]] (Data + Journeys), [[Dynamics 365 Commerce]] storefront + clienteling |
| **Optimize merchandising operations** | Assortment planning, pricing, promotion, in-season optimization | [[Microsoft Fabric]] retail data solutions, partner: o9, Blue Yonder, SAS, Adobe Real-Time CDP |
| **Drive supply chain agility** | Inventory, replenishment, demand sensing, omnichannel order fulfillment | [[Dynamics 365 Supply Chain Management]], [[Dynamics 365 Commerce]] (HQ + replenishment), partner: Blue Yonder, o9 |
| **Empower the new retail workforce** | Store associates, clienteling, shift management, store-team comms | [[Dynamics 365 Commerce]] Store Commerce app, [[Microsoft Teams]] frontline, F1/F3, [[Microsoft Intune]] shared-device |

## Where it surfaces
- [[Dynamics 365 Commerce]] — Modern POS / Cloud POS / Store Commerce app / Hardware Station / e-Commerce storefront / Call center / HQ
- [[Dynamics 365 Customer Insights]] — Data (CDP) + Journeys (campaign authoring) surfaces
- [[Dynamics 365 Customer Service]] / [[Dynamics 365 Contact Center]] workspaces — care + omnichannel
- [[Microsoft Fabric]] — retail data solutions workspace
- [[Microsoft Teams]] frontline app — store-associate checklists, walkie-talkie, shift handover
- [[Power BI]] — sales + inventory + clienteling dashboards
- Partner-app surfaces: Blue Yonder workbenches, o9 planning, Adobe Experience Cloud, Sitecore OrderCloud — alongside or integrated with the Microsoft stack

## Cost model
- **Microsoft Cloud for Retail wrapper itself does not have its own per-user license** in 2026 — Microsoft retired the standalone industry-cloud add-on SKU during the 2024-2025 industry-cloud restructuring. Components are now licensed individually
- **D365 Commerce** — per-user subscription with universal $20/u/mo D365 attach for additional users; **e-Commerce Add-on** has a separately quoted price flagged as a pricing-page anomaly (verify at quote time per the existing R1 flag in [[Dynamics 365 Commerce]])
- **D365 Customer Insights** — bundled $1,700/tenant/month (Data + Journeys) + capacity packs by Unified People tier; $1,000/tenant/month Attach for tenants with qualifying D365 SKU
- **Azure-side consumption** — Databricks + OpenAI + Cosmos DB + AKS + Fabric capacity all priced separately
- **Microsoft 365 F1 / F3** for store associates — F1 no-mailbox at lower per-user, F3 with mailbox; quoting depends on whether associates need an email identity
- **Commerce Scale Unit infrastructure meter** — separately metered for high-traffic scenarios (Black Friday sizing matters)
- **Partner platforms (Blue Yonder / o9 / Adobe / Sitecore / SAS)** — separately licensed; not part of Microsoft pricing

## Not the same as
| Product / surface | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Cloud for Retail** (this note) | Industry-cloud wrapper bundling D365 + Fabric + Azure + partner ecosystem | A native end-to-end retail platform | Microsoft + partners; partner platforms (Blue Yonder, o9, Adobe) are co-sold not bundled |
| [[Dynamics 365 Commerce]] | Unified-commerce platform: POS + e-commerce + clienteling | Microsoft Cloud for Retail | Commerce is the centerpiece D365 SKU; the cloud is the broader portfolio |
| Shopify Plus / Salesforce Commerce Cloud (Demandware) / SAP Commerce Cloud (Hybris) / Adobe Commerce (Magento) / commercetools / BigCommerce | E-commerce + headless commerce platforms | D365 Commerce | Direct competitive alternatives on the e-commerce side |
| Oracle Retail (Xstore + RMS + RPAS) / Manhattan Active Retail / Aptos / NCR Voyix / Toshiba Global Commerce | Pure-play retail platforms | D365 Commerce | Direct competitive alternatives, especially on the POS + merchandising side |
| Blue Yonder (formerly JDA) / o9 / Manhattan Active Supply Chain / Kinaxis / SAS Intelligent Planning Cloud | Supply chain + planning partners | [[Dynamics 365 Supply Chain Management]] | Microsoft co-sells with Blue Yonder + o9; Manhattan + Kinaxis + SAS are competitors |
| Adobe Real-Time CDP + Journey Optimizer / Salesforce Marketing Cloud + Data Cloud | CDP + journey orchestration | [[Dynamics 365 Customer Insights]] | Adobe is co-sold (Microsoft + Adobe partnership); Salesforce is competitive |
| Sitecore OrderCloud | Headless commerce partner | [[Dynamics 365 Commerce]] | Co-sold partner for headless-commerce architectures |
| Industry view [[Retail]] | The buyer-side framing — license mix, omnichannel, frontline patterns | This product note | Product note describes the SKU; buyer/regulatory context belongs on the Industries-folder note |

## Talking points (VAR lens)
- **"Microsoft Cloud for Retail" → "Microsoft for Retail"** rebrand — most customers + procurement still use the legacy name; both resolve to the same offering
- **Standalone industry-cloud add-on SKU retired** — quote individual components (D365 Commerce + SCM + Customer Insights + Customer Service + Contact Center + Fabric + F1/F3 frontline + Azure consumption), not a single line-item
- **Adobe partnership is a real wedge** — Microsoft and Adobe are co-sold for Adobe Real-Time CDP + Journey Optimizer + Commerce; the partnership disambiguates from Salesforce-anchored competitive deals
- **Blue Yonder + o9 partnerships** — Microsoft co-sells planning + WMS through Blue Yonder + o9; relevant for retailers running modern unified-commerce + supply chain
- **RCS messaging integrations** — Customer Insights Journeys ships RCS as a channel (via Azure Communication Services); pair with SMS/email/push for the omnichannel personalization pitch
- **Frontline-worker license discipline** — F1 (no mailbox) vs F3 (with mailbox) for store associates; plan UPN strategy (generic shift accounts vs named users); shared-device mode requires [[Microsoft Intune]] + Android Enterprise / iOS Supervised
- **Commerce Scale Unit Black-Friday sizing** — surface in every quote; the consumption meter spikes during peak-trading windows
- **Customer Insights for retail-specific personalization** — bundled $1,700 + Attach $1,000 model; pitches well into omnichannel personalization conversations
- **Power Platform connectors for POS / loyalty / inventory** — common integration pattern with non-Microsoft POS (NCR Voyix, Toshiba), loyalty (Capillary, Eagle Eye), inventory (Manhattan Active WMS); pair with Copilot Studio agents for store-associate workflows
- **Microsoft Fabric retail data solutions** — strategic upsell; unifies sales + inventory + customer-360 across legacy data warehouses
- **Implementation is partner-led GSI territory** — typical 6-18 month engagements with Avanade / Accenture / Deloitte / Hitachi / HSO / Capgemini
- **Competitive landscape (commerce)**: Shopify Plus (the SMB-mid challenger) / Salesforce Commerce Cloud (Demandware) / SAP Commerce Cloud (Hybris) / Adobe Commerce (Magento) / commercetools (headless category leader) / BigCommerce / Oracle Retail / Manhattan Active Retail / Aptos / NCR Voyix / Toshiba Global Commerce. **(Supply chain + planning)**: Blue Yonder (Microsoft partner) / o9 (Microsoft partner) / Manhattan / Kinaxis / SAS (competitive). **(Personalization + CDP)**: Adobe Experience Cloud (Microsoft co-sell partner) / Salesforce Marketing Cloud + Data Cloud (competitor). Pitch on Microsoft-anchored accounts; uphill against Shopify-Plus-anchored or Salesforce-Commerce-anchored

## Related
- [[Retail]] — companion buyer-side industry view (license mix, omnichannel, frontline patterns)
- [[Dynamics 365 Commerce]] — unified-commerce platform (POS + e-commerce + clienteling)
- [[Dynamics 365 Supply Chain Management]] — inventory + replenishment
- [[Dynamics 365 Customer Insights]] — unified shopper profile + journey orchestration
- [[Dynamics 365 Customer Service]] — care omnichannel
- [[Dynamics 365 Contact Center]] — voice + digital channels
- [[Microsoft Fabric]] — retail data solutions
- [[Microsoft Teams]] — store-team comms

## External links
- [Microsoft for Retail (marketing)](https://www.microsoft.com/en-us/industry/retail)
- [Microsoft for Retail docs](https://learn.microsoft.com/en-us/industry/retail/)
