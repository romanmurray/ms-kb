---
type: feature
category: email-security
in-skus: [Defender-O365-Plan-1]
aliases: [Safe Attachments policy, ATP Safe Attachments]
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
  - "[[Anti-phishing]]"
  - "[[Exchange Online Protection]]"
  - "[[Real-time detections]]"
  - "[[Threat Explorer]]"
tags: [feature, defender, email]
url: https://learn.microsoft.com/en-us/defender-office-365/safe-attachments-about
---

# Safe Attachments

> Detonates email attachments in a Microsoft-hosted sandbox before delivery, plus an extended **Safe Attachments for SharePoint, OneDrive, and Microsoft Teams** mode that scans files in document libraries / chat uploads. MDO P1+ feature; Built-in protection preset enables conservative defaults on all licensed users automatically. Customers regularly miss the file-storage scanning toggle, the Safe Documents capability that ships only with [[Microsoft 365 E5]], and the action-mode tradeoff between latency and breadth.

## Provided by

- [[Microsoft Defender for Office 365]] — MDO P1 entry point; bundled in MDO P2 and the E5 / Defender Suite tiers.

## Related features

- [[Safe Links]] — paired URL-rewriting protection; the other Plan 1 prevention pillar.
- [[Anti-phishing]] — MDO's user / domain impersonation + mailbox intelligence layer.
- [[Exchange Online Protection]] — baseline anti-malware signatures running on every mailbox; Safe Attachments is the sandbox-detonation upgrade above EOP.
- [[Real-time detections]] / [[Threat Explorer]] — investigation surfaces that show Safe Attachments verdicts post-delivery.

## What it covers

Safe Attachments has **two distinct policy areas**, each enabled separately:

- **Safe Attachments for email** — inbound message attachments are detonated in a Microsoft sandbox before mail reaches the inbox. Per-policy scoped to recipient users / groups / domains. **The default policy area customers think of when they hear "Safe Attachments."**
- **Safe Attachments for SharePoint, OneDrive, and Microsoft Teams** — a single tenant-wide global toggle (not per-policy). When enabled, files uploaded to any [[SharePoint Online]] document library, [[OneDrive for Business]] folder, or [[Microsoft Teams]] file share are scanned post-upload; malicious files get a "block" property that prevents open / download / share. Off by default — customers must opt in. **Frequently missed in MDO deployments.**

**Safe Documents** is a related-but-separate capability, exclusively in [[Microsoft 365 E5]] (and bundled into [[Microsoft 365 E7]] / [[Microsoft Defender Suite]]). It scans Office files when a user clicks "Enable Editing" on a Protected View document, sending the file to the same Defender backend used by [[Microsoft Defender for Endpoint]] for cloud lookup. **Not in MDO P1 / Plan 2 standalone** — the customer needs the M365 E5 bundle (or A5 / G5 academic / government variants) for Safe Documents specifically.

## Action modes (Safe Attachments for email)

Safe Attachments policies set one of five actions for malicious attachments:

- **Off** — no scanning. Disabled state.
- **Monitor** — scans, lets the message through with the attachment intact, logs the verdict for Defender portal reporting. **Used for tuning before enforcement.**
- **Block** — the default for Built-in protection / Standard / Strict presets. Malicious attachments are stripped; the message is quarantined or delivered with a notification depending on policy. **Recommended for most customers.**
- **Replace** (deprecated direction) — strips the attachment, delivers a placeholder text file. Available for legacy compatibility; Microsoft's recommendation is Block.
- **Dynamic Delivery** — delivers the message body immediately; the attachment is held in detonation and re-attached when scanning completes. **Used when Block-mode latency is unacceptable** (typical detonation completes in ~30 seconds, but worst case can be several minutes for complex payloads). The body-first delivery preserves the user's email-flow expectation; the attachment arrives as a placeholder until the scan finishes. **Not compatible with Bcc recipients beyond the policy scope.**

## Built-in protection preset

**Built-in protection** (one of MDO's preset security policies, alongside Standard and Strict) is the **conservative default** — automatically enabled on all licensed users at MDO P1 activation. It applies a baseline Safe Attachments + Safe Links policy without admin configuration. **Customers who never customize MDO presets still get Safe Attachments coverage** via Built-in protection — but the preset's policy targets the entire tenant, doesn't fine-tune by user group, and doesn't enable the SharePoint / OneDrive / Teams scanning toggle. **Standard preset** raises action levels; **Strict preset** raises further. Most production deployments end up either on Standard with custom policy overrides or with hand-tuned per-group policies.

## July 2026 packaging shift

Since **July 1, 2026** (tenant rollout completing by August 1, 2026 with 30-day Message Center notices), [[Microsoft 365 E3]] and [[Office 365 E3]] include MDO P1 at no additional cost — Safe Attachments is now a standard E3 feature. [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard]] / [[Office 365 E1]] gained a URL Checks subset (Safe Links-lite) but **NOT Safe Attachments** — the attachment-sandbox capability remains an MDO P1 feature, so the standalone P1 attach motion narrowed but persists for the entry-tier SKUs and Exchange-standalone tenants.

## Included in licenses

- 🎫 [[Microsoft Defender for Office 365 Plan 1]] / [[Microsoft Defender for Office 365 Plan 2]]
- 🎫 [[Microsoft 365 Business Premium]] (MDO P1 bundled)
- 🎫 [[Microsoft 365 E3]] / [[Office 365 E3]] (MDO P1 bundled since July 2026)
- 🎫 [[Microsoft 365 E5]] / [[Microsoft 365 E7]] (MDO P2 bundled; M365 E5 also adds Safe Documents)
- 🎫 [[Office 365 E5]] (MDO P2 bundled)
- 🎫 [[Microsoft Defender Suite]] (MDO P2 bundled)

## Talking points

- **The SharePoint / OneDrive / Teams toggle is off by default.** A surprising number of MDO P1 / E5 deployments have it disabled — customers think they're getting file-storage scanning automatically. Always verify in the Defender portal during MDO health checks; flipping it on is free for licensed tenants.
- **Safe Documents is a different feature, M365 E5 only.** Customers conflate Safe Documents with Safe Attachments. Safe Attachments scans email attachments + file-storage uploads; Safe Documents scans Office files at "Enable Editing" time. **Both flow through the Defender backend, but are licensed separately** — Safe Documents requires M365 E5 specifically (not standalone MDO P1 / P2).
- **Dynamic Delivery is the answer for latency-sensitive workflows.** Block mode adds ~30s to message delivery during detonation; for executive-assistant inboxes or trading-desk environments where that delay is operationally unacceptable, Dynamic Delivery delivers the body immediately and the attachment when ready. **Not all customers know this option exists.**
- **Built-in protection is automatic.** Tenants licensed for MDO P1 + don't customize policies still get baseline Safe Attachments coverage via Built-in protection. The pitch isn't "do you have Safe Attachments?" (yes, automatically), it's "have you tuned beyond Built-in protection to Standard or Strict + per-group policies?" That's the services hook.

## External links

- [Safe Attachments in Microsoft Defender for Office 365 (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/safe-attachments-about)
- [Safe Attachments policies (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/safe-attachments-policies-configure)
- [Safe Attachments for SharePoint, OneDrive, and Teams (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/safe-attachments-for-spo-odfb-teams-about)
- [Safe Documents in Microsoft 365 E5 (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/safe-documents-in-e5-plus-security-about)
- [Preset security policies (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/preset-security-policies)
