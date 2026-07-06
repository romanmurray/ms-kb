---
type: feature
category: meetings
in-skus: [Teams-Premium]
aliases: [Teams meeting watermarks, Dynamic watermarking]
provided-by:
  - "[[Microsoft Teams]]"
included-in:
  - "[[Teams Premium]]"
related-features:
  - "[[End-to-end encryption]]"
  - "[[Document watermarking]]"
  - "[[Sensitivity Labels]]"
tags: [feature, teams, meetings, premium]
url: https://learn.microsoft.com/en-us/microsoftteams/configure-meetings-highly-sensitive-protection
---

# Meeting watermarking

> Dynamic overlay of the participant's email address across the video feed and/or shared content during a Teams meeting. Each attendee sees their own identifier on every tile — a deterrent against screen-capture leaks of sensitive meetings. Meeting-organizer opt-in, enforceable automatically via Sensitivity Labels on the meeting.

## Provided by

- [[Microsoft Teams]] — the meeting client renders the overlay. Teams Premium is the add-on that licenses the capability.

## Related features

- [[End-to-end encryption]] — paired with watermarking as the Teams Premium "sensitive meeting" protection stack.
- [[Document watermarking]] — the Purview sibling for document / email overlays (different provider, different license).
- [[Sensitivity Labels]] — meeting sensitivity labels can automatically enforce watermarking, making it policy-driven rather than organizer-toggled.

## Included in licenses

Teams Premium add-on only. Retained as a core Premium capability after the April 1, 2026 feature shift — per that shift some meeting features moved into Teams Enterprise base, but advanced meeting protection (watermarking, E2EE, participant verification) stays in Premium.

- 🎫 [[Teams Premium]]

⚠ **Deterrent, not DRM.** Watermarking deters screen captures but doesn't prevent them — a determined leaker with a phone camera can still capture content, the watermark just identifies them after the fact. Sell it as a *forensic / accountability* control, not a leak-prevention lock. For compliance-grade control pair with meeting end-to-end encryption and sensitivity-label-enforced meeting policy.

## External links

- [Configure Teams meetings with protection for highly sensitive data (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/configure-meetings-highly-sensitive-protection)
- [Teams Premium overview for admins (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/enhanced-teams-experience)
