---
type: feature
category: encryption
aliases: [Service Encryption, Microsoft-managed encryption]
provided-by:
  - "[[Microsoft Purview]]"
  - "[[Exchange Online]]"
  - "[[SharePoint Online]]"
  - "[[OneDrive for Business]]"
  - "[[Microsoft Teams]]"
included-in:
  - "[[Exchange Online Plan 1]]"
  - "[[Exchange Online Plan 2]]"
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 Business Standard]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Microsoft 365 F1]]"
  - "[[Microsoft 365 F3]]"
  - "[[Office 365 E1]]"
  - "[[Office 365 E3]]"
  - "[[Office 365 E5]]"
  - "[[Office 365 F3]]"
related-features:
  - "[[Premium Encryption with Customer Key]]"
  - "[[End-to-end encryption]]"
  - "[[Sensitivity Labels]]"
tags: [feature, encryption, security]
url: https://learn.microsoft.com/en-us/purview/encryption
---

# Encryption at rest and in transit

> Microsoft's baseline platform encryption: TLS 1.2+ for all data in transit between Microsoft datacenters and between client and service, plus BitLocker and DKM / service-level encryption for data at rest in Exchange, SharePoint, OneDrive, and Teams. **Universal and automatic** — enabled on every tenant, no configuration required, no license tier variation.

## Provided by

- [[Microsoft Purview]] — the customer-facing governance surface for encryption controls, keys, and compliance reporting.
- [[Exchange Online]] / [[SharePoint Online]] / [[OneDrive for Business]] / [[Microsoft Teams]] — implement at-rest encryption (BitLocker + service-level DKM keys) per workload. Not a feature you license or toggle; it's a floor below every SKU.

## Related features

- [[Premium Encryption with Customer Key]] — replaces Microsoft-managed at-rest key roots with customer-managed ones (E5 / E5 Compliance tier).
- [[End-to-end encryption]] — additional encryption layer on top for specific Teams scenarios (1:1 calls universally, scheduled meetings in Teams Premium).
- [[Sensitivity Labels]] — item-level encryption applied via Purview labels, layered above platform encryption.

## Included in licenses

Universal — every M365 / O365 SKU includes baseline encryption at rest and in transit. It's listed here for completeness so the feature graph has a visible anchor, not because it varies by tier.

- 🎫 All Microsoft 365 and Office 365 SKUs

## External links

- [Encryption in Microsoft 365 (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/encryption)
- [Data encryption in OneDrive and SharePoint (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/office-365-data-encryption-at-rest)
- [How Exchange Online secures your email (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/exchange-online-secures-email-secrets)
