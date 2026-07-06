---
type: industry
aliases: [Consumer Goods, CPG]
relevant-products:
  - "[[Microsoft Cloud for Retail]]"
  - "[[Dynamics 365 Commerce]]"
  - "[[Dynamics 365 Customer Insights]]"
  - "[[Dynamics 365 Contact Center]]"
  - "[[Endpoint DLP]]"
common-licenses:
  - "[[Microsoft 365 F1]]"
  - "[[Microsoft 365 F3]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Dynamics 365 Commerce]]"
  - "[[Dynamics 365 Customer Service]]"
  - "[[Dynamics 365 Contact Center]]"
  - "[[Dynamics 365 Customer Insights]]"
tags: [industry, retail]
url: https://www.microsoft.com/en-us/industry/retail
---

# Retail

> Heavy frontline population (store associate, cashier, stock, omnichannel fulfillment) plus corporate (merchandising, planning, marketing, finance). Seasonal headcount swings and high device turnover on the store side.

## Industry-specific products

- [[Microsoft Cloud for Retail]] — unified retail data model on Dataverse
- [[Dynamics 365 Commerce]] — unified commerce POS + e-commerce + merchandising
- [[Dynamics 365 Customer Insights]] — customer data platform + journey orchestration
- [[Dynamics 365 Contact Center]] — omnichannel customer support (voice, chat, social)
- [[Endpoint DLP]] — cardholder-data loss prevention on store endpoints

## Common license mix

- **Stores:** [[Microsoft 365 F1]] / [[Microsoft 365 F3]] — Teams Walkie Talkie, Shifts, Tasks, shared devices
- **Corporate:** [[Microsoft 365 E3]] (baseline) or [[Microsoft 365 E5]] (security + analytics)
- **Customer service:** [[Dynamics 365 Customer Service]] + [[Dynamics 365 Contact Center]]
- **Marketing / loyalty:** [[Dynamics 365 Customer Insights]] Data + Journeys

## Regulatory considerations

- **PCI DSS 4.0** — cardholder-data environment; [[Endpoint DLP]] and tokenization are core mitigations
- **CCPA / CPRA (California)** + state privacy laws — consumer data rights
- **GDPR** — EU customer data
- **UK Consumer Duty** — retail financial-services overlap
- **Section 889 / supply-chain origin** — sourcing compliance for certain retailers

## Key concerns

- Seasonal headcount swings require rapid license add/remove automation — [[Microsoft Entra ID]] lifecycle workflows + Intune auto-enrollment pipelines reduce the manual cost of scaling from Black Friday to January.
- Store shared devices need [[Microsoft Intune]] shared-device mode; managed-home-screen configs keep store-specific apps in front and protect against tampering.
- Cardholder-data environment scope is the #1 PCI audit finding — isolate POS / payment traffic from general store Wi-Fi, and enforce [[Endpoint DLP]] policies that prevent PAN-like strings from leaving the environment.
- Customer data goes into Dataverse and often into [[Microsoft Fabric]] for analytics; consent and PII handling need to flow end-to-end (Customer Insights consent → Fabric → Power BI).

## External links

- [Microsoft Cloud for Retail](https://www.microsoft.com/en-us/industry/retail)
- [Microsoft Cloud for Retail docs](https://learn.microsoft.com/en-us/industry/retail/)
- [Dynamics 365 Commerce](https://learn.microsoft.com/en-us/dynamics365/commerce/)
