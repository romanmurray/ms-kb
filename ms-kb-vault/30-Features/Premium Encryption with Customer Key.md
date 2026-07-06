---
type: feature
category: encryption
in-skus: [O365-E5, Purview-Suite]
aliases: [Customer Key, BYOK for M365, Service Encryption with Customer Key]
provided-by:
  - "[[Microsoft Purview]]"
included-in:
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Office 365 E5]]"
  - "[[Microsoft Purview Suite]]"
related-features:
  - "[[Encryption at rest and in transit]]"
  - "[[Sensitivity Labels]]"
tags: [feature, purview, encryption, compliance]
url: https://learn.microsoft.com/en-us/purview/customer-key-overview
---

# Premium Encryption with Customer Key

> Bring-your-own-key (BYOK) for data at rest across Exchange Online, SharePoint Online, OneDrive for Business, and Teams. Customer supplies root keys stored in [[Azure Key Vault]]; Microsoft's service encrypts content with those keys, and revoking the keys renders the data unreadable to Microsoft. A tenant-level control for customers with regulatory-driven key-custody requirements.

## Provided by

- [[Microsoft Purview]] — tenant-level key management lives in the Purview compliance portal; the underlying key storage is Azure Key Vault (separate Azure subscription required for the vault).

## Related features

- [[Encryption at rest and in transit]] — every tenant has Microsoft-managed at-rest encryption by default. Customer Key replaces the Microsoft-managed key roots with customer-managed ones.
- [[Sensitivity Labels]] — message-level / item-level encryption applied via labels is a separate mechanism; Customer Key is tenant-wide at-rest encryption beneath it.

## Included in licenses

E5-tier compliance capability. Bundled in M365 / Office 365 E5 SKUs and in the **Microsoft Purview Suite** (formerly known as Microsoft 365 E5 Compliance) add-on.

- 🎫 [[Microsoft 365 E5]]
- 🎫 [[Microsoft 365 E7]] (includes M365 E5)
- 🎫 [[Office 365 E5]]
- 🎫 [[Microsoft Purview Suite]]

⚠ **Eligibility and operational footguns.** (1) The Microsoft Purview Suite requires Microsoft 365 E3 (or Office 365 E3) as the base — Business Premium customers cannot attach it. (2) Customer Key requires additional Azure infrastructure (two Azure Key Vaults per data encryption policy, HSM-protected keys, availability regions aligned with the Microsoft 365 data residency). Operational cost and complexity are meaningful — sell Customer Key only when regulatory or data-sovereignty requirements actually mandate customer key custody, not as a default "more secure" upsell.

## External links

- [Customer Key overview (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/customer-key-overview)
- [Set up Customer Key (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/customer-key-set-up)
- [Roll, rotate, and revoke Customer Keys (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/customer-key-manage)
