---
type: industry
aliases: [Mfg, Industrial]
relevant-products:
  - "[[Microsoft Cloud for Manufacturing]]"
  - "[[Dynamics 365 Supply Chain Management]]"
  - "[[Dynamics 365 Field Service]]"
  - "[[Microsoft Mesh]]"
  - "[[Microsoft Defender for IoT]]"
common-licenses:
  - "[[Microsoft 365 F1]]"
  - "[[Microsoft 365 F3]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Dynamics 365 Finance]]"
  - "[[Dynamics 365 Supply Chain Management]]"
  - "[[Dynamics 365 Business Central]]"
  - "[[Dynamics 365 Field Service]]"
tags: [industry, manufacturing]
url: https://www.microsoft.com/en-us/industry/manufacturing
---

# Manufacturing

> Mixed workforce — shop floor (shift-based, deskless, OT-connected) alongside engineering, supply-chain planning, finance, and corporate. OT/IT convergence is the defining technical concern; ERP is the defining commercial concern.

## Industry-specific products

- [[Microsoft Cloud for Manufacturing]] — Dataverse-based data model for production, quality, and supply chain
- [[Dynamics 365 Supply Chain Management]] — ERP-grade inventory, MRP, production scheduling
- [[Dynamics 365 Field Service]] — post-sale service dispatch, technician workflows
- HoloLens / [[Microsoft Mesh]] — remote expert, training, digital-twin visualization (HoloLens 2 device is sunsetting; Mesh + mobile Remote Assist are the forward path)
- [[Microsoft Defender for IoT]] — OT asset discovery and threat detection

## Common license mix

- **Shop floor:** [[Microsoft 365 F1]] (no mailbox) or [[Microsoft 365 F3]] (with mailbox) — depending on whether the worker needs a personal email identity
- **Engineering / admin:** [[Microsoft 365 E3]] or [[Microsoft 365 E5]]
- **ERP:** [[Dynamics 365 Finance]] + [[Dynamics 365 Supply Chain Management]] for mid-enterprise; [[Dynamics 365 Business Central]] for SMB
- **Field service:** [[Dynamics 365 Field Service]] for technicians

## Regulatory considerations

- **ITAR / EAR (defense / aerospace)** — export-controlled data; US-only residency requires Microsoft 365 GCC High (see [[Government]]) or equivalent
- **ISO 27001 / 27002** — information-security management
- **NIST 800-171 / CMMC 2.0** — US defense-industrial-base cybersecurity (flow-down from DoD contracts)
- **IEC 62443** — industrial automation and control security standard
- **NIS2 (EU)** — critical-sector cybersecurity reporting
- **GDPR** — European employee and customer data

## Key concerns

- OT/IT convergence is the dominant security pattern — [[Microsoft Defender for IoT]] covers PLC/HMI/SCADA asset discovery and anomaly detection. Usually integrated with [[Microsoft Sentinel]] for correlated incidents.
- Shop-floor F1/F3 rollouts need [[Microsoft Intune]] shared-device mode on ruggedized Android / iOS; plan UPN strategy up front (generic shift accounts vs named users).
- HoloLens 2 is sunset for new hardware sales — remote-expert workflows are shifting toward [[Microsoft Teams]] walkie-talkie + Dynamics 365 Guides on mobile/tablet and [[Microsoft Mesh]] for immersive collaboration.
- Supply-chain disruption scenarios drive dashboards — [[Microsoft Fabric]] + Power BI are the modern layer; legacy shops may still be on classic data warehouse + Power BI import.

## External links

- [Microsoft Cloud for Manufacturing](https://www.microsoft.com/en-us/industry/manufacturing)
- [Microsoft Cloud for Manufacturing docs](https://learn.microsoft.com/en-us/industry/manufacturing/)
- [Microsoft Defender for IoT](https://learn.microsoft.com/en-us/azure/defender-for-iot/)
