---
type: product
suite: D365
category: crm
pillars: [Dynamics-365]
deployment-model: [cloud]
in-skus: [D365-Customer-Insights]
aliases: [Customer Insights, D365 Customer Insights, Dynamics 365 Marketing, Customer Insights B2C, Customer Insights B2B]
related:
  - "[[Dynamics 365 Sales]]"
  - "[[Dynamics 365 Customer Service]]"
  - "[[Dynamics 365 Commerce]]"
  - "[[Microsoft 365 Copilot]]"
tags: [product, d365, cdp, marketing]
url: https://learn.microsoft.com/en-us/dynamics365/customer-insights/
---

# Dynamics 365 Customer Insights

> Two products under one brand — **Data** (CDP, unified customer profiles) and **Journeys** (real-time marketing orchestration). Sold separately or together. Both sides have been renamed more than once: the Data side was formerly "Customer Insights B2C" and "Customer Insights B2B" (consolidated into a single "Customer Insights — Data" SKU); the Journeys side was formerly "Dynamics 365 Marketing" (renamed 2023). Aliases retained for back-compat on all legacy forms.

## Tiers
> **Pricing structure consolidated.** As of April 2026, Data and Journeys are no longer sold as separate $1,700 tenant SKUs with cross-attach pricing — Microsoft now sells a single bundled Customer Insights SKU that includes both capabilities, plus a single Attach SKU for tenants on qualifying D365 apps.

- 🎫 **Customer Insights** — $1,700/tenant/month (paid yearly) — bundled Data + Journeys. Baseline includes **100K Unified People + 10K Interacted People + 4 environments**.
- 🎫 **Customer Insights Attach** — $1,000/tenant/month (paid yearly) — same capabilities at a reduced rate for tenants with qualifying [[Dynamics 365 Sales]] / [[Dynamics 365 Customer Service]] / [[Dynamics 365 Commerce]] / [[Dynamics 365 Field Service]] / [[Dynamics 365 Finance and Operations|F&O]] subscriptions.
- 🎫 **Capacity packs** (additive to baseline, per pack/month):
  - Unified People — Tier 1 (100K–500K) $2,000 / Tier 2 (500K–2M) $1,500 / Tier 3 (2M+) $1,000
  - Interacted People — Tier 1 (10K–50K) $250 / Tier 2 (50K–250K) $300 / Tier 3 (250K+) $500

> Prices verified against [Customer Insights pricing page](https://www.microsoft.com/en-us/dynamics-365/products/customer-insights), April 2026. Licensing details (channels — not in MPSA, MCA carve-outs, compliance flags for promotional communication) on [[40-Licensing/D365/Dynamics 365 Customer Insights|the Customer Insights license note]].

## Built on
- [[Microsoft Dataverse]]
- Data ingestion from [[Microsoft Fabric]] OneLake (shortcut-based zero-copy, announced 2024)

## Where it surfaces
- Customer Insights — Data web app — CDP profile authoring, ingestion config, segment building (the data-side workspace)
- Customer Insights — Journeys web app — real-time journey orchestration (was marketing.dynamics.com / Dynamics 365 Marketing pre-2023)
- [[Microsoft 365 Copilot]] — Copilot-grounded customer profile lookup; segment authoring via Copilot prompts; Researcher with CI grounding
- [[Microsoft Fabric]] OneLake — bidirectional zero-copy shortcuts; CI profiles surface as Fabric tables, Fabric data ingestible into CI without ETL
- Power BI — CI workspace + segments as Power BI dimensions; segment-overlap analysis
- [[Microsoft Dataverse]] — profiles + segments surface as Dataverse tables for the rest of the D365 app family
- Customer journey emails — rendered + tracked via the Journeys engine
- SMS / push — Azure Communication Services for SMS, APNs/FCM for push notifications
- Power Automate — segment-trigger flows (e.g. cart-abandon → send email + create CRM lead)

## Not the same as
| Product | What it is | Relationship |
|---|---|---|
| **Customer Insights — Data** (CDP side of this product) | Customer Data Platform — ingests from CRM/ecom/support, resolves identities, produces unified profiles | Sold as part of the bundled $1,700 SKU; not separately purchasable as of 2024 consolidation. Aliases "Customer Insights B2C" and "Customer Insights B2B" reflect the pre-consolidation split. |
| **Customer Insights — Journeys** (marketing side of this product) | Real-time journey orchestration — email, SMS, push, segment-triggered flows | Same SKU as Data side post-consolidation. Formerly "Dynamics 365 Marketing" (renamed 2023; alias retained). |
| Salesforce Marketing Cloud (Account Engagement / Pardot for B2B; Marketing Cloud Engagement for B2C) | Direct competitor on the Journeys side | Salesforce dominates head-to-head. CI Journeys wedge is Microsoft-shop preference + Fabric integration + Copilot grounding + materially lower tenant-level pricing vs Salesforce per-record models. |
| Salesforce Data Cloud | Direct competitor on the Data side | Salesforce CDP for unified profiles + activation. CI Data wedge is Fabric zero-copy + Microsoft-shop attach + lower tenant pricing. |
| Adobe Real-Time CDP (formerly AEP) | Premium Data-side competitor | Adobe-shop wedge; deepest in martech-heavy enterprises. CI wedge is Microsoft-shop preference + Copilot grounding. |
| HubSpot Marketing Hub | SMB / lower-mid-market Journeys competitor | HubSpot wins under ~50K contacts on ergonomics + freemium. CI Journeys targets mid-market+ where Fabric attach matters. |
| Adobe Marketo Engage | B2B marketing automation; Journeys-adjacent | Established B2B vendor. CI Journeys parity on B2B segmentation; Marketo wedge is martech-tooling-ecosystem maturity. |
| Oracle Eloqua / Salesforce Pardot legacy | B2B marketing automation legacy | Existing customers re-evaluate at renewal; CI Journeys + LinkedIn integration is a real wedge for Microsoft-shop B2B. |
| Treasure Data / Tealium AudienceStream / Segment (Twilio) / mParticle | Pure-play CDPs (Data-side competitors) | Strong in martech-stack-flexibility scenarios. CI Data wedge is Fabric integration + Microsoft-shop attach. |
| [[Microsoft Fabric]] | Data lakehouse / unified analytics platform | Different product. CI **consumes from** Fabric (zero-copy shortcuts). Fabric is not a CDP; CI is not a lakehouse. |
| Dynamics 365 Marketing (legacy 2018-2023) | Predecessor brand for the Journeys side | Retired and renamed to CI Journeys in 2023; alias retained for back-compat on inherited renewals. |
| Pre-consolidation $1,700 Data + $1,700 Journeys SKUs (2024 and earlier) | Separately-licensed Data and Journeys SKUs with cross-attach pricing | **Consolidated.** Single bundled $1,700/tenant + $1,000 attach now (verified April 2026). Customers expecting the old split-SKU pricing model need re-framing. |

## Talking points (VAR lens)
- **Pricing-structure consolidation 2024-2025.** Single bundled $1,700/tenant + $1,000/tenant Attach SKU now; the legacy "Data and Journeys are separate $1,700 SKUs" framing is still in customer mental models (and stale internal comparison sheets). Re-frame at every quote.
- **Tenant-level, not per-user.** Material implication: $1,700 covers all internal users of CI Data + Journeys for the tenant. Baseline is **100K Unified People + 10K Interacted People + 4 environments**. There is no per-seat list.
- **Capacity-pack tier math.** Unified People (CDP profile count): 100K-500K $2,000/pack, 500K-2M $1,500/pack, 2M+ $1,000/pack — most expensive at the smallest tier, scaled discount. Interacted People (Journeys recipient count): tiered separately. Sizing the right capacity packs at signup is a real services-attach line.
- **$1,000 Attach SKU requires a qualifying D365 license on the tenant.** [[Dynamics 365 Sales]] / [[Dynamics 365 Customer Service]] / [[Dynamics 365 Commerce]] / [[Dynamics 365 Field Service]] / [[Dynamics 365 Finance and Operations|F&O]] qualifies — verify the qualifying license at quote time on the [[40-Licensing/D365/Dynamics 365 Customer Insights|Customer Insights license note]].
- **Not in MPSA.** Channel restriction per the license note; MCA / EA / EAEASSCE only. Customers on MPSA-only channels need an alternate channel for CI.
- **Promotional-communication compliance is the customer's responsibility.** CI Journeys triggers actual marketing emails / SMS — CAN-SPAM / CASL / GDPR / EU ePrivacy / CCPA compliance is on the customer (Microsoft provides the platform, not the legal cover). Flag at deployment.
- **[[Microsoft Fabric]] integration is a strategic upsell.** Existing Fabric customers get zero-copy shortcuts that materially reduce ETL spend — the Fabric+CI conversation is a natural attach for Fabric-anchored data teams.
- **Copilot in Customer Insights.** Included at no additional cost with eligible [[Microsoft 365 Copilot]] subscriptions — both Data and Journeys surfaces have Copilot grounding for marketers.
- **Legacy [[Dynamics 365 Marketing]] customers.** Renamed to CI Journeys 2023; renewal motion involves SKU swap + feature-mapping conversation. Aliases retained on this note for back-compat on inherited references.
- **"Customer Insights B2C / B2B" legacy SKU references.** May appear on inherited renewals; aliases retained; redirect to the consolidated bundled SKU.
- **Competitive landscape (Data side).** Salesforce Data Cloud, Adobe Real-Time CDP, Treasure Data, Segment (Twilio), mParticle, Tealium AudienceStream, ActionIQ, Bloomreach Engagement. CI Data wins on Fabric integration + Microsoft-shop attach; loses on martech-stack-flexibility to pure-play CDPs.
- **Competitive landscape (Journeys side).** Salesforce Marketing Cloud, Adobe Marketo Engage, HubSpot Marketing Hub, Oracle Eloqua, Braze (mobile-first), Iterable, Klaviyo (e-com SMB sweet spot), MoEngage. CI Journeys wins on Microsoft-shop preference + tenant pricing + Copilot grounding; loses on out-of-the-box ergonomics + martech-vendor-ecosystem maturity to Salesforce/Adobe.

## Related
- [[Dynamics 365 Sales]], [[Dynamics 365 Customer Service]], [[Dynamics 365 Commerce]] — primary data sources for unified profiles
- [[Microsoft 365 Copilot]] — Copilot in Customer Insights (Data + Journeys) is included at no additional cost with eligible M365 Copilot subscriptions

## External links
- [Customer Insights pricing](https://www.microsoft.com/en-us/dynamics-365/products/customer-insights-pricing)
- [Customer Insights docs](https://learn.microsoft.com/en-us/dynamics365/customer-insights/)
