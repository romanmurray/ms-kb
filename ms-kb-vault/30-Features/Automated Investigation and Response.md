---
type: feature
category: email-security
in-skus: [Defender-O365-Plan-2, Defender-Suite, O365-E5]
aliases: [AIR, Automated Investigation, MDO AIR]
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
  - "[[Threat Trackers]]"
  - "[[Attack Simulation Training]]"
tags: [feature, defender, email-security, soar]
url: https://learn.microsoft.com/en-us/defender-office-365/air-about
---

# Automated Investigation and Response

> AIR — playbook-driven auto-investigation of email threats. A user-reported phish, an Explorer-identified malicious campaign, or an admin-initiated manual trigger kicks off a scoped investigation; AIR scans the tenant for the same campaign signals, recommends (or auto-executes, if approved) remediation actions like soft-delete / hard-delete / block-sender, and logs the incident with evidence in the Defender portal. MDO P2 only.

## Provided by

- [[Microsoft Defender for Office 365]] — Plan 2 playbook engine. Not the same as Defender for Endpoint's AIR (which lives in the endpoint-incidents pipeline) — both use the "AIR" acronym but address different surfaces.

## Related features

- [[Threat Explorer]] — the investigation surface AIR usually kicks off from.
- [[Threat Trackers]] — campaigns surfaced in trackers are common AIR triggers.
- [[Attack Simulation Training]] — simulation results can feed AIR playbooks when users misreport real phish as safe.

## Included in licenses

MDO Plan 2 exclusive.

- 🎫 [[Microsoft Defender for Office 365 Plan 2]]
- 🎫 [[Microsoft 365 E5]] / [[Microsoft 365 E7]] (MDO P2 bundled)
- 🎫 [[Office 365 E5]] (MDO P2 bundled)
- 🎫 [[Microsoft Defender Suite]] (MDO P2 bundled)

## 2025-2026 auto-remediation expansion

Microsoft expanded AIR's auto-remediation surface in 2025-2026: building on the 2025 auto-remediation foundation, AIR can now **fully auto-approve pending remediation actions for malicious URL / file similarity clusters** (campaign-style threat clusters where AIR identifies multiple messages sharing a malicious URL or file payload). Previously, similarity-cluster remediations queued as Pending and required admin approval before action; the expansion lets configured policies auto-approve and execute soft-delete / hard-delete / block-sender across the cluster without admin intervention. Tenant policy controls the auto-approval scope; customers tuning false-positive risk can keep manual approval for high-impact actions while auto-approving lower-risk clusters. **Surface in MDO P2 deployment reviews** — many customers are still operating AIR in pre-2025 manual-approval mode and haven't tuned the auto-approval policy.

## July 2026 packaging shift

AIR remains an **MDO P2-exclusive capability** — the July 2026 packaging shift adds MDO P1 to [[Microsoft 365 E3]] / [[Office 365 E3]], which does **not** include AIR. The standalone P2 step-up motion stays — customers needing AIR / Threat Explorer / Threat Trackers / AST still need P2 (or one of the E5 / E7 / Defender Suite / Office 365 E5 bundles) post-rollout. The packaging shift narrows the standalone P1 attach motion but leaves the P2 attach unchanged.

## External links

- [Automated Investigation and Response in Defender for Office 365 (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/air-about)
- [Examples of AIR playbooks (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/air-examples)
