---
type: feature
category: mailbox
aliases: [Shared Mailbox]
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
  - "[[Resource Mailboxes]]"
  - "[[In-Place Archive]]"
  - "[[Litigation Hold]]"
tags: [feature, exchange, mailbox]
url: https://learn.microsoft.com/en-us/exchange/collaboration-exo/shared-mailboxes
---

# Shared Mailboxes

> Unlicensed team mailboxes (info@, sales@, support@) that multiple users access via Send As / Send on Behalf / Full Access permissions. 50 GB default — no Exchange Online seat consumed by the shared mailbox itself.

## Provided by

- [[Exchange Online]] — any tenant with at least one mailbox-bearing SKU can create shared mailboxes. The licensed users holding the access permissions consume seats; the mailbox does not.

## Related features

- [[Resource Mailboxes]] — room and equipment mailbox variants (same unlicensed-by-default pattern).
- [[In-Place Archive]] / [[Litigation Hold]] — **require a paid Exchange Online Plan 2 license assigned to the shared mailbox** if archive capacity or legal preservation is needed. Bare shared mailboxes can't use either.

## Included in licenses

Shared mailbox creation is universal across every Exchange-including SKU; the mailbox itself is unlicensed up to 50 GB. Microsoft 365 F1 has no mailbox and is excluded.

- 🎫 [[Exchange Online Plan 1]] / [[Exchange Online Plan 2]]
- 🎫 [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard]] / [[Microsoft 365 Business Premium]]
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]]
- 🎫 [[Microsoft 365 F3]]
- 🎫 [[Office 365 E1]] / [[Office 365 E3]] / [[Office 365 E5]]
- 🎫 [[Office 365 F3]]

⚠ **VAR footgun — hold / archive / >50 GB on a shared mailbox needs a paid license.** A shared mailbox placed on litigation hold, included in an eDiscovery case, provisioned with an archive mailbox, or grown beyond 50 GB needs a paid license assigned directly to the shared mailbox itself (not just to the users accessing it). Per the current Exchange Online service description, the qualifying license is **Exchange Online Plan 2 OR Exchange Online Plan 1 with the Exchange Online Archiving (EOA) add-on**. The EOA-add-on path lets tenants on lower-tier base SKUs avoid jumping the entire shared-mailbox population to EXO P2 — relevant when only a subset of shared mailboxes need hold/archive coverage. Customers frequently miss this and assume "shared = free always." Regulated-industry customers (finance, healthcare, legal) routinely end up licensing 5–20% of their shared mailboxes for compliance reasons.

## External links

- [Shared mailboxes in Exchange Online (Microsoft Learn)](https://learn.microsoft.com/en-us/exchange/collaboration-exo/shared-mailboxes)
- [Shared mailbox licensing requirements (Microsoft Learn)](https://learn.microsoft.com/en-us/exchange/collaboration-exo/shared-mailboxes#licenses-and-permissions-for-shared-mailboxes)
