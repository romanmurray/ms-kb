---
type: product
suite: Security
category: threat-protection
status: ga-mixed
pillars: [Security]
deployment-model: [cloud]
aliases: [Defender for IoT, D4IoT, Azure Defender for IoT, CyberX]
part-of:
  - "[[Microsoft Security]]"
  - "[[Microsoft Defender XDR]]"
related:
  - "[[Microsoft Defender XDR]]"
  - "[[Microsoft Defender for Endpoint]]"
  - "[[Microsoft Sentinel]]"
  - "[[Microsoft Defender for Cloud]]"
tags: [product, security, iot, ot, defender]
url: https://learn.microsoft.com/en-us/defender-for-iot/
---

# Microsoft Defender for IoT

> **Threat detection and vulnerability management for OT (operational technology) and enterprise IoT device estates.** Covers industrial control systems (ICS/SCADA), building management systems, healthcare OT, and enterprise IoT (printers, smart TVs, conferencing systems). Originated from Microsoft's 2020 acquisition of **CyberX**. Delivered through **two management portals today**: the **Azure portal experience** (GA, full feature set — the classical path) and the **Defender portal experience (Preview)** integrating OT signals into [[Microsoft Defender XDR]]. Enterprise IoT protection runs on [[Microsoft Defender for Endpoint]] sensors; OT protection uses dedicated network sensors.

## The two experiences (confusing, requires disambiguation)

| Experience | Status | Who it's for |
|---|---|---|
| **Defender for IoT in the Azure portal** | GA, full feature set | All customers today — deployment target for production OT environments. Docs: [Azure overview](https://learn.microsoft.com/en-us/azure/defender-for-iot/organizations/overview) |
| **Defender for IoT in the Defender portal** | **Preview** | Microsoft Defender customers wanting unified IT+OT incident view alongside the rest of the Defender stack. Feature parity incomplete — some capabilities only in the Azure portal today. |

**Practical effect for VAR quoting:** new customer deployments default to the Azure portal path (GA). The Defender portal experience is worth monitoring for customers who value unified IT/OT SOC experience, but don't position it as GA; check current docs at quote time.

## What it covers

- **OT environments (the primary scope)** — industrial networks running ICS/SCADA protocols (Modbus, DNP3, BACnet, EtherNet/IP, S7, OPC-UA, IEC 61850, and dozens more). Passive network monitoring via dedicated sensors; detects OT-specific attack patterns (unauthorized PLC changes, firmware manipulation, rogue device enrollment, unauthorized command execution).
- **Enterprise IoT devices** — printers, smart TVs, video conferencing systems, VoIP phones, badge readers, purpose-built proprietary devices. Uses [[Microsoft Defender for Endpoint]] network sensors (embedded in Windows 10/11) to passively observe IoT traffic. Separate onboarding motion from OT.
- **Continuous vulnerability discovery** — maps discovered devices against known CVEs and OT-specific vulnerability databases (ICS-CERT advisories).
- **Site security dashboards** — production-site-level views of OT risk posture for CISOs and plant-level OT engineers.

## Cost model

- **OT monitoring:** committed-capacity licensing, priced per monitored device per month. Verify current rates against Azure pricing or partner catalog — the OT pricing has drifted across rebrands.
- **Enterprise IoT monitoring:** included as part of [[Microsoft Defender for Endpoint]] P2 up to a limit; additional enterprise IoT device coverage available as an add-on.
- **No seat-licensing path** — OT is device-count-based by nature.
- **Sensor hardware** — customer provides (physical or virtual appliances); Microsoft ships the software.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Defender for IoT** (this note) | OT + enterprise IoT security | [[Microsoft Defender for Cloud]] | MDC covers **IT cloud workloads** (VMs, containers, storage, AI services). Defender for IoT covers **OT networks and unmanaged IoT devices**. Entirely different deployment models, priced differently, sold to different buyers (plant OT engineer vs cloud security admin). |
| **Enterprise IoT monitoring** (inside Defender for Endpoint P2) | Passive IoT discovery via MDE network sensors | OT monitoring (full product) | Enterprise IoT piggy-backs on existing MDE deployment — no separate sensors needed for discovery of IoT-category devices on corporate networks. OT monitoring uses dedicated sensors deployed in plant/factory networks. |
| **Claroty / Nozomi Networks / Armis / Dragos / Tenable OT Security** | Competing OT security products | Defender for IoT | See VAR positioning — the OT security category has strong specialized competitors, and Microsoft is a credible but not market-leading player. |

## VAR positioning

- **Frame as a known-gap product.** Defender for IoT is in the vault because OT security is a common CISO question for industrial, utilities, healthcare, and manufacturing customers. Microsoft has a credible offering but is **not** the market leader in OT security — Claroty, Nozomi, and Dragos dominate that category. Position honestly.
- **Where Microsoft wins:** customers already bought-in on the Microsoft security stack (MDE, Defender XDR, Sentinel) who want OT signals correlating into the same SOC pane. The tenant-native integration is real — OT alerts feed Defender XDR, correlate with endpoint and identity signals, and flow into Sentinel with the rest of the Defender data.
- **Where Microsoft loses:** customers with dedicated OT-security programs who evaluated Claroty / Nozomi / Dragos on specialized OT capability (protocol depth, ICS vendor certifications, OT-specific workflow tooling). Microsoft's OT coverage is broad but not as deep on every protocol as the category leaders.
- **Enterprise IoT is the easier motion.** For customers with Defender for Endpoint P2 already deployed, enabling enterprise IoT monitoring is a configuration change, not a new product purchase. This is the right starter conversation — identify IoT devices on the corporate network, surface risk, upsell full OT coverage if the customer has plant/factory scope.
- **Quote depends on portal choice.** New deployments should plan around the Azure portal experience (GA). The Defender portal experience is in Preview and not ready for production-critical OT SOC workflows.
- **Services-heavy engagement.** OT sensor deployment is specialized work — requires network taps, VLAN planning, plant-IT coordination, OT-engineer stakeholder management. Don't underquote the services side; OT deployments are multi-quarter projects at any meaningful scale.

## Related

- [[Microsoft Defender XDR]] — destination for OT alerts when using the Defender portal experience (Preview)
- [[Microsoft Defender for Endpoint]] — enterprise IoT monitoring runs on MDE sensors
- [[Microsoft Sentinel]] — long-retention OT signal hunting and SIEM correlation
- [[Microsoft Defender for Cloud]] — frequently confused product; IT cloud workloads vs OT

## External links

- [Defender for IoT docs hub (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-for-iot/)
- [Defender for IoT in the Defender portal (Preview)](https://learn.microsoft.com/en-us/defender-for-iot/microsoft-defender-iot)
- [Defender for IoT in the Azure portal (GA)](https://learn.microsoft.com/en-us/azure/defender-for-iot/organizations/overview)
- [Enterprise IoT overview (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-for-iot/enterprise-iot)
