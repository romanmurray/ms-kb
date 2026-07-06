---
type: feature
category: mailbox
aliases: [Room Mailbox, Equipment Mailbox]
provided-by:
  - "[[Exchange Online]]"
included-in:
  - "[[Exchange Online Plan 1]]"
  - "[[Exchange Online Plan 2]]"
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 Business Standard]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Microsoft 365 F3]]"
  - "[[Office 365 E1]]"
  - "[[Office 365 E3]]"
  - "[[Office 365 E5]]"
  - "[[Office 365 F3]]"
related-features:
  - "[[Shared Mailboxes]]"
tags: [feature, exchange, mailbox]
url: https://learn.microsoft.com/en-us/exchange/recipients-in-exchange-online/manage-resource-mailboxes
---

# Resource Mailboxes

> Room and equipment mailboxes for booking conference rooms, projectors, company cars, huddle spaces, etc. via Outlook / Teams calendar. Auto-accept, auto-decline-conflicts, working-hours restrictions configurable per resource. Unlicensed — no Exchange Online seat consumed per resource.

## Provided by

- [[Exchange Online]] — any tenant with at least one mailbox-bearing SKU can provision resource mailboxes.

## Related features

- [[Shared Mailboxes]] — same "unlicensed by default" pattern for people mailboxes.

## Included in licenses

Universal across every Exchange-including SKU. No per-resource license — rooms, equipment, and bookable resources are free to provision.

- 🎫 [[Exchange Online Plan 1]] / [[Exchange Online Plan 2]]
- 🎫 [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard]] / [[Microsoft 365 Business Premium]]
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]]
- 🎫 [[Microsoft 365 F3]]
- 🎫 [[Office 365 E1]] / [[Office 365 E3]] / [[Office 365 E5]]
- 🎫 [[Office 365 F3]]

⚠ **Unlicensed unless the mailbox crosses 50 GB or uses advanced features.** Microsoft's actual rule for resource mailboxes (and shared mailboxes — same policy): they are **free to provision and operate** as long as they stay under **50 GB** of mailbox storage **and** don't use features that require a paid Exchange Online license — primarily In-Place Archive / online archive, and Litigation Hold. Resource mailboxes that exceed 50 GB or that need archive or hold capabilities must have an Exchange Online Plan 1 (50 GB → 100 GB with archive) or Plan 2 (100 GB + unlimited archive + Litigation Hold) license assigned. Practical scoping rule: typical room and equipment mailboxes never approach the 50 GB ceiling; the exception fires for very-high-traffic shared resource calendars or rooms used as compliance retention targets.

**Teams Rooms devices are a separate licensing motion.** The physical Teams Rooms device needs a Teams Rooms Basic or Pro license; the room resource mailbox it joins meetings as does not. Don't confuse the two line items — they're independent attaches.

## External links

- [Create and manage resource mailboxes (Microsoft Learn)](https://learn.microsoft.com/en-us/exchange/recipients-in-exchange-online/manage-resource-mailboxes)
- [Room mailbox scheduling options (Microsoft Learn)](https://learn.microsoft.com/en-us/exchange/recipients-in-exchange-online/manage-resource-mailboxes#configure-how-a-room-mailbox-handles-meeting-requests)
