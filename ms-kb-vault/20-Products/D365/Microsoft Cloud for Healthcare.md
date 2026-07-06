---
type: product
suite: D365
category: industry
status: ga
aliases: [Microsoft Cloud for Healthcare, Microsoft for Healthcare, MCfH]
part-of: [Microsoft 365, Dynamics 365, Microsoft Azure]
pillars: [Dynamics-365, Azure]
deployment-model: [cloud]
related:
  - "[[Healthcare]]"
  - "[[DAX Copilot]]"
  - "[[Dynamics 365 Customer Insights]]"
  - "[[Dynamics 365 Customer Service]]"
  - "[[Microsoft Teams]]"
  - "[[Microsoft Fabric]]"
tags: [product, d365, industry, healthcare]
url: https://learn.microsoft.com/en-us/industry/healthcare/
---

# Microsoft Cloud for Healthcare

> Industry layer for healthcare providers, payers, and life sciences — patient engagement, clinical workflow, health-data interoperability (FHIR + DICOM), and ambient clinical documentation. Microsoft rebranded the whole industry-cloud line in 2025 — current marketing is **"Microsoft for Healthcare"**; "Microsoft Cloud for Healthcare" persists as the legacy name.

## What it is
Healthcare-vertical wrapper around [[Dynamics 365]], [[Microsoft Power Platform]], [[Microsoft 365]], and [[Microsoft Azure]] — adds healthcare-specific data models (FHIR, DICOM), pre-built apps (Patient outreach, Care management, Unified patient view), and the ambient-clinical-documentation product family (DAX Copilot, now marketed as Dragon Copilot). Released April 2021; rebranded April 2025 alongside the broader industry-cloud line.

The product isn't a single SKU. It's a constellation of components — Azure Health Data Services + Power-Platform-based provider apps + Dynamics 365 industry templates + the Nuance-descended Dragon Copilot ambient-clinical surface — that ride on top of base D365 / M365 / Azure subscriptions.

For the **buyer-side** view (regulatory, license-mix, persona — HIPAA, ONC, GxP), see the companion industry note [[Healthcare]].

## Built on
- [[Microsoft Azure]] — Azure Health Data Services umbrella (FHIR + DICOM + MedTech services); Azure AI Health Insights for medical text mining
- [[Dynamics 365]] — industry templates layered on D365 Customer Service / D365 Customer Insights for patient outreach + care management
- [[Microsoft Dataverse]] — healthcare data model: patient, encounter, observation, care plan, care team
- [[Microsoft 365]] — [[Microsoft Teams]] EHR integration (Epic, Cerner, MEDITECH); Microsoft 365 for Frontline Workers for clinicians
- [[Microsoft Power Platform]] — Power Apps for custom care-team apps; [[Power BI]] for clinical dashboards
- [[DAX Copilot]] (rebranded **Microsoft Dragon Copilot** in marketing; vault keeps DAX Copilot filename per wikilink-stability decision) — ambient clinical documentation
- [[Microsoft Fabric]] — healthcare data solutions for analytics on FHIR + claims data

## Key components

| Component | What it does | Status |
|---|---|---|
| Azure Health Data Services | Umbrella for FHIR + DICOM + MedTech services in Azure | GA |
| FHIR service | HL7 FHIR R4-compliant patient data plane | GA |
| DICOM service | Medical-imaging data plane (DICOM-compliant PACS-grade store) | GA |
| MedTech service | IoMT data ingestion — ingests medical-device telemetry into FHIR | GA |
| Unified patient view | Customer-Insights-for-Healthcare 360° patient profile | GA |
| Patient outreach | Templated patient-engagement campaigns on Customer Insights Journeys | GA |
| Care management | Unified care plan + care-team coordination on Dataverse | GA |
| [[DAX Copilot]] | Ambient clinical documentation (Nuance-descended; rebranded Microsoft Dragon Copilot) | GA |
| Azure AI Health Insights | Pre-built medical text-mining models (oncology, radiology, trial matching) | GA |
| Microsoft Healthcare Agent Service | Conversational-AI agent service for clinical use cases | GA |
| Healthcare data solutions in Microsoft Fabric | Cross-source healthcare lakehouse for analytics | GA |

## Where it surfaces
- Azure portal — Azure Health Data Services workspace (FHIR + DICOM + MedTech)
- [[Dynamics 365 Customer Service]] workspace — care management + patient outreach surfaces
- [[Dynamics 365 Customer Insights]] — Unified patient view + journey campaigns
- [[Microsoft Teams]] — virtual visits via EHR integration; clinical-collaboration channels; ambient note creation through Dragon Copilot
- Dragon Copilot mobile + web app — clinician ambient-documentation surface (separate licensing per clinician)
- [[Microsoft Fabric]] — healthcare data solutions workspace
- [[Power BI]] — clinical and operational dashboards on FHIR + claims data

## Cost model
- **Microsoft Cloud for Healthcare wrapper itself does not have its own per-user license** in 2026 — Microsoft retired the standalone industry-cloud add-on SKU (commonly remembered as "Microsoft Cloud for Healthcare $20/u/mo") during the 2024-2025 industry-cloud restructuring. Components are now licensed individually
- **Azure Health Data Services** — consumption-priced (FHIR / DICOM / MedTech services bill on storage + transactions)
- **Dragon Copilot** ([[DAX Copilot]]) — per-clinician subscription, separately licensed; verify current $ at quote time
- **Microsoft Healthcare Agent Service** — Copilot-Credits-metered or transaction-priced; verify at quote time
- **Healthcare data solutions in Microsoft Fabric** — runs on the customer's Fabric capacity
- **Customer Insights for Healthcare** — runs on the customer's [[Dynamics 365 Customer Insights]] tenant subscription
- **Care management + patient outreach apps** — Power Platform / Dynamics 365 use rights with qualifying base SKUs

## Not the same as
| Product / surface | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Cloud for Healthcare** (this note) | Industry-cloud wrapper bundling healthcare components | Azure Health Data Services | Wrapper is the umbrella; AHDS is the data-plane services subset |
| Azure Health Data Services | FHIR + DICOM + MedTech data-plane services | Microsoft Cloud for Healthcare | Subset; consumption-priced; can be used standalone without the broader healthcare cloud |
| [[DAX Copilot]] / Dragon Copilot | Ambient clinical documentation (Nuance-descended) | [[Microsoft 365 Copilot]] | Different product, different pricing — Dragon Copilot is per-clinician, NOT a Microsoft 365 Copilot bundle inclusion |
| Microsoft Healthcare Agent Service | Conversational-AI agent for clinical use cases | Azure AI Foundry Bot Service | Healthcare-specific templates + medical-knowledge grounding on top of agent runtime |
| Epic / Cerner (Oracle Health) / MEDITECH / Allscripts (Veradigm) / athenahealth | EHR systems | Microsoft Cloud for Healthcare | EHRs are the system-of-record; the Microsoft cloud integrates with them via FHIR + Teams, doesn't replace |
| Salesforce Health Cloud | Salesforce-anchored CRM-for-healthcare | Microsoft Cloud for Healthcare | Direct competitive alternative for the patient-engagement + care-coordination side |
| ServiceNow Healthcare and Life Sciences | ServiceNow-native healthcare workflow | Microsoft Cloud for Healthcare | Direct competitive alternative for healthcare ITSM + workflow |
| Innovaccer / Health Catalyst / Arcadia | Healthcare data-platform pure-plays | Microsoft Cloud for Healthcare + Fabric | Pure-play competitors on the analytics + population-health side |
| Industry view [[Healthcare]] | The buyer-side framing — HIPAA, regulatory, persona, license mix | This product note | Product note describes the SKU; buyer/regulatory context belongs on the Industries-folder note |

## Talking points (VAR lens)
- **"Microsoft Cloud for Healthcare" → "Microsoft for Healthcare"** rebrand — most customers + procurement still use the legacy name; both resolve to the same offering
- **Standalone industry-cloud add-on SKU retired** — quote individual components (AHDS consumption + DAX Copilot per-clinician + Customer Insights tenant + Fabric capacity), not a single line-item; this is the most common 2026 quoting mismatch
- **Dragon Copilot is the headline product in 2026 healthcare conversations** — separately licensed per clinician; NOT bundled in [[Microsoft 365 Copilot]]; surface as a separate budget line in every healthcare deal where ambient clinical documentation is in scope
- **Epic + Cerner integration is a Teams story** — Teams EHR connector is the real wedge in provider-network deals; pitch with Teams Premium for advanced calling features
- **HIPAA BAA covers all in-scope services** — verify against the live BAA service list at quote time; Dragon Copilot has its own BAA terms separate from M365
- **21st Century Cures Act + ONC interoperability** — FHIR-data-sharing requirements are the regulatory tailwind; AHDS is the technical answer
- **GxP qualification packages from Microsoft** — for life sciences customers running computer-system-validated workloads on Azure
- **Healthcare data solutions in Microsoft Fabric** — Fabric is the strategic upsell; pitches well into customers consolidating off legacy clinical data warehouses (Cloudera / Cerner HealtheIntent / Health Catalyst)
- **Don't pitch as an EHR replacement** — Microsoft Cloud for Healthcare integrates with Epic, Cerner, MEDITECH; doesn't replace them
- **Implementation is consulting-heavy** — typical engagement is 3-12 months for a multi-component rollout; bundle GSI partner (Avanade / Hitachi / HSO / KPMG / Deloitte) services
- **Competitive landscape**: Salesforce Health Cloud (CRM-for-healthcare alternative) / ServiceNow Healthcare and Life Sciences (workflow alternative) / Innovaccer + Health Catalyst + Arcadia (analytics + population-health pure-plays) / Oracle Health (post-Cerner-acquisition platform play) / Veradigm + athenahealth (EHR-adjacent platform plays). Pitch on Microsoft-anchored accounts; uphill against Salesforce-Health-Cloud-anchored or Epic-anchored accounts unless data-interoperability is the conversation

## Related
- [[Healthcare]] — companion buyer-side industry view (regulatory, license mix, persona)
- [[DAX Copilot]] — ambient clinical documentation (rebranded Dragon Copilot)
- [[Dynamics 365 Customer Insights]] — Unified patient view foundation
- [[Dynamics 365 Customer Service]] — care management + patient outreach surface
- [[Microsoft Teams]] — EHR integration + virtual visit surface
- [[Microsoft Fabric]] — healthcare data solutions workspace

## External links
- [Microsoft for Healthcare (marketing)](https://www.microsoft.com/en-us/industry/health)
- [Microsoft for Healthcare docs](https://learn.microsoft.com/en-us/industry/healthcare/)
- [Azure Health Data Services](https://learn.microsoft.com/en-us/azure/healthcare-apis/)
- [Microsoft Dragon Copilot](https://www.microsoft.com/en-us/health-solutions/clinical-workflow/dragon-copilot)
- [HIPAA + Microsoft 365 compliance](https://learn.microsoft.com/en-us/compliance/regulatory/offering-hipaa-hitech)
