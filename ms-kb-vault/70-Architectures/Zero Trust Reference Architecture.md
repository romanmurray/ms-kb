---
type: architecture
deployment-model: [cloud]
aliases: [Zero Trust, ZT]
uses-products:
  - "[[Microsoft Entra ID]]"
  - "[[Conditional Access]]"
  - "[[Identity Protection]]"
  - "[[Microsoft Intune]]"
  - "[[Microsoft Defender for Endpoint]]"
  - "[[Microsoft Defender for Cloud Apps]]"
  - "[[Purview Information Protection]]"
  - "[[Purview DLP]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Entra Internet Access]]"
  - "[[Entra Private Access]]"
  - "[[Azure Firewall]]"
suggested-licenses:
  - "[[Microsoft 365 E5]]"
  - "[[Entra Suite]]"
  - "[[Microsoft 365 E7]]"
tags: [architecture, security, zero-trust]
url: https://learn.microsoft.com/en-us/security/zero-trust/
---

# Zero Trust Reference Architecture

> Microsoft's pillar model: Identity, Endpoints, Apps, Data, Infrastructure, Network — each verified explicitly.

## Pillars → products

- **Identity:** [[Microsoft Entra ID]] + [[Conditional Access]] + [[Identity Protection]]
- **Endpoints:** [[Microsoft Intune]] + [[Microsoft Defender for Endpoint]]
- **Apps:** [[Microsoft Defender for Cloud Apps]]
- **Data:** [[Purview Information Protection]] + [[Purview DLP]]
- **Infrastructure:** [[Microsoft Defender for Cloud]]
- **Network:** [[Entra Internet Access]] + [[Entra Private Access]] + [[Azure Firewall]]

## Suggested licensing

- Foundation: [[Microsoft 365 E5]] + [[Entra Suite]]
- Top: [[Microsoft 365 E7]] (bundles E5 + Entra Suite + Copilot + Agent 365)

## External links

- [Zero Trust guidance](https://learn.microsoft.com/en-us/security/zero-trust/zero-trust-overview)
