---
type: industry
aliases: [FSI, Banking, Insurance]
relevant-products:
  - "[[Microsoft Cloud for Financial Services]]"
  - "[[Microsoft Purview Communication Compliance]]"
  - "[[Microsoft Purview Insider Risk Management]]"
  - "[[Premium Encryption with Customer Key]]"
  - "[[Microsoft Sentinel]]"
common-licenses:
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Microsoft Purview Suite]]"
  - "[[Microsoft Defender Suite]]"
  - "[[Microsoft Sentinel]]"
tags: [industry, regulated, fsi]
url: https://www.microsoft.com/en-us/industry/financial-services
---

# Financial Services

> Heavily regulated. Communications surveillance for trading desks, insider-trading and market-abuse detection, customer data sovereignty, strict audit + retention windows, multi-jurisdictional privacy.

## Industry-specific products

- [[Microsoft Cloud for Financial Services]] — unified customer profile, loan onboarding, financial-crime data model on Dataverse
- [[Microsoft Purview Communication Compliance]] — FINRA / SEC / MiFID II supervision across Teams, Outlook, Viva Engage
- [[Microsoft Purview Insider Risk Management]] — leaver / front-running / data exfiltration signals
- [[Premium Encryption with Customer Key]] — BYOK / HYOK for tenant encryption
- [[Microsoft Sentinel]] — SIEM with regulator-grade log retention

## Common license mix

- [[Microsoft 365 E5]] or [[Microsoft 365 E7]] — baseline for compliance + security at scale
- [[Microsoft Purview Suite]] — when E3 + compliance (not full E5) is the preferred path
- [[Microsoft Defender Suite]] — for firms with non-Microsoft compliance stacks but Microsoft XDR
- [[Microsoft Sentinel]] — consumption add-on for consolidated SIEM

## Regulatory considerations

- **SEC 17a-4** — broker-dealer records retention (WORM storage); satisfied by [[Microsoft Purview]] retention labels + preservation lock
- **FINRA 3110 / 3120** — supervisory review of communications; maps to [[Microsoft Purview Communication Compliance]]
- **MiFID II** — EU investment-firm call recording and order-handling records ([[Microsoft Teams]] compliance recording via certified partners)
- **GLBA** — US customer financial information privacy
- **Basel III / ORSA / Solvency II** — operational-risk and solvency reporting (data-estate + Power BI / Fabric workloads)
- **GDPR + EU Data Boundary** — residency commitments for EU customer data
- **DORA (EU, Jan 2025)** — digital operational resilience, third-party ICT risk

## Key concerns

- Communication surveillance must cover Teams meetings, chat, AND email in one review queue — [[Microsoft Purview Communication Compliance]] supports all three.
- Data residency: the EU Data Boundary is delivery-complete for core M365 services but verify any add-on (Copilot, Defender for AI) residency claims at quote time.
- Copilot data governance: sensitivity labels must be configured BEFORE Copilot rollout — FSI firms are high-risk for over-permissioned SharePoint surfacing privileged deal data.
- Legal hold + eDiscovery Premium are often contractual requirements ([[Microsoft Purview eDiscovery]] Premium ships in E5 and the E5 Compliance add-on).

## External links

- [Microsoft Cloud for Financial Services](https://www.microsoft.com/en-us/industry/financial-services)
- [Microsoft Cloud for Financial Services docs](https://learn.microsoft.com/en-us/industry/financial-services/)
- [Microsoft Compliance Manager assessments (financial services)](https://compliance.microsoft.com/compliancemanager)
