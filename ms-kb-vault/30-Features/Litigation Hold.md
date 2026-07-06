---
type: feature
category: compliance
in-skus: [Exchange-Online-Archiving, Purview-Suite]
aliases: [Legal Hold, Mailbox Hold]
provided-by:
  - "[[Exchange Online]]"
included-in:
  - "[[Exchange Online Plan 2]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Office 365 E3]]"
  - "[[Office 365 E5]]"
  - "[[Microsoft Purview Suite]]"
related-features:
  - "[[In-Place Archive]]"
  - "[[Shared Mailboxes]]"
  - "[[Mailbox Auditing]]"
tags: [feature, exchange, compliance, ediscovery]
url: https://learn.microsoft.com/en-us/purview/ediscovery-create-a-litigation-hold
---

# Litigation Hold

> Preserve all mailbox content (including deleted items and modified versions) indefinitely or for a defined duration, regardless of user or retention-policy action. Invisible to the mailbox owner. Legal-preservation workflow — distinct from [[Microsoft Purview eDiscovery|eDiscovery]] holds, which can span Exchange / SharePoint / OneDrive / Teams and use case-management surfaces.

## Provided by

- [[Exchange Online]] — Litigation Hold is an Exchange Online Plan 2 service-plan capability. Microsoft has retired the older In-Place Hold feature in favor of Purview eDiscovery holds for cross-workload scenarios; Litigation Hold remains the Exchange-only mailbox-preservation primitive. (Specific In-Place Hold removal date isn't surfaced on the current Microsoft Learn `in-place-and-litigation-holds` page — historically deprecated in 2017 and removed during the 2020-2021 classic-eDiscovery decommissioning. Confirm against Tech Community archive if the exact date matters for a customer conversation.)

## Related features

- [[In-Place Archive]] — same Plan 2 gate; archive content is preserved the same way as primary mailbox when a hold is applied.
- [[Shared Mailboxes]] — a shared mailbox under hold REQUIRES EXO Plan 2 assigned directly to the shared mailbox (common quote miss).
- [[Mailbox Auditing]] — complementary: hold preserves content; auditing records the actions taken on it.

## Included in licenses

Gated on the Exchange Online Plan 2 service plan. The **Microsoft Purview Suite** (formerly known as Microsoft 365 E5 Compliance) bundles EXO Plan 2-equivalent hold capability through its Purview eDiscovery component on top of an E3 base.

- 🎫 [[Exchange Online Plan 2]]
- 🎫 [[Microsoft 365 Business Premium]] (EXO P2-equivalent)
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]]
- 🎫 [[Office 365 E3]] / [[Office 365 E5]]
- 🎫 [[Microsoft Purview Suite]]

**Not available** on Exchange Online Plan 1, Microsoft 365 Business Basic / Standard, Office 365 E1, Microsoft 365 F3, Office 365 F3. Microsoft 365 F1 has no mailbox at all.

⚠ **Shared-mailbox quote miss — two license paths.** An otherwise-free shared mailbox placed on Litigation Hold must have a hold-eligible license assigned to the shared mailbox itself. Per Exchange Online limits service description (April 2026), the qualifying paths are:

- **Exchange Online Plan 2** assigned directly to the shared mailbox, OR
- **Exchange Online Plan 1 + Exchange Online Archiving add-on** assigned directly to the shared mailbox

The same rule applies if you want to enable In-Place Archive on the shared mailbox or apply advanced features (Microsoft Defender for Office 365, Purview eDiscovery (Premium), retention policies). Regulated-industry customers routinely end up licensing 5–20% of their shared mailboxes at one of these two stacks purely for hold compliance — model this when scoping shared-mailbox inventories.

## External links

- [Create a Litigation Hold (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/ediscovery-create-a-litigation-hold)
- [Mailbox licensing for eDiscovery hold (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/ediscovery-keep-mailbox-content)
