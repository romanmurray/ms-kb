---
type: feature
category: email-security
in-skus: [Defender-O365-Plan-1, M365-Business-Premium]
aliases: [Anti-phishing policy, Anti-phishing protection, Impersonation protection]
provided-by:
  - "[[Microsoft Defender for Office 365]]"
included-in:
  - "[[Microsoft Defender for Office 365 Plan 1]]"
  - "[[Microsoft Defender for Office 365 Plan 2]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Office 365 E5]]"
  - "[[Microsoft Defender Suite]]"
  - "[[Microsoft 365 E3]]"
  - "[[Office 365 E3]]"
related-features:
  - "[[Safe Links]]"
  - "[[Safe Attachments]]"
  - "[[Exchange Online Protection]]"
tags: [feature, defender, email-security]
url: https://learn.microsoft.com/en-us/defender-office-365/anti-phishing-protection-about
---

# Anti-phishing

> MDO's Anti-phishing policy: user and domain impersonation protection, mailbox intelligence (communication-graph anomaly detection), spoof intelligence, phishing-confidence thresholds, and **Campaign Views** (a P2-only ML / heuristics layer that identifies coordinated phishing campaigns spanning multiple recipients). Layered above the baseline anti-spoof / anti-spam that [[Exchange Online Protection]] provides to every Exchange mailbox.

## Provided by

- [[Microsoft Defender for Office 365]] — the advanced policy layer. Baseline anti-spoof (SPF/DKIM/DMARC enforcement, bulk/spam filtering) is handled by EOP on every Exchange mailbox at no additional cost.

## Related features

- [[Safe Links]] / [[Safe Attachments]] — the other two pillars of MDO P1+ email protection.
- [[Exchange Online Protection]] — the universal baseline; Anti-phishing (this note) is the MDO-licensed upgrade above it.

## Capability tiers (P1 vs P2)

- **P1 capabilities** — user / domain impersonation protection, mailbox intelligence, spoof intelligence, phishing-confidence thresholds. The headline impersonation-detection engine.
- **P2-only capabilities** — **Campaign Views** identifies coordinated phishing campaigns by clustering similar messages received across multiple tenant mailboxes (sender / payload / URL similarity); shows campaign timeline, scope, and remediation state. A pure-P2 capability — not in MDO P1 / Business Premium / standalone Exchange Online. Customers with mature SOC operations rely on Campaign Views to triage at the campaign level rather than per-message.

## Included in licenses

MDO-gated capability — Microsoft Defender for Office 365 Plan 1 (the email-security add-on, distinct from Defender for Endpoint Plan 1) is the entry point. Bundled in Business Premium (P1) and the E5 tiers (P2).

- 🎫 [[Microsoft Defender for Office 365 Plan 1]] / [[Microsoft Defender for Office 365 Plan 2]]
- 🎫 [[Microsoft 365 Business Premium]] (MDO P1 bundled)
- 🎫 [[Microsoft 365 E5]] / [[Microsoft 365 E7]] (MDO P2 bundled)
- 🎫 [[Office 365 E5]] (MDO P2 bundled)
- 🎫 [[Microsoft Defender Suite]] (MDO P2 bundled)

**July 2026 packaging shift:** since July 1, 2026 (tenant rollout completing by August 1, 2026 with 30-day Message Center notices), [[Microsoft 365 E3]] and [[Office 365 E3]] include MDO P1 at no additional cost — advanced Anti-phishing is now a standard E3 feature. Before that, E3 customers had EOP baseline anti-spoof only; the impersonation-protection / mailbox-intelligence layer was the MDO P1 attach.

**DMARC readiness matters.** Impersonation detection leans on inbound DMARC / DKIM / SPF validation. Tenants with no DMARC record (or `p=none` with no monitoring) leave detection accuracy on the table regardless of MDO tier. Include a DMARC hygiene audit in every MDO quote.

## External links

- [Anti-phishing protection in Microsoft 365 (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/anti-phishing-protection-about)
- [Anti-phishing policies (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/anti-phishing-policies-about)
