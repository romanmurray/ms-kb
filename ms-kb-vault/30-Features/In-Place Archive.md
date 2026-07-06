---
type: feature
category: compliance
in-skus: [Exchange-Online-Archiving, Purview-Suite]
aliases: [Archive Mailbox, Online Archive, Auto-expanding Archive, Exchange Online Archiving]
provided-by:
  - "[[Exchange Online]]"
included-in:
  - "[[Exchange Online Plan 2]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Microsoft Purview Suite]]"
  - "[[Office 365 E3]]"
  - "[[Office 365 E5]]"
related-features:
  - "[[Litigation Hold]]"
  - "[[Shared Mailboxes]]"
tags: [feature, exchange, compliance]
url: https://learn.microsoft.com/en-us/purview/autoexpanding-archiving
---

# In-Place Archive

> Secondary "Online Archive" mailbox appearing as a separate folder hierarchy in Outlook alongside the primary mailbox. 100 GB default capacity; auto-expanding archiving grows it incrementally to 1.5 TB when enabled. Exchange Online Plan 2 capability — Plan 1-equivalent SKUs do not have an archive mailbox at all.

## Provided by

- [[Exchange Online]] — archive mailbox is a Plan 2 service-plan capability. Plan 1-equivalent SKUs (Business Basic, Business Standard, Office 365 E1, F3 kiosk tiers) lack it by default; an Exchange Online Archiving add-on is required to light it up on those tenants.

## Related features

- [[Litigation Hold]] — archive content is preserved the same way as primary mailbox content when a hold is applied.
- [[Shared Mailboxes]] — shared mailboxes need EXO Plan 2 assigned directly to use an archive.

## Included in licenses

Gated on the Exchange Online Plan 2 service plan — any SKU bundling Plan 2 includes the archive mailbox.

- 🎫 [[Exchange Online Plan 2]]
- 🎫 [[Microsoft 365 Business Premium]] (EXO P2-equivalent)
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]]
- 🎫 [[Office 365 E3]] / [[Office 365 E5]]
- 🎫 [[Microsoft Purview Suite]] (when stacked on a tenant whose base SKU includes EXO P2)

**Archive absent by default** on Exchange Online Plan 1, Microsoft 365 Business Basic / Standard, Office 365 E1, Microsoft 365 F3, and Office 365 F3 (kiosk mailboxes). Exchange Online Archiving is sold as a standalone add-on for these tenants. Microsoft 365 F1 has no mailbox at all.

⚠ **Auto-expanding is opt-in, not default.** Tenant admin must enable auto-expanding archiving via Purview or PowerShell (`Set-OrganizationConfig -AutoExpandingArchive`). Without it, the archive caps at the base 100 GB. Microsoft ended the older "unlimited" framing — the current ceiling is **1.5 TB per mailbox** (inclusive of Recoverable Items). Plan retention strategies to fit within that envelope.

## External links

- [Learn about auto-expanding archiving (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/autoexpanding-archiving)
- [Enable auto-expanding archiving (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/enable-autoexpanding-archiving)
- [Exchange Online Archiving service description (Microsoft Learn)](https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-archiving-service-description/exchange-online-archiving-service-description)
