---
type: industry
aliases: [Health, Life Sciences, Pharma]
relevant-products:
  - "[[Microsoft Cloud for Healthcare]]"
  - "[[DAX Copilot]]"
  - "[[Microsoft Teams]]"
  - "[[Microsoft Purview Insider Risk Management]]"
  - "[[Sensitivity Labels]]"
  - "[[Customer Lockbox]]"
common-licenses:
  - "[[Microsoft 365 F3]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft Purview Suite]]"
tags: [industry, regulated, healthcare]
url: https://www.microsoft.com/en-us/industry/health
---

# Healthcare

> HIPAA-bound. Split workforce — clinicians (mobile, shift-based, shared device, EHR-centric) alongside administrative (standard information-worker profile). Life sciences adds research IP and GxP overlays.

## Industry-specific products

- [[Microsoft Cloud for Healthcare]] — patient-360 data model, care team collaboration, unified data with FHIR ingestion
- [[DAX Copilot]] (Nuance ambient clinical documentation) — real-time note generation from patient encounters
- [[Microsoft Teams]] EHR integration — Epic, Cerner; virtual-visit + ambient-clinical workflow
- [[Microsoft Purview Insider Risk Management]] — PHI exfiltration detection
- [[Sensitivity Labels]] + [[Customer Lockbox]] — PHI protection + Microsoft-engineer access controls

## Common license mix

- **Clinicians:** [[Microsoft 365 F3]] — shared-device mode on ruggedized devices + role-based EHR access. Email + Teams + SharePoint read, no full desktop Office.
- **Administrative / business:** [[Microsoft 365 E3]] or [[Microsoft 365 E5]]
- **Compliance / security:** [[Microsoft Purview Suite]] add-on — when E3 is the floor and full E5 isn't affordable
- **DAX Copilot** is priced separately per clinician (not per seat-license add-on); quote alongside the clinician M365 stack

## Regulatory considerations

- **HIPAA / HITECH** — BAA coverage for all in-scope services; verify on the Microsoft HIPAA BAA service list
- **21st Century Cures Act / ONC Interoperability** — patient data sharing via FHIR
- **GxP (life sciences)** — computer system validation for cloud-hosted regulated workloads; Microsoft publishes GxP qualification packages
- **GDPR** — EU patient data residency (EU Data Boundary)
- **State privacy laws** — e.g. Texas HB300 (beyond HIPAA)

## Key concerns

- PHI access via [[Microsoft 365 Copilot]] must honor existing EHR role-based access controls — Copilot will NOT enforce PHI segmentation on top of over-permissioned SharePoint libraries. Sensitivity-label PHI zones must exist before rollout.
- [[Customer Lockbox]] (E5) forces explicit tenant-admin approval before any Microsoft support engineer can access customer data — a common HIPAA-compliance requirement.
- Shared-device workflows (Teams, EHR tablet sign-in) require [[Microsoft Intune]] shared-device mode + Android Enterprise / iOS Supervised.
- DAX Copilot is a separate Nuance-descended product with its own clinician licensing — NOT part of [[Microsoft 365 Copilot]].

## External links

- [Microsoft Cloud for Healthcare](https://www.microsoft.com/en-us/industry/health)
- [Microsoft Cloud for Healthcare docs](https://learn.microsoft.com/en-us/industry/healthcare/)
- [HIPAA + Microsoft 365 compliance](https://learn.microsoft.com/en-us/compliance/regulatory/offering-hipaa-hitech)
- [DAX Copilot](https://www.microsoft.com/en-us/health-solutions/clinical-workflow/dax-copilot)
