---
type: feature
category: email-security
aliases: [EOP]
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
  - "[[Anti-phishing]]"
  - "[[Safe Links]]"
  - "[[Safe Attachments]]"
  - "[[Mailbox Auditing]]"
tags: [feature, exchange, email-security]
url: https://learn.microsoft.com/en-us/defender-office-365/eop-about
---

# Exchange Online Protection

> The baseline anti-spam, anti-malware, and anti-spoof layer bundled with every [[Exchange Online]] mailbox. Connection filtering, content filtering, transport rules, quarantine, zero-hour auto purge (ZAP) for email. Microsoft's current docs framing is **"Built-in security features for all cloud mailboxes"** (the URL still resolves to `eop-about` so the EOP brand persists in vault references and partner conversations) — same capability set, marketing language updated to emphasize "built-in" over the legacy EOP product framing. **Does NOT include modern phishing protection, URL detonation, or attachment sandboxing** — that's Microsoft Defender for Office 365 Plan 1 (MDO P1), a separately-licensed upsell.

## Provided by

- [[Exchange Online]] — EOP is a component of Exchange Online, not a separate product; every EO mailbox inherits it.

## Related features

- [[Anti-phishing]] — EOP handles baseline anti-spoof / bulk-phish signals; Microsoft Defender for Office 365 Plan 1 (not Defender for Endpoint — the email-security product, sometimes written MDO P1) adds mailbox intelligence, spoof intelligence, and user/domain impersonation policies layered on top.
- [[Safe Links]] / [[Safe Attachments]] — URL click-time rewriting and attachment sandboxing, provided by Microsoft Defender for Office 365, layered above EOP.
- [[Mailbox Auditing]] — complementary audit trail on mailbox actions (not threat protection).

## Included in licenses

Baked into every SKU that includes an Exchange Online mailbox — not sold as a feature toggle, not gated, identical capability across every tier. The "upgrade path" from EOP is to MDO P1, then MDO P2, not a pricier EOP tier.

- 🎫 [[Exchange Online Plan 1]] / [[Exchange Online Plan 2]]
- 🎫 [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard]] / [[Microsoft 365 Business Premium]]
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]]
- 🎫 [[Microsoft 365 F3]] (2 GB kiosk mailbox — Microsoft 365 F1 has no mailbox and is excluded)
- 🎫 [[Office 365 E1]] / [[Office 365 E3]] / [[Office 365 E5]]
- 🎫 [[Office 365 F3]]

⚠ **VAR framing — EOP ≠ "anti-phishing included."** Customers on entry-tier SKUs (Business Basic / Business Standard / Office 365 E1 / Exchange Online Plan 1 or 2) commonly assume EOP protects against modern phishing. It doesn't: EOP stops bulk spam and known-malware signatures; MDO P1 adds the link-rewriting (Safe Links), sandboxed-attachment (Safe Attachments), and impersonation-protection layers that actually stop targeted phishing. Always pair-quote MDO P1 (the Defender for **Office 365** plan, not the Defender for **Endpoint** plan — both use "P1", and both are in E3, so disambiguate in the line item) at $2/user/month on renewals for any Exchange-including SKU below [[Microsoft 365 Business Premium]].

**July 2026 packaging shift** (per Microsoft's Dec 4, 2025 announcement):
- **Since July 1, 2026** — [[Microsoft 365 E3]] and [[Office 365 E3]] include MDO P1 at no additional cost; a URL Checks subset (a Safe Links-lite capability) was added to [[Office 365 E1]] / [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard]].
- **Tenant rollout completes by August 1, 2026**, with 30-day advance Message Center notices per tenant. Don't tell a customer the feature is already in their admin center — it may arrive any time in the July rollout window. Use "effective July 1; rollout completes by August 1, 2026" in quoting conversations.
- The standalone MDO P1 attach motion has narrowed to Exchange-standalone tenants and remaining E1 / Business Basic / Business Standard customers who need full Safe Links / Safe Attachments / advanced Anti-phishing beyond URL Checks.

## External links

- [Exchange Online Protection overview (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/eop-about)
- [EOP vs Defender for Office 365 feature comparison (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/mdo-security-comparison)
- [Microsoft 365 packaging and pricing updates FAQ (Microsoft Licensing)](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates-FAQ)
