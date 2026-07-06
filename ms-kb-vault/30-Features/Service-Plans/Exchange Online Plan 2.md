---
type: feature
category: service-plan
in-skus: [M365-E3, O365-E3]
aliases: [EXO Plan 2, EXO P2, Exchange Plan 2]
provided-by:
  - "[[Exchange Online]]"
included-in:
  - "[[Office 365 E3]]"
  - "[[Office 365 E5]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Microsoft 365 Business Premium]]"
related-features:
  - "[[Exchange Online Plan 1]]"
  - "[[In-Place Archive]]"
  - "[[Litigation Hold]]"
  - "[[Data Loss Prevention]]"
  - "[[Mailbox Auditing]]"
tags: [feature, service-plan]
---

# Exchange Online Plan 2

> The upper tier of standalone [[Exchange Online]]: Plan 1 + 100 GB mailbox, unlimited archive, In-Place/Litigation Hold, Exchange-native DLP, and hosted voicemail integration.

**Price:** $8.00 /user/month (annual commitment). [[Exchange Online Plan 1|Plan 1]] is $4.00 — the $4 delta anchors the "rarely the right attach" math below.

## What it does

Exchange Online Plan 2 is the compliance-and-retention tier of Microsoft's hosted Exchange service. Everything in [[Exchange Online Plan 1]] — mailbox, calendar, EOP anti-spam/anti-malware, EAC/PowerShell admin, hybrid and migration tooling, Outlook on the web / mobile, EWS/EAS — plus the features below.

### Key additions over Plan 1

- **100 GB mailbox** (Plan 1 is 50 GB)
- **Unlimited in-place [[In-Place Archive|archive]]** with auto-expanding archive (Plan 1 has no archive)
- **In-Place Hold and [[Litigation Hold]]** for legal preservation (Plan 1 has neither)
- **Exchange-native [[Data Loss Prevention]]** via [[Microsoft Purview Data Loss Prevention]] policies scoped to mail (Plan 1 does not include DLP)
- **Inactive mailboxes** — preserve content of a departed user's mailbox without a paid license, indefinitely
- **Hosted voicemail / third-party PBX voicemail integration** (Plan 1 does not)
- **Unified Messaging reports** in the admin center

## Talking points

- **Business Premium is Plan 2-equivalent on compliance, not on storage.** Business Premium gets archive, hold, DLP, and voicemail integration — but its mailbox cap is still 50 GB, not 100 GB. Customers who need both full compliance *and* the 100 GB ceiling must be on Office 365 E3+ / Microsoft 365 E3+.
- **Standalone Plan 2 is rarely the right attach.** If a customer needs Plan 2 features they usually need Office apps too; Office 365 E3 almost always costs less than Exchange Online Plan 2 + standalone Office. The standalone Plan 2 SKU persists mainly for Exchange-only customers (e.g., mailbox-only service accounts, email-only frontline variants where F3 isn't enough).
- **"Unlimited archive" is auto-expanding archive**, not truly infinite — Microsoft expands the archive in 50 GB increments as it fills, up to published service limits. Customers planning >1.5 TB per user should review the current [Exchange Online limits](https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits).
- **DLP in Plan 2 covers mail only.** For DLP across SharePoint, OneDrive, Teams, Endpoint, and Defender for Cloud Apps, the customer needs [[Microsoft Purview Suite]] or the [[Microsoft Purview Data Loss Prevention]] standalone add-on.
- **EWS deprecation affects both tiers.** Phased disablement October 1, 2026; permanent retirement April 1, 2027. Any customer with EWS-based apps (most third-party archiving/compliance tools pre-Graph) needs a migration plan regardless of Plan 1 vs Plan 2.

## Provided by

- [[Exchange Online]]

## Related features

- [[Exchange Online Plan 1]] — peer tier (Plan 2 is a superset)
- [[In-Place Archive]] — unlimited archive added in Plan 2
- [[Litigation Hold]] — legal preservation, Plan 2-gated
- [[Data Loss Prevention]] — Exchange-native DLP, Plan 2-gated
- [[Mailbox Auditing]] — audit log capability tied to compliance tier

## Included in licenses

- 🎫 [[Office 365 E3]]
- 🎫 [[Office 365 E5]]
- 🎫 [[Microsoft 365 E3]]
- 🎫 [[Microsoft 365 E5]]
- 🎫 [[Microsoft 365 E7]]
- 🎫 [[Microsoft 365 Business Premium]] — compliance-parity with a 50 GB mailbox; see talking points

## External links

- [Exchange Online service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-service-description/exchange-online-service-description)
- [Exchange Online limits (mailbox, archive, message size)](https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits)
- [Microsoft 365 Enterprise plan comparison](https://aka.ms/M365EnterprisePlans)
