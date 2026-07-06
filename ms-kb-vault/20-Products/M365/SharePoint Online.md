---
type: product
suite: M365
category: productivity
pillars: [Office-365]
deployment-model: [cloud]
in-skus: [M365-Business-Basic, M365-F1, O365-E1, O365-F3]
aliases: [SPO, SharePoint]
part-of:
  - "[[Microsoft 365]]"
provides:
  - "[[Document Libraries]]"
  - "[[Microsoft Lists]]"
  - "[[Communication Sites]]"
  - "[[Team Sites]]"
  - "[[Microsoft Search]]"
  - "[[SharePoint Syntex]]"
  - "[[Microsoft Syntex]]"
  - "[[Sensitivity Labels]]"
included-in:
  - "[[SharePoint Online Plan 1]]"
  - "[[SharePoint Online Plan 2]]"
  - "[[Microsoft 365 Business Basic|M365 Business]]"
  - "[[Microsoft 365 E3|E3]]"
  - "[[Microsoft 365 E5|E5]]"
  - "[[Microsoft 365 E7|E7]]"
  - "[[Office 365 E1|O365]]"
  - "[[Microsoft 365 F1]]"
  - "[[Microsoft 365 F3]]"
tags: [product, m365, collaboration]
url: https://learn.microsoft.com/en-us/sharepoint/sharepoint-online
---

# SharePoint Online

> Cloud document management, intranet, and collaboration platform.

## What it is

Document libraries, lists, sites (team + communication), search, and the storage layer beneath Teams files. Site storage starts at 1 TB per tenant + 10 GB per licensed user.

## Part of

- ⬆ Suite: [[Microsoft 365]]

## Provides these features

- [[Document Libraries]]
- [[Microsoft Lists]]
- [[Communication Sites]] (intranet)
- [[Team Sites]]
- [[Microsoft Search]]
- [[SharePoint Syntex]] (now part of [[Microsoft Syntex]])
- [[Sensitivity Labels]] (with Purview)

## Included in licenses

- 🎫 [[SharePoint Online Plan 1]] — **standalone SKU on retirement path: end of sale June 1, 2026; end of renewal January 2027; full retirement December 2029.** Direct net-new customers to a bundled M365/O365 SKU instead.
- 🎫 [[SharePoint Online Plan 2]] — same retirement timeline as Plan 1.
- 🎫 All [[Microsoft 365 Business Basic|M365 Business]] / [[Microsoft 365 E3|E3]] / [[Microsoft 365 E5|E5]] / [[Microsoft 365 E7|E7]] / [[Office 365 E1|O365]] SKUs
- 🎫 [[Microsoft 365 F1]] / [[Microsoft 365 F3]] (with frontline limitations)

## Underlies

- [[Microsoft Teams]] file storage
- [[OneDrive for Business]] (same underlying tech, different UX)
- [[Microsoft Loop]] components (stored in user's OneDrive or SharePoint)
- [[Microsoft 365 Copilot]] grounding ([[Work IQ]] indexes SharePoint content)

## Talking points

- Storage caps matter at scale — calculate (1 TB + 10 GB × users)
- "Pooled storage" between OneDrive and SharePoint is a common confusion — they're separate pools
- Copilot grounding requires [[Sensitivity Labels]] to be applied for governance to work

## External links

- [SharePoint Online service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/sharepoint-online-service-description/sharepoint-online-service-description)
- [SharePoint admin center](https://admin.microsoft.com)
