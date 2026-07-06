---
type: industry
aliases: [EDU, K-12, Higher Ed]
relevant-products:
  - "[[Microsoft Teams]]"
  - "[[Microsoft Intune]]"
  - "[[SharePoint Online]]"
common-licenses:
  - "[[Microsoft 365 A1]]"
  - "[[Microsoft 365 A3]]"
  - "[[Microsoft 365 A5]]"
tags: [industry, education]
url: https://www.microsoft.com/en-us/education
---

# Education

> Split between K-12 (school districts, student devices, tight FERPA posture) and Higher Ed (research compute, multi-tenant faculty/student identity, hybrid governance). Heavy discounting — Microsoft's education SKUs are distinct from commercial.

## Education-specific SKUs

- **Office 365 A1** — free for qualified institutions; web-only Office, Teams, SharePoint
- **Office 365 A3 / A5** — mid / premium Office + email + compliance tiers
- **Microsoft 365 A3 / A5** — A-tier bundles adding Windows + Intune + Defender + Entra equivalents
- **Minecraft Education** — classroom-scale Minecraft for curriculum
- **Microsoft School Data Sync (SDS)** — SIS-to-Entra roster automation
- **Microsoft 365 Apps for Education** / **for Education (Faculty)** — Office app licensing for student- and faculty-distributed devices

## Common license mix

- **Students:** free or heavily discounted (A1 free; A3 steeply discounted vs commercial E3)
- **Faculty / staff:** A3 or A5 — mirrors enterprise but at education pricing
- **District / campus IT:** A5 for full security + analytics stack

## Key products

- [[Microsoft Teams]] for Education — Assignments, Class Notebook, Reading Progress, Reflect
- [[SharePoint Online]] — class and course sites
- [[Microsoft Intune]] for Education — streamlined school-device MDM
- Microsoft School Data Sync — SIS integration (Clever, PowerSchool, Infinite Campus)
- Minecraft Education — curriculum-aligned classroom content

## Regulatory considerations

- **FERPA (US)** — student education records privacy; Microsoft signs FERPA addendum for qualified institutions
- **COPPA (US)** — under-13 user data protections
- **CIPA (US)** — federally-funded schools must filter internet access (E-rate)
- **GDPR (EU)** — student data residency
- **State student privacy laws** — many states (CA SB 1177, NY Ed Law 2-d, IL SOPPA) add requirements beyond FERPA

## Key concerns

- Copilot rollout in Education trails commercial — some Copilot features are disabled or gated for students under age thresholds. Verify scope before a student-wide rollout.
- SIS integration via School Data Sync is the first step in any tenant — rostering drives Team auto-provisioning and class membership.
- Shared student devices (Chromebook displacement, Surface Laptop SE) lean on [[Microsoft Intune]] for Education profiles; autopilot-style provisioning is the typical deployment model.
- Research / Higher Ed has distinct governance — faculty grants, sponsored projects, multi-tenant collaboration — often layered with Azure for research compute (Azure for Research credits).

## External links

- [Microsoft Education](https://www.microsoft.com/en-us/education)
- [Microsoft 365 Education service descriptions](https://learn.microsoft.com/en-us/microsoft-365/education/microsoft-365-education-service-descriptions)
- [School Data Sync](https://learn.microsoft.com/en-us/schooldatasync/)
