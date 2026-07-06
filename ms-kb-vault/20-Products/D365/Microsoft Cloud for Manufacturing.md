---
type: product
suite: D365
category: industry
status: ga
aliases: [Microsoft Cloud for Manufacturing, Microsoft for Manufacturing, MCfM]
part-of: [Microsoft 365, Dynamics 365, Microsoft Azure]
pillars: [Dynamics-365, Azure]
deployment-model: [cloud, hybrid]
related:
  - "[[Manufacturing]]"
  - "[[Dynamics 365 Supply Chain Management]]"
  - "[[Dynamics 365 Finance]]"
  - "[[Dynamics 365 Field Service]]"
  - "[[Microsoft Defender for IoT]]"
  - "[[Microsoft Fabric]]"
  - "[[Microsoft Mesh]]"
  - "[[Microsoft Cloud for Sustainability]]"
tags: [product, d365, industry, manufacturing]
url: https://learn.microsoft.com/en-us/industry/manufacturing/
---

# Microsoft Cloud for Manufacturing

> Industry layer for discrete + process manufacturers — covers OT/IT convergence, intelligent factory operations, supply-chain resilience, and partner-led PLM/MES integration. Microsoft rebranded the whole industry-cloud line in 2025 — current marketing is **"Microsoft for Manufacturing"**; "Microsoft Cloud for Manufacturing" persists as the legacy name.

## What it is
Manufacturing-vertical wrapper around [[Dynamics 365]] (Finance + SCM + Field Service), [[Microsoft Azure]] (IoT Operations + AI Foundry), [[Microsoft Fabric]], and [[Microsoft 365]] (Frontline Workers stack). Released early 2022; rebranded 2025. The product's defining trait is its **partner ecosystem** — Microsoft does not ship a native MES (Manufacturing Execution System) or native CAD/PLM; the cloud's value is integration with PTC Windchill, Siemens Teamcenter, AVEVA CONNECT, Rockwell Plex, and Tulip Frontline Operations Platform.

For the **buyer-side** view (license mix, ITAR/CMMC regulatory, OT/IT security pattern), see the companion industry note [[Manufacturing]].

## Built on
- [[Dynamics 365 Supply Chain Management]] — ERP-grade inventory, MRP, production scheduling
- [[Dynamics 365 Finance]] — financial backbone, multi-entity multi-currency
- [[Dynamics 365 Field Service]] — post-sale service dispatch, technician workflows
- [[Microsoft Azure]] — Azure IoT Operations (ruggedized edge), Azure Arc, Azure Digital Twins, Azure AI Foundry
- [[Microsoft Fabric]] — manufacturing data solutions for OT + IT data lakehouse
- [[Microsoft Power Platform]] — connectors for SCADA, MES, PLC, OPC-UA gateways
- [[Microsoft 365]] — Microsoft 365 for Frontline Workers stack (F1 + F3) for shop-floor identity
- [[Microsoft Teams]] — walkie-talkie + frontline-worker app surfaces
- [[Microsoft Mesh]] — immersive collaboration; replaces HoloLens 2 as the forward AR path
- [[Microsoft Defender for IoT]] — OT asset discovery + anomaly detection

## Key components (Microsoft pillars)

| Pillar | What it covers | Anchor products |
|---|---|---|
| **Digital engineering** | Product design, CAD/PLM integration, digital thread | Azure-side; partner: PTC Windchill+, Siemens Teamcenter |
| **Intelligent factories** | Shop-floor visibility, MES, OEE, predictive maintenance | Azure IoT Operations; partner: AVEVA CONNECT, Rockwell Plex, Tulip Frontline Operations |
| **Resilient supply chains** | Demand planning, inventory, supplier collaboration | [[Dynamics 365 Supply Chain Management]], [[Microsoft Fabric]] |
| **Connected customers** | Field service, customer engagement, after-sales | [[Dynamics 365 Field Service]], [[Dynamics 365 Sales]] |

Cross-pillar accelerators:
- Manufacturing data solutions in [[Microsoft Fabric]] (OT + IT data unification)
- Frontline-worker tooling: Teams walkie-talkie, F1/F3 shared-device mode via [[Microsoft Intune]]
- Sustainability Manager (cross-link to [[Microsoft Cloud for Sustainability]] — manufacturing customers are the largest MSM buyer cohort)

## Where it surfaces
- [[Dynamics 365 Supply Chain Management]] web — production planning, MRP, inventory
- [[Dynamics 365 Field Service]] — Dispatch + mobile technician surfaces
- Azure portal — Azure IoT Operations cluster management, Azure Digital Twins workspaces
- [[Microsoft Fabric]] — manufacturing data solutions workspace
- [[Microsoft Teams]] frontline app — shop-floor checklists, walkie-talkie, shift handover
- [[Power BI]] — supply-chain + manufacturing dashboards
- Partner-app surfaces: PTC Windchill+, Siemens Teamcenter, AVEVA CONNECT, Plex, Tulip — running alongside or integrated with the Microsoft stack

## Cost model
- **Microsoft Cloud for Manufacturing wrapper itself does not have its own per-user license** in 2026 — Microsoft retired the standalone industry-cloud add-on SKU during the 2024-2025 industry-cloud restructuring. Components are now licensed individually
- **D365 SCM + Finance + Field Service** — per-user subscriptions; typical pattern is SCM + Finance bundled with universal $30/u/mo D365 attach, FS at $135/u/mo (verify current $ at quote time per pricing-drift pattern)
- **Azure IoT Operations + Azure Digital Twins + Azure Arc** — Azure-consumption-priced
- **Microsoft Fabric** — runs on the customer's Fabric capacity
- **Microsoft 365 F1 / F3** for shop floor — F1 no-mailbox at lower per-user, F3 with mailbox (verify current $ at quote time)
- **Partner platforms (PTC / Siemens / AVEVA / Rockwell / Tulip)** — separately licensed; not part of Microsoft pricing

## Not the same as
| Product / surface | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Cloud for Manufacturing** (this note) | Industry-cloud wrapper bundling D365 + Azure + Fabric + partner ecosystem | A native Microsoft MES | Microsoft does NOT ship a native MES; the cloud's value is integration with PTC / Siemens / AVEVA / Rockwell / Tulip |
| [[Dynamics 365 Supply Chain Management]] | Microsoft's ERP-grade SCM module | An MES | SCM is the planning + execution-recording layer; MES (shop-floor real-time control) is partner territory |
| Azure IoT Operations | Edge runtime + cluster orchestration for industrial IoT | Azure IoT Hub | IoT Operations is the new (Arc-enabled, K8s-native) edge platform; IoT Hub is the legacy device-to-cloud message broker |
| [[Microsoft Mesh]] / HoloLens | Immersive AR/VR for remote expert + training | Microsoft Cloud for Manufacturing | HoloLens 2 hardware end-of-life; Mesh + mobile AR are the forward path; not the centerpiece of the cloud |
| SAP S/4HANA Manufacturing / Oracle SCM Cloud / Infor CloudSuite Industrial / IFS Cloud (asset-intensive) / Plex Smart Manufacturing | ERP / SCM competitive alternatives | D365 SCM | Pure-play ERP alternatives; D365 SCM is the Microsoft-anchored choice |
| Siemens Opcenter / Rockwell FactoryTalk / GE Digital Proficy / Aveva PI System | Pure-play MES / historian / SCADA platforms | Azure IoT Operations | These are the partner platforms the cloud integrates with — not Microsoft products |
| PTC Windchill / Siemens Teamcenter / Dassault 3DEXPERIENCE | PLM platforms | Microsoft Cloud for Manufacturing | Microsoft does NOT ship a PLM; the cloud integrates with these via partner connectors |
| Industry view [[Manufacturing]] | The buyer-side framing — license mix, regulatory (ITAR/CMMC), OT/IT security | This product note | Product note describes the SKU; buyer/regulatory context belongs on the Industries-folder note |

## Talking points (VAR lens)
- **"Microsoft Cloud for Manufacturing" → "Microsoft for Manufacturing"** rebrand — most customers + procurement still use the legacy name; both resolve to the same offering
- **Standalone industry-cloud add-on SKU retired** — quote individual components (D365 SCM + Finance + FS + Azure IoT consumption + Fabric capacity + F1/F3 frontline), not a single line-item
- **Microsoft does NOT ship a native MES** — the most common solution-architect misframing; expect customer questions about manufacturing execution to route to PTC ThingWorx, Rockwell FactoryTalk, AVEVA PI System, or Tulip
- **Microsoft does NOT ship a PLM** — same caveat for product lifecycle management; integrate with PTC Windchill+ or Siemens Teamcenter
- **OT/IT convergence is the dominant security pattern** — pair [[Microsoft Defender for IoT]] with [[Microsoft Sentinel]] for correlated incidents on PLC/HMI/SCADA assets
- **Frontline-worker license discipline** — F1 (no mailbox) vs F3 (with mailbox); plan UPN strategy for shop floor (generic shift accounts vs named users); shared-device mode requires [[Microsoft Intune]] + Android Enterprise / iOS Supervised
- **HoloLens 2 hardware end-of-life** — remote-expert + training workflows shift to mobile AR + [[Microsoft Mesh]]; refresh customer expectations on AR roadmap
- **Microsoft Fabric is the strategic upsell** — manufacturing data solutions in Fabric unify OT (PLC, SCADA) and IT (ERP, MES) data; pitches well against legacy manufacturing data warehouses
- **Sustainability Manager attaches strongly** — manufacturing customers are the largest MSM buyer cohort; cross-pitch [[Microsoft Cloud for Sustainability]]
- **Defense + aerospace ITAR/CMMC** — US-only residency requires M365 GCC High; this is a deal-blocking constraint, not a feature gap; flag early
- **Implementation is partner-led GSI territory** — typical 9-18 month engagements with Avanade / Deloitte / Hitachi / HSO / Sikich / RSM
- **Competitive landscape (ERP/SCM)**: SAP S/4HANA Manufacturing (the largest installed base in mid-large mfg) / Oracle SCM Cloud / Infor CloudSuite Industrial / IFS Cloud (asset-intensive) / Plex Smart Manufacturing Platform (Rockwell-acquired). **(MES partners — Microsoft INTEGRATES with, doesn't compete)**: PTC ThingWorx / Rockwell FactoryTalk / GE Digital Proficy / AVEVA Operations Control / Tulip. **(PLM partners)**: PTC Windchill / Siemens Teamcenter / Dassault 3DEXPERIENCE. Pitch on Microsoft-anchored accounts; uphill against SAP-anchored mfg

## Related
- [[Manufacturing]] — companion buyer-side industry view (license mix, ITAR/CMMC, OT/IT security)
- [[Dynamics 365 Supply Chain Management]] — ERP-grade SCM module
- [[Dynamics 365 Finance]] — financial backbone
- [[Dynamics 365 Field Service]] — post-sale service dispatch
- [[Microsoft Defender for IoT]] — OT asset discovery
- [[Microsoft Fabric]] — manufacturing data solutions
- [[Microsoft Mesh]] — immersive collaboration
- [[Microsoft Cloud for Sustainability]] — adjacent industry cloud (high-attach for manufacturing)

## External links
- [Microsoft for Manufacturing (marketing)](https://www.microsoft.com/en-us/industry/manufacturing)
- [Microsoft for Manufacturing docs](https://learn.microsoft.com/en-us/industry/manufacturing/)
- [Azure IoT Operations](https://learn.microsoft.com/en-us/azure/iot-operations/)
- [Microsoft Defender for IoT](https://learn.microsoft.com/en-us/azure/defender-for-iot/)
