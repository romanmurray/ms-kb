---
type: feature
category: email-security
in-skus: [Defender-O365-Plan-2, Defender-Suite, O365-E5]
aliases: [Explorer, MDO Threat Explorer]
provided-by:
  - "[[Microsoft Defender for Office 365]]"
included-in:
  - "[[Microsoft Defender for Office 365 Plan 2]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Office 365 E5]]"
  - "[[Microsoft Defender Suite]]"
related-features:
  - "[[Real-time detections]]"
  - "[[Automated Investigation and Response]]"
  - "[[Threat Trackers]]"
tags: [feature, defender, email-security, hunting]
url: https://learn.microsoft.com/en-us/defender-office-365/threat-explorer-threat-hunting
---

# Threat Explorer

> Interactive email-and-Teams threat-hunting surface: all-detections (delivery plus post-delivery), rich property filters, saved queries, campaign pivots, Move/Delete and Propose-Remediation actions. MDO P2 only — the [[Real-time detections]] experience in P1 is a narrower subset.

## Provided by

- [[Microsoft Defender for Office 365]] — Plan 2 exclusive; Real-time detections is the reduced P1 variant (see its own feature note).

## Related features

- [[Real-time detections]] — the P1 subset (delivery-time events only, Submit/Allow-Block-list actions only).
- [[Automated Investigation and Response]] — AIR can be invoked from Threat Explorer findings.
- [[Threat Trackers]] — campaign-level rollups of Threat Explorer telemetry.

## Included in licenses

MDO Plan 2 exclusive; bundled in the E5 tiers and E5 Security add-on.

- 🎫 [[Microsoft Defender for Office 365 Plan 2]]
- 🎫 [[Microsoft 365 E5]] / [[Microsoft 365 E7]] (MDO P2 bundled)
- 🎫 [[Office 365 E5]] (MDO P2 bundled)
- 🎫 [[Microsoft Defender Suite]] (MDO P2 bundled)

## July 2026 packaging shift

Threat Explorer remains an **MDO P2-exclusive capability** — the July 2026 packaging shift adds MDO P1 to [[Microsoft 365 E3]] / [[Office 365 E3]], which gains the narrower [[Real-time detections]] surface, **NOT** Threat Explorer. Customers wanting post-delivery telemetry, rich property filters, saved queries, or Move/Delete remediation actions still need MDO P2 (or one of the E5 / E7 / Defender Suite / Office 365 E5 bundles) post-rollout. The P1-vs-P2 investigation-surface gap is the cleanest single MDO P2 step-up wedge in 2026.

## External links

- [Threat hunting in Threat Explorer and Real-time detections (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/threat-explorer-threat-hunting)
- [Email security with Threat Explorer (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/threat-explorer-email-security)
