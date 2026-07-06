---
type: feature
category: content
aliases: [Guest Sharing, Anonymous Sharing, Anyone Links]
provided-by:
  - "[[SharePoint Online]]"
  - "[[OneDrive for Business]]"
included-in:
  - "[[SharePoint Online Plan 1]]"
  - "[[SharePoint Online Plan 2]]"
  - "[[OneDrive for Business Plan 1]]"
  - "[[OneDrive for Business Plan 2]]"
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
  - "[[Document Libraries]]"
  - "[[Team Sites]]"
  - "[[Conditional Access]]"
tags: [feature, content, collaboration, sharepoint]
url: https://learn.microsoft.com/en-us/sharepoint/external-sharing-overview
---

# External Sharing

> Share SharePoint and OneDrive content with people outside the tenant — via guest invitations (Microsoft Entra B2B), "Anyone" links, or org-wide links. Governed at tenant, site, and link level.

## Provided by

- [[SharePoint Online]] (site, library, and link-level governance)
- [[OneDrive for Business]] (per-user scope)

## Related features

- [[Document Libraries]] / [[Team Sites]] (surfaces where sharing is configured)
- [[Conditional Access]] (gates guest sign-in conditions; requires Microsoft Entra ID P1)

## Included in licenses

Core sharing capability is universal across all SharePoint/OneDrive-including SKUs. Advanced governance — Conditional Access on guests, risk-based guest access, access reviews — requires Microsoft Entra ID P1 or P2, sold separately or via Enterprise Mobility + Security E3 / E5.

- 🎫 [[SharePoint Online Plan 1]] / [[SharePoint Online Plan 2]] (standalone; end-of-sale June 2026)
- 🎫 [[OneDrive for Business Plan 1]] / [[OneDrive for Business Plan 2]] (standalone; end-of-sale June 2026)
- 🎫 [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard]] / [[Microsoft 365 Business Premium]]
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]]
- 🎫 [[Office 365 E1]] / [[Office 365 E3]] / [[Office 365 E5]]
- 🎫 [[Microsoft 365 F1]] / [[Microsoft 365 F3]] / [[Office 365 F3]]

⚠ **F1 receives shares but cannot initiate them.** Microsoft 365 F1 holds **SharePoint Kiosk** entitlements: F1 users can be invited to externally-shared content (incoming guest invitations, "Anyone" links someone else created) but cannot share content out — sharing requires authoring rights, which Kiosk doesn't include. Tenants where F1 is the dominant SKU should set sharing-policy expectations accordingly: an F1 frontline workforce can consume shared content from corporate but is not a publishing surface for external collaboration.

## External links

- [External sharing overview](https://learn.microsoft.com/en-us/sharepoint/external-sharing-overview)
