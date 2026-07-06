---
type: feature
category: email-security
in-skus: [Defender-O365-Plan-2, Defender-Suite, O365-E5]
aliases: [AST, Attack Simulator]
provided-by:
  - "[[Microsoft Defender for Office 365]]"
included-in:
  - "[[Microsoft Defender for Office 365 Plan 2]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Office 365 E5]]"
  - "[[Microsoft Defender Suite]]"
related-features:
  - "[[Threat Explorer]]"
  - "[[Automated Investigation and Response]]"
tags: [feature, defender, email-security, training]
url: https://learn.microsoft.com/en-us/defender-office-365/attack-simulation-training-get-started
---

# Attack Simulation Training

> Tenant-native phishing simulation: admin picks a payload, delivers it from a test sender to a target user list, tracks who clicks / enters credentials / reports, and auto-assigns remedial training. MDO P2 only — **not available in P1**.

## Provided by

- [[Microsoft Defender for Office 365]] — runs inside the Defender portal, no separate SSO or platform.

## Related features

- [[Threat Explorer]] — the broader P2 hunting surface that surfaces real (not simulated) campaigns.
- [[Automated Investigation and Response]] — AIR playbooks can be triggered by user-reported responses to simulations.

## Included in licenses

Exclusive to MDO Plan 2 and the bundles that include it.

- 🎫 [[Microsoft Defender for Office 365 Plan 2]]
- 🎫 [[Microsoft 365 E5]] / [[Microsoft 365 E7]] (MDO P2 bundled)
- 🎫 [[Office 365 E5]] (MDO P2 bundled)
- 🎫 [[Microsoft Defender Suite]] (MDO P2 bundled)

⚠ **VAR framing — don't oversell as a KnowBe4 / Hoxhunt replacement.** Attack Simulation Training is tenant-native (delivers inside Outlook, no separate SSO, policy authored in Defender portal) but lighter on curriculum / training-content depth than dedicated security-awareness platforms. Sell MDO P2 for the *combination* (Safe Links + Safe Attachments + Anti-phishing + simulation + investigation), not for simulation alone. Customers whose primary need is a phishing-training program with deep content typically still choose a third-party awareness platform.

## Government cloud availability

AST is available across [[Microsoft 365 GCC|GCC]], [[Microsoft 365 GCC High|GCC High]], and DoD environments — but **GCC High and DoD environments have material feature restrictions** relative to commercial / GCC:

- **No payload automation** — admins must use admin-uploaded payloads instead of Microsoft-curated payload automation.
- **No recommended payloads** — the Microsoft-curated payload library that drives "what's trending in real-world phishing" is not available; customers build payloads manually.
- **No predicted compromised rate** — the ML model that estimates click-through likelihood per user / payload is not available, so simulation outcome metrics rely on actual click data only.

Plan AST simulation programs in GCC High / DoD with the manual-payload-authoring workload baked in; pitch the platform as a simulation engine, not as a curated phishing-training service. Commercial / GCC customers get the full feature set with no equivalent restrictions.

## July 2026 packaging shift

AST remains an **MDO P2-exclusive capability** — the July 2026 packaging shift adds MDO P1 to [[Microsoft 365 E3]] / [[Office 365 E3]], which does **not** include AST. Customers wanting native phishing simulation still need MDO P2 (or one of the E5 / E7 / Defender Suite / Office 365 E5 bundles) post-rollout. The standalone P2 step-up motion stays — useful for E3 customers post-rollout who don't want a third-party awareness platform but want native simulation.

## External links

- [Get started with Attack simulation training (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/attack-simulation-training-get-started)
- [Simulate a phishing attack (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/attack-simulation-training-simulations)
