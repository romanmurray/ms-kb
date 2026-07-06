---
type: feature
category: compliance
aliases: [Mailbox Audit Logging]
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
  - "[[Microsoft Purview Suite]]"
  - "[[Office 365 E1]]"
  - "[[Office 365 E3]]"
  - "[[Office 365 E5]]"
  - "[[Office 365 F3]]"
related-features:
  - "[[Litigation Hold]]"
tags: [feature, exchange, compliance, audit]
url: https://learn.microsoft.com/en-us/purview/audit-mailboxes
---

# Mailbox Auditing

> Per-mailbox logging of owner / delegate / admin actions (Create, HardDelete, SoftDelete, MoveToDeletedItems, SendAs, SendOnBehalf, UpdateFolderPermissions, etc.). **Enabled by default on every Exchange Online mailbox since 2019** — no action required to turn on. Audit records flow into the Microsoft Purview unified audit log.

## Provided by

- [[Exchange Online]] — mailbox auditing is default-on on every mailbox provisioned in Exchange Online. Since March 1, 2025, audit data writes only to the unified audit log (no longer to the mailbox's own audit folder).

## Related features

- [[Litigation Hold]] — hold preserves mailbox content; auditing records the actions taken on it. Complementary for eDiscovery investigations.

## Included in licenses

Mailbox auditing is universal — every Exchange Online mailbox SKU has it enabled by default. Microsoft 365 F1 has no mailbox and is excluded.

- 🎫 [[Exchange Online Plan 1]] / [[Exchange Online Plan 2]]
- 🎫 [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard]] / [[Microsoft 365 Business Premium]]
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]]
- 🎫 [[Microsoft 365 F3]]
- 🎫 [[Office 365 E1]] / [[Office 365 E3]] / [[Office 365 E5]]
- 🎫 [[Office 365 F3]]

⚠ **Audit log retention is tier-dependent — that's a separate capability.** Standard audit (E1 / E3 / all Business / F3) retains records for **180 days**. Premium audit retains Exchange / SharePoint / OneDrive / Entra audit records for **1 year by default**, available via any of three license paths per the current `audit-log-retention-policies` Learn doc:

- [[Microsoft 365 E5]] / [[Office 365 E5]] (or [[Microsoft 365 E7]], which includes E5)
- [[Microsoft Purview Suite]] (formerly known as Microsoft 365 E5 Compliance)
- **E5 eDiscovery and Audit add-on** — a narrower per-user license sold for tenants on M365 E3 / Office 365 E3 that want Premium Audit + the full eDiscovery surface without buying the entire Purview Suite

10-year retention requires the separate **10-year Audit Log Retention add-on** layered on top of one of the three paths above. Mailbox auditing itself is universal — what differs is how long the unified audit log keeps the records. Don't conflate the two in VAR conversations: "mailbox auditing is on for everyone; Premium *Audit* retention is the E5 / Purview Suite / eDiscovery-and-Audit-add-on line item."

## External links

- [Manage mailbox auditing (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/audit-mailboxes)
- [Manage audit log retention policies (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies)
- [Unified audit log ingestion changes (March 2025) (Microsoft Community Hub)](https://techcommunity.microsoft.com/blog/microsoft-security-blog/microsoft-exchange-online-search-mailboxauditlog-and-new-mailboxauditlogsearch-w/4366310)
