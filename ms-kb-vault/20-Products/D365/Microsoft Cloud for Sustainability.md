---
type: product
suite: D365
category: industry
status: ga
aliases: [Microsoft Cloud for Sustainability, Microsoft for Sustainability, MCfS]
part-of: [Microsoft 365, Dynamics 365, Microsoft Azure]
pillars: [Dynamics-365, Azure]
deployment-model: [cloud]
related:
  - "[[Microsoft Cloud for Manufacturing]]"
  - "[[Microsoft Fabric]]"
  - "[[Copilot Studio]]"
  - "[[Power BI]]"
tags: [product, d365, industry, esg]
url: https://learn.microsoft.com/en-us/industry/sustainability/
---

# Microsoft Cloud for Sustainability

> Industry layer for environmental, social, and governance (ESG) reporting + emissions reduction. Centered on **Microsoft Sustainability Manager** with a set of dashboards, Copilot Studio agent templates, and Azure-side carbon-optimization tooling. Microsoft rebranded the whole industry-cloud line in 2025 — current marketing is **"Microsoft for Sustainability"**; "Microsoft Cloud for Sustainability" persists as the legacy name and remains a valid alias in customer conversations.

## What it is
The ESG-and-emissions layer of Microsoft's industry-cloud portfolio. Released April 2022; rebranded to "Microsoft for Sustainability" alongside the broader industry-cloud rename. The framing Microsoft markets is **"Record, report, and reduce"** — record sustainability data (especially emissions across Scope 1, 2, and 3), report against ESG frameworks (CSRD, GRI, SASB, TCFD), and reduce environmental impact through optimization recommendations.

It is *not* a single SKU — it's a constellation of components that ride on top of [[Dynamics 365]], [[Microsoft Power Platform]], [[Microsoft Fabric]], and [[Microsoft Azure]]. Microsoft Sustainability Manager is the centerpiece and has its own license.

## Built on
- [[Dynamics 365]] — Microsoft Sustainability Manager runs as a Dataverse-backed Dynamics 365 app
- [[Microsoft Dataverse]] — sustainability data model: facilities, emission sources, activity data, calculation methods, emission factors
- [[Microsoft Azure]] — Emissions Impact Dashboard for Azure; Azure Carbon Optimization for cloud-resource recommendations
- [[Microsoft 365]] — Emissions Impact Dashboard for Microsoft 365 (per-tenant Microsoft-services emissions estimate)
- [[Microsoft Power Platform]] — [[Power BI]] dashboards, Power Apps custom data-collection forms
- [[Copilot Studio]] — EU CBAM Estimator Agent template (preview); Sustainability Insights Agent template
- [[Microsoft Fabric]] — sustainability data lakehouse for analytics and ML on activity data

## Key components

| Component | What it does | Status |
|---|---|---|
| Microsoft Sustainability Manager | Dataverse-backed app for emissions accounting + ESG reporting; the centerpiece of the offering | GA — multiple editions (Essentials / Standard / Premium) |
| Emissions Impact Dashboard for Azure | Free Power BI app showing the carbon footprint of Azure resource consumption | GA |
| Emissions Impact Dashboard for Microsoft 365 | Free Power BI app showing the carbon footprint of M365 services for the tenant | GA |
| Azure Carbon Optimization | Built into Azure portal — recommendations to reduce cloud-resource carbon emissions | GA |
| EU CBAM Estimator Agent | Copilot Studio agent template estimating EU Carbon Border Adjustment Mechanism liability | Preview (April 2026) |
| Sustainability Insights Agent | Copilot Studio agent template surfacing sustainability metrics in natural language | GA |
| Nonprofit data solutions in Microsoft Fabric (sustainability slice) | Cross-industry analytics workspace for sustainability data | GA |

## Where it surfaces
- Microsoft Sustainability Manager web app (Dataverse-backed Dynamics 365 surface)
- [[Power BI]] — Emissions Impact Dashboards (Azure + M365)
- Azure portal — Azure Carbon Optimization recommendations on subscriptions / resource groups
- M365 admin center — environmental footprint reports
- [[Copilot Studio]] — agent templates surface inside customer-built Copilot agents
- [[Microsoft Fabric]] — sustainability data workspace for analytics

## Cost model
- **Microsoft Sustainability Manager** has its own per-tenant subscription pricing (Essentials / Standard / Premium tiers); verify current $ figures against the live MS pricing page at quote time per the pricing-drift pattern that bit Business Central + Contact Center
- **Emissions Impact Dashboard for Azure** + **Emissions Impact Dashboard for Microsoft 365** — free Power BI apps; tenant just needs Power BI Pro or PPU to consume
- **Azure Carbon Optimization** — included in Azure subscription, no additional cost
- **Copilot Studio agent templates** — consume Copilot Credits when deployed as agents; templates themselves are free
- **Microsoft Fabric** — separately licensed as part of the customer's Fabric capacity

## Not the same as
| Product / surface | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Cloud for Sustainability** (this note) | Industry-cloud wrapper bundling sustainability components | Microsoft Sustainability Manager | MSM is the centerpiece app; the cloud wrapper is the broader portfolio |
| Microsoft Sustainability Manager (MSM) | Dataverse-backed emissions-accounting app | Generic ESG-reporting platforms | First-party Microsoft offering; integrates natively with Azure + M365 carbon footprint data |
| Emissions Impact Dashboard for Azure | Free Power BI app for Azure emissions | Microsoft Sustainability Manager | Read-only dashboard, not a record-keeping system; consumed inside Power BI |
| Sphera / Watershed / Persefoni / Greenly / Plan A / IBM Envizi | Third-party ESG-and-carbon-accounting platforms | MSM | Direct competitive alternatives; many customers run dual-stack during MSM rollout |
| ServiceNow ESG Management | ServiceNow-native sustainability module | MSM | ServiceNow-anchored alternative; pitch MSM where the customer is Dataverse-anchored |
| Salesforce Net Zero Cloud (formerly Sustainability Cloud) | Salesforce-native sustainability module | MSM | Salesforce-anchored alternative; lost momentum since 2024 product-line consolidation |
| SAP Sustainability Footprint Management / Green Ledger | SAP-native sustainability tooling | MSM | SAP-anchored alternative; relevant for S/4HANA customers |
| Industry-view note for Sustainability (no `60-Industries/Sustainability.md` exists yet) | The buyer-side framing — regulations, customer concerns | This product note | Product note describes the SKU; buyer/regulatory context belongs on the Industries-folder note |

## Talking points (VAR lens)
- **"Microsoft Cloud for Sustainability" → "Microsoft for Sustainability"** rebrand — most customers + procurement still use the legacy name; both resolve to the same offering
- **Microsoft Sustainability Manager pricing tiers (Essentials / Standard / Premium)** — quote against current MS pricing page; tier picks split on Scope 3 supply-chain depth + advanced calculation methods + ML-driven insights
- **Free emissions dashboards are the foot-in-the-door** — Emissions Impact Dashboard for Azure + M365 are zero-cost wedge that surfaces the carbon question; pair with MSM proposal for record-keeping uplift
- **EU CBAM Estimator Agent (preview)** — relevant for any EU importer of carbon-intensive goods (steel, cement, fertilizer, aluminum, hydrogen, electricity); preview status means verify capability scope at quote time
- **CSRD compliance is the European driver** — Corporate Sustainability Reporting Directive in-effect from FY2024 reporting; Microsoft maps MSM data model to CSRD disclosure requirements
- **SEC climate disclosure rule (US) — finalized March 2024 then stayed by court order** — verify current US-disclosure regulatory state at quote time before pitching as a US-driven motion
- Microsoft's own carbon-negative-by-2030 + water-positive + zero-waste commitments — useful trust signal in customer pitches; Microsoft is its own customer for MSM
- **Don't pitch as a complete ESG platform** — MSM is strong on environmental/emissions data; the social and governance pillars are lighter and customers often run a separate workflow (Workday for human capital metrics, GRC tooling for governance)
- Implementation services typically required — emissions-data ingestion + calculation-method authoring + report-template configuration is consulting-heavy; bundle 4-12 weeks of services
- **Competitive landscape**: Sphera (the largest pure-play) / Watershed (high-growth Series-D) / Persefoni / Greenly / Plan A / IBM Envizi (acquired 2022) / ServiceNow ESG Management / Salesforce Net Zero Cloud / SAP Sustainability Footprint Management + Green Ledger / Microsoft Sustainability Manager. Pitch into Microsoft-anchored accounts; uphill against Sphera or Watershed-anchored ESG programs

## Related
- Microsoft Sustainability Manager — the centerpiece app (no dedicated vault note yet; see R2 Flag line 125)
- [[Microsoft Cloud for Manufacturing]] — adjacent industry cloud; manufacturing customers are heavy MSM users
- [[Microsoft Fabric]] — sustainability data analytics workspace
- [[Copilot Studio]] — agent template runtime
- [[Power BI]] — dashboard consumption surface

## External links
- [Microsoft for Sustainability docs](https://learn.microsoft.com/en-us/industry/sustainability/)
- [Microsoft Sustainability Manager](https://learn.microsoft.com/en-us/industry/sustainability/microsoft-sustainability-manager/)
- [Emissions Impact Dashboard for Azure](https://learn.microsoft.com/en-us/power-bi/connect-data/service-connect-to-emissions-impact-dashboard)
- [Emissions Impact Dashboard for Microsoft 365](https://learn.microsoft.com/en-us/power-bi/connect-data/service-connect-emissions-impact-dashboard-microsoft-365)
- [Azure Carbon Optimization](https://learn.microsoft.com/en-us/azure/carbon-optimization/)
