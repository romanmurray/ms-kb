---
type: feature
category: service-plan
in-skus: [O365-E1]
aliases: [EXO Plan 1, EXO P1, Exchange Plan 1]
provided-by:
  - "[[Exchange Online]]"
included-in:
  - "[[Office 365 E1]]"
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 Business Standard]]"
related-features:
  - "[[Exchange Online Plan 2]]"
  - "[[Exchange Online Protection]]"
  - "[[Email and calendaring]]"
  - "[[Resource Mailboxes]]"
  - "[[Shared Mailboxes]]"
tags: [feature, service-plan]
---

# Exchange Online Plan 1

> The entry tier of standalone [[Exchange Online]]: 50 GB mailbox, EOP anti-spam/malware, calendar, shared/resource mailboxes, and basic admin. **No archive, no hold, no DLP, no voicemail** — that's what [[Exchange Online Plan 2|Plan 2]] adds.

**Price:** $4.00 /user/month (annual commitment). [[Exchange Online Plan 2|Plan 2]] is $8.00 — the $4 delta buys compliance, retention, and mailbox size.

## What it does

Exchange Online Plan 1 is the mailbox-and-calendar-only tier. Everything a user needs to send and receive business email — 50 GB mailbox, Outlook on the web / mobile / desktop, calendar/contact/resource mailboxes, [[Exchange Online Protection]] anti-spam and anti-malware, Exchange admin center, remote PowerShell, hybrid + IMAP/cutover/staged migration support, basic retention labels, role-based permissions, and Basic message encryption.

### What Plan 1 does *not* include (Plan 2 delta)

- **50 GB mailbox cap**, not 100 GB
- **No in-place archive** (no "online archive" mailbox at all — not reduced, absent)
- **No In-Place Hold or [[Litigation Hold]]** — legal preservation requires Plan 2 or a Purview add-on
- **No Exchange-native [[Data Loss Prevention]]** — mail DLP requires Plan 2 or [[Microsoft Purview Data Loss Prevention]]
- **No inactive mailboxes** — a terminated user's content cannot be preserved without an active license
- **No hosted voicemail / third-party PBX voicemail integration**

## Talking points

- **The step-up from Plan 1 to Plan 2 is almost never sold standalone.** If a customer needs archive, hold, or DLP, the cheaper path is usually a Business Premium or Office 365 E3 upgrade, which also brings compliance features for SharePoint and OneDrive, not just mail.
- **Business Standard ≠ Plan 2.** [[Microsoft 365 Business Standard]] includes Exchange Online Plan 1-equivalent (50 GB mailbox, no archive, no hold, no DLP). Customers confuse "Standard has Office apps" with "Standard has enterprise compliance" — the jump to Business Premium or O365 E3 is what unlocks Plan 2 compliance.
- **F1 and F3 are *not* Plan 1.** [[Microsoft 365 F1]] has no mailbox at all. [[Microsoft 365 F3]] has a 2 GB Kiosk-tier mailbox. Don't map frontline SKUs onto Plan 1's 50 GB ceiling.
- **Plan 1 still gets basic retention policies**, basic message encryption, and Microsoft Defender for Office 365 add-on compatibility — it's not bare-bones, just missing the compliance ceiling.

## Provided by

- [[Exchange Online]]

## Related features

- [[Exchange Online Plan 2]] — peer tier, adds archive, hold, DLP, voicemail
- [[Exchange Online Protection]] — anti-spam and anti-malware (included in Plan 1)
- [[Email and calendaring]] — core mailbox capability
- [[Resource Mailboxes]] — equipment and room mailboxes
- [[Shared Mailboxes]] — shared inbox without per-user license

## Included in licenses

- 🎫 [[Office 365 E1]]
- 🎫 [[Microsoft 365 Business Basic]]
- 🎫 [[Microsoft 365 Business Standard]]

## External links

- [Exchange Online service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-service-description/exchange-online-service-description)
- [Exchange Online limits](https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits)
- [Microsoft 365 Enterprise plan comparison](https://aka.ms/M365EnterprisePlans)
