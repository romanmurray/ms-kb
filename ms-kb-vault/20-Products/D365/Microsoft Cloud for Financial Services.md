---
type: product
suite: D365
category: industry
status: ga
aliases: [Microsoft Cloud for Financial Services, Microsoft for Financial Services, MCfFSI, MCfFS]
part-of: [Microsoft 365, Dynamics 365, Microsoft Azure]
pillars: [Dynamics-365, Azure]
deployment-model: [cloud]
related:
  - "[[Financial Services]]"
  - "[[Microsoft Purview]]"
  - "[[Microsoft Purview Communication Compliance]]"
  - "[[Microsoft Purview Insider Risk Management]]"
  - "[[Microsoft Sentinel]]"
  - "[[Microsoft Defender Suite]]"
  - "[[Premium Encryption with Customer Key]]"
  - "[[Dynamics 365 Customer Insights]]"
  - "[[Microsoft Fabric]]"
tags: [product, d365, industry, fsi]
url: https://learn.microsoft.com/en-us/industry/financial-services/
---

# Microsoft Cloud for Financial Services

> Industry layer for retail banks, capital-markets firms, and insurers — unified customer profile, financial-crime data model, regulator-grade compliance + surveillance tooling, and AI-led modernization of core systems. Microsoft rebranded the whole industry-cloud line in 2025 — current marketing is **"Microsoft for Financial Services"**; "Microsoft Cloud for Financial Services" persists as the legacy name.

## What it is
Financial-services-vertical wrapper around [[Dynamics 365]], [[Microsoft Power Platform]], [[Microsoft 365]], [[Microsoft Azure]], and the [[Microsoft Purview]] compliance stack. Released 2021 (banking-first, then expanded to insurance + capital markets). Rebranded 2025. Three sub-industries are first-class:

- **Banking** — retail + commercial customer onboarding, loan origination, fraud/AML
- **Insurance** — underwriting, claims, customer onboarding
- **Capital markets** — research/IB workflows, communications surveillance, market-abuse detection

For the **buyer-side** view (regulatory inventory — SEC 17a-4, FINRA, MiFID II, GLBA, DORA, Basel III; license mix; communications surveillance), see the companion industry note [[Financial Services]].

## Built on
- [[Dynamics 365]] — Customer Insights for FSI (unified customer profile), industry-specific Customer Service templates
- [[Microsoft Dataverse]] — financial-services data model: party / household / account / loan / claim / financial-crime case
- [[Microsoft Purview]] — Communication Compliance (FINRA / SEC / MiFID II supervision), eDiscovery Premium, Insider Risk Management
- [[Microsoft Azure]] — Azure AI Foundry, Azure AI Search, Azure OpenAI; Azure-side compliance (Premium Encryption with Customer Key, Customer Lockbox)
- [[Microsoft 365]] — Teams compliance recording (via certified partners), advanced eDiscovery, retention labels
- [[Microsoft Sentinel]] — SIEM with regulator-grade log retention
- [[Microsoft Defender Suite]] — XDR for the security side
- [[Microsoft Fabric]] — financial services data solutions for risk, fraud, customer 360 analytics

## Key components (Microsoft pillars)

| Pillar | What it covers | Anchor products |
|---|---|---|
| **Transform the financial services experience** | Customer-facing engagement, omnichannel, personalization | [[Dynamics 365 Customer Insights]] for FSI, [[Dynamics 365 Customer Service]], [[Dynamics 365 Sales]] |
| **Empower financial services employees** | Banker / advisor / claims-rep productivity, AI assistance | [[Microsoft 365 Copilot]], Azure AI Foundry, sub-industry-specific agent templates |
| **Manage risk and compliance** | Communications surveillance, financial-crime detection, regulator-grade retention | [[Microsoft Purview]] suite, [[Microsoft Sentinel]], [[Microsoft Defender Suite]] |
| **Modernize core systems** | Mainframe modernization, core-banking transformation, data-estate consolidation | [[Microsoft Azure]], [[Microsoft Fabric]], Azure OpenAI, partner ISV core-banking platforms |

Sub-industry tracks layered on top:
- **Banking** — onboarding, KYC, loan origination, fraud + AML
- **Insurance** — underwriting workbench, claims, customer onboarding
- **Capital markets** — research workspace, communications surveillance, market abuse

## Where it surfaces
- [[Dynamics 365 Customer Service]] workspace — case management, customer interaction history
- [[Dynamics 365 Customer Insights]] for FSI — unified customer + household profile
- [[Dynamics 365 Sales]] — banker / relationship-manager pipelines
- Microsoft Purview compliance portal — Communication Compliance review queue, eDiscovery, Insider Risk
- Microsoft Defender portal — Sentinel + XDR unified SecOps surface
- [[Microsoft Teams]] — front-office collaboration; compliance recording via certified partners
- [[Microsoft Fabric]] — financial-services data solutions workspace
- [[Power BI]] — risk + fraud + customer-360 dashboards

## Cost model
- **Microsoft Cloud for Financial Services wrapper itself does not have its own per-user license** in 2026 — Microsoft retired the standalone industry-cloud add-on SKU during the 2024-2025 industry-cloud restructuring. Components are now licensed individually
- **Compliance + security floor** — typically [[Microsoft 365 E5]] or [[Microsoft 365 E7]] for Purview Communication Compliance + eDiscovery Premium + Insider Risk Management + Defender Suite (verify current $ at quote time)
- **Microsoft Purview Suite** — when E3 + compliance (not full E5) is the preferred path
- **Microsoft Sentinel** — Azure-consumption-priced; commitment tiers for predictable spend
- **Premium Encryption with Customer Key** — Microsoft 365 add-on for BYOK / HYOK; verify current $ at quote time
- **D365 Customer Insights for FSI** — runs on the customer's Customer Insights tenant subscription
- **Microsoft Fabric** — runs on the customer's Fabric capacity
- **Teams compliance recording** — partner-licensed (Verint, NICE, Theta Lake, Mvision, Smarsh, Movius)

## Not the same as
| Product / surface | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Cloud for Financial Services** (this note) | Industry-cloud wrapper bundling D365 + Purview + Sentinel + Fabric for FSI | A native Microsoft core-banking system | Microsoft does NOT ship a core-banking platform; the cloud integrates with Temenos, Finastra, FIS, Fiserv, Mambu, Thought Machine partner cores |
| Salesforce Financial Services Cloud | Salesforce-native CRM-for-FSI | Microsoft Cloud for Financial Services | Direct competitive alternative; the strongest CRM-side competitor |
| Pega for Financial Services | Pega-native FSI workflow | Microsoft Cloud for Financial Services | Workflow + decisioning alternative; common in claims + onboarding |
| nCino / Q2 / Backbase / Temenos / Finastra / FIS / Fiserv / Mambu / Thought Machine | Core-banking + lending + digital-banking platforms | Microsoft Cloud for Financial Services | Partner cores Microsoft INTEGRATES with — not Microsoft products |
| Bloomberg Terminal / Refinitiv (LSEG Workspace) | Front-office market data + execution platforms | Microsoft Cloud for Financial Services | Capital-markets-side platforms; the cloud integrates with these for buy-side workflows |
| Smarsh / Theta Lake / NICE / Verint / Movius / Mvision | Communications-surveillance partner platforms | Microsoft Purview Communication Compliance | Partners that LAYER ON Purview Comm Compliance for asset classes Purview doesn't cover natively (voice recording across non-Teams channels) |
| FICO Falcon / SAS Anti-Money Laundering / NICE Actimize / Oracle Financial Services Crime / ComplyAdvantage | Fraud + AML platforms | Financial-crime data model in MCfFS | Pure-play financial-crime competitors |
| Industry view [[Financial Services]] | The buyer-side framing — regulatory, license mix, communications surveillance, persona | This product note | Product note describes the SKU; buyer/regulatory context belongs on the Industries-folder note |

## Talking points (VAR lens)
- **"Microsoft Cloud for Financial Services" → "Microsoft for Financial Services"** rebrand — most customers + procurement still use the legacy name; both resolve to the same offering
- **Standalone industry-cloud add-on SKU retired** — quote individual components (M365 E5/E7 + Purview Suite + Sentinel + Fabric + D365 Customer Insights for FSI), not a single line-item; this is the most common 2026 quoting mismatch
- **Microsoft does NOT ship a core-banking system** — the most common solution-architect misframing; expect partner-core conversations (Temenos / Finastra / FIS / Fiserv / Mambu / Thought Machine)
- **Communications surveillance is a Purview Communication Compliance pitch** — covers Teams meetings + chat + email + Viva Engage in one review queue; for non-Teams asset classes (voice recording across all carriers, mobile messaging, Bloomberg Terminal chat) layer Smarsh / Theta Lake / Movius
- **SEC 17a-4 broker-dealer records retention** — satisfied by Purview retention labels + preservation lock + WORM-storage attestation
- **MiFID II call recording** — Teams compliance recording via certified partners (Verint, NICE, Theta Lake)
- **DORA (EU, in-effect Jan 17 2025)** — digital operational resilience + third-party-ICT-risk; Microsoft published DORA resource pack and contractual addenda
- **EU Data Boundary** — delivery-complete for core M365 services; verify add-on residency claims (Copilot, Defender for AI, Sentinel data-lake) at quote time
- **Copilot data governance is a high-stakes FSI conversation** — sensitivity labels MUST be configured before Copilot rollout; FSI firms are high-risk for over-permissioned SharePoint surfacing privileged deal data
- **Customer Lockbox + Premium Encryption with Customer Key** — frequently contractual requirements in FSI deals; ship in M365 E5 + Customer Lockbox + Premium Encryption add-ons
- **Implementation is consulting-heavy** — 6-18 month rollouts; tier-1 GSI partners (Accenture / Deloitte / KPMG / EY / TCS / Infosys / Wipro) lead most FSI engagements
- **Competitive landscape (CRM)**: Salesforce Financial Services Cloud (the largest competitor) / Pega for Financial Services / Oracle CX FSI / SAP Insurance + Banking. **(Core banking partners — Microsoft INTEGRATES with)**: Temenos / Finastra / FIS / Fiserv / Mambu / Thought Machine / nCino / Q2 / Backbase. **(Surveillance + AML)**: Smarsh + Theta Lake + Movius (Microsoft partners) / FICO Falcon + NICE Actimize + SAS AML + Oracle FCC + ComplyAdvantage (competitors). Pitch on Microsoft-anchored accounts; uphill against Salesforce-FSC-anchored or Pega-anchored

## Related
- [[Financial Services]] — companion buyer-side industry view (regulatory, license mix, surveillance)
- [[Microsoft Purview]] — compliance + risk umbrella
- [[Microsoft Purview Communication Compliance]] — surveillance feature anchor
- [[Microsoft Purview Insider Risk Management]] — leaver / front-running detection
- [[Microsoft Sentinel]] — SIEM with regulator-grade retention
- [[Microsoft Defender Suite]] — XDR for the security side
- [[Premium Encryption with Customer Key]] — BYOK / HYOK for tenant encryption
- [[Dynamics 365 Customer Insights]] — Unified customer / household view
- [[Microsoft Fabric]] — FSI data solutions workspace

## External links
- [Microsoft for Financial Services (marketing)](https://www.microsoft.com/en-us/industry/financial-services)
- [Microsoft for Financial Services docs](https://learn.microsoft.com/en-us/industry/financial-services/)
- [Microsoft Compliance Manager assessments (financial services)](https://compliance.microsoft.com/compliancemanager)
