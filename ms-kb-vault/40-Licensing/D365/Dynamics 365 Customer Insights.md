---
type: license
suite: D365
sku-family: Customer Insights
aliases: [D365 CI, Dynamics 365 Customer Insights license, Dynamics 365 Marketing license]
includes-products:
  - "[[Dynamics 365 Customer Insights]]"
compatible-addons:
  - "[[Microsoft 365 Copilot]]"
  - "[[Microsoft Fabric]]"
tags: [license, d365, marketing, cdp]
url: https://www.microsoft.com/en-us/dynamics-365/products/customer-insights
---

# Dynamics 365 Customer Insights (licensing)

> Unified CDP + real-time marketing orchestration product (Data + Journeys consolidated as of the current pricing structure; Journeys was formerly Dynamics 365 Marketing, renamed 2023). Tenant-metered. Single base SKU bundles both Data (CDP) and Journeys (campaign orchestration) capabilities; an Attach SKU drops the price for customers with qualifying D365 apps.

**Tenant pricing (per tenant/month):**
- **Customer Insights:** $1,700 — bundled Data + Journeys; baseline includes **100K Unified People + 10K Interacted People + 4 environments**
- **Customer Insights Attach:** $1,000 — same capabilities at a reduced rate **for tenants with qualifying [[Dynamics 365 Sales]] / [[Dynamics 365 Customer Service]] / [[Dynamics 365 Commerce]] / [[Dynamics 365 Field Service]] / [[Dynamics 365 Finance and Operations|F&O]] subscriptions**

**Capacity packs** (per pack/month, additive to baseline):
- **Unified People** — Tier 1 (100K–500K) $2,000 / pack; Tier 2 (500K–2M) $1,500 / pack; Tier 3 (2M+) $1,000 / pack
- **Interacted People** — Tier 1 (10K–50K) $250 / pack; Tier 2 (50K–250K) $300 / pack; Tier 3 (250K+) $500 / pack

**Channels:** CSP/NCE, Web Direct (MCA-E), EA/EAS/SCE (USGCC tagged), EES (Student Offering — academic-priced). **Not in MPSA Availability** (Customer Insights is one of several D365 SKUs MPSA omits). **Not in OVOVS Availability**.
**Cross-agreement notes:**
- **Customer Insights is exempt from D365 server use rights** (per MCA Product Terms): the on-premises Server install rights granted to other D365 SKUs do not extend to Customer Insights — it's a cloud-only product.
- **Microsoft-provided data and insights** (per MCA): Customer Insights may include Microsoft-provided market segment / brand affinity data; Customer may use these for **internal business purposes only** — important compliance flag for marketing teams considering external resale of insights.
- **Promotional-communication compliance**: Microsoft bears no responsibility for Customer's compliance with applicable laws/regulations governing promotional-communication transmittal — TCPA, CAN-SPAM, GDPR marketing consent, CASL. Customer carries the full compliance burden.
- **Prices verified** against live D365 Customer Insights pricing page (April 2026). The prior note iteration described Data and Journeys as two separate $1,700 products with $1,000 cross-attach — **that structure has been consolidated**: there is now a single Customer Insights SKU at $1,700 (bundling both capabilities) plus a $1,000 Attach for D365-qualifying tenants. Capacity-pack pricing has also been restructured (tier-based per-pack rates).

## VAR positioning
- **Single buyer / two motions.** The product is unified, but the conversations split: Data motion (data engineering / analytics teams wanting unified profiles for downstream AI + segmentation) versus Journeys motion (marketing ops wanting email/SMS/push campaign orchestration). Scope the conversation by the lead use case; the customer is paying for both either way.
- **Journeys competes against Salesforce Marketing Cloud, Marketo, HubSpot Marketing Hub, Braze.** The Microsoft angle: native Dataverse integration with [[Dynamics 365 Sales]] / [[Dynamics 365 Customer Service]] / [[Dynamics 365 Commerce]] — customers on a D365 CRM stack avoid the integration tax that Salesforce or HubSpot would impose.
- **Data competes against Salesforce Data Cloud, Treasure Data, mParticle, Adobe Real-Time CDP.** The Microsoft angle: zero-copy Fabric OneLake integration, Copilot-ready profile schemas, and tight binding to Dataverse for operational use (Sales/Service agents see the unified profile inline).
- **Attach economics.** Customers already on a qualifying D365 app pay $1,000/tenant/month instead of $1,700 — a $700/month savings ($8,400/year) just for being in the D365 stack. Surface the attach math whenever a CRM customer is in scope.
- **Copilot in Customer Insights is bundled** — included at no additional SKU for customers with eligible [[Microsoft 365 Copilot]] subscriptions.

## Step-up paths
- **Standalone (no D365 CRM) → CRM-stack adoption** — once customers add [[Dynamics 365 Sales]] or [[Dynamics 365 Customer Service]], they qualify for the $1,000 Attach rate, materially reducing CI cost.
- **Capacity packs** — scale via tier-based packs as Unified People / Interacted People volumes grow. Watch utilization on renewal; Tier-1 packs are the most expensive per-unit rate, so growing customers should plan to consolidate up the tiers.

## Compatible add-ons
- 🎫 Capacity packs (additional profile / interacted-people volume)
- 🎫 [[Microsoft 365 Copilot]] — eligible M365 Copilot subscriptions unlock Copilot-in-Customer-Insights experiences at no additional CI cost
- 🎫 [[Microsoft Fabric]] — for zero-copy OneLake data ingestion into CI Data

## Includes (products)
- [[Dynamics 365 Customer Insights]] (covers both Data and Journeys)

## Includes (key features)
**Customer Insights — Data**
- Identity resolution across systems (CRM, ecom, service)
- Unified customer profiles
- AI segments + predictive churn / lifetime value models
- Fabric OneLake zero-copy ingestion
- Copilot in Customer Insights (Data)

**Customer Insights — Journeys**
- Real-time journey orchestration (trigger-based flows)
- Email, SMS, push, in-app channels
- Segment-driven campaigns
- Event management
- Copilot in Customer Insights (Journeys)

## Best for
- **Industries:** B2C retail, financial services, hospitality, telecom (Journeys); any industry with multi-system customer data (Data)
- **Typical buyers:** CMO / marketing ops (Journeys); CDO / data platform team (Data)

## External links
- [D365 Customer Insights pricing](https://www.microsoft.com/en-us/dynamics-365/products/customer-insights-pricing)
- [D365 Customer Insights docs](https://learn.microsoft.com/en-us/dynamics365/customer-insights/)
