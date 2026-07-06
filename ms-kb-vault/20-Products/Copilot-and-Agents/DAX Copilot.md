---
type: product
suite: Copilot
category: ai-healthcare
pillars: [Copilot]
deployment-model: [cloud]
aliases: [Dragon Ambient eXperience, DAX, Dragon Copilot, Nuance DAX]
best-for-industries:
  - "[[Healthcare]]"
tags: [product, copilot, healthcare, clinical, vertical]
url: https://www.microsoft.com/en-us/health-solutions/clinical-workflow/dragon-copilot
---

# DAX Copilot

> Healthcare-specific **ambient clinical documentation** Copilot. Records doctor-patient conversations in the exam room, auto-generates structured clinical notes (SOAP, HPI, ROS, A&P), and drops them into the EHR. Deeply integrated with Epic, Cerner/Oracle Health, MEDITECH, and athenahealth. **Microsoft has fully rebranded the product as "Dragon Copilot"** — the legacy nuance.com URL now 301-redirects to the Microsoft Health Solutions Dragon Copilot page. Vault keeps the file under "DAX Copilot" to preserve wikilink stability; the canonical customer-facing name is **Dragon Copilot**.

## What it is

- **Origin:** Dragon Ambient eXperience (DAX), originally from Nuance. Microsoft acquired Nuance in 2022 for ~$19.7B, rolled DAX into the Copilot brand, then unified DAX + Dragon Medical One under the **Dragon Copilot** name.
- **Function:** Ambient AI scribe. Physician sets phone / room mic, has natural multi-party multilingual conversation with patient, Dragon Copilot transcribes and structures the encounter into a clinical note. Microsoft does not pin a specific underlying model in customer-facing docs.
- **Outputs:** SOAP notes, HPI/ROS/A&P sections, referral letters, after-visit summaries, encounter summaries, evidence summaries, coding suggestions.
- **Role-specific implementations:** physicians, nurses, and radiologists with tailored workflows for each specialty (37+ medical specialties).
- **EHR integration:** Epic (deepest — fully embedded in Epic workflow), Cerner / Oracle Health, MEDITECH, athenahealth.
- **HIPAA-eligible** — distinct BAA, US/Canada healthcare compliance.

## Cost model

- **Not a per-user consumer SKU.** Priced per clinician per month, enterprise-quoted via Microsoft healthcare-specialized partners and resellers — not Web Direct.
- **No public price** is published on the Dragon Copilot Microsoft Health Solutions page; the per-user Microsoft Marketplace listing requires partner-portal authentication.
- **Historically-cited baseline** (pre-rebrand): ~$600/clinician/month (~$7,200/user/year, one-year SaaS), with reseller pricing in the **$369–$830+/clinician/month** range depending on volume, term length, and bundle. Setup fees historically $650 one-time first user / $250 per additional user.
- **At quote time, treat all of these figures as stale and confirm with the Microsoft healthcare partner channel** — pricing shifted with the Dragon Copilot rebrand and is not publicly verifiable as of April 2026.

## Not the same as

| Product | What it does | Who it's for |
|---|---|---|
| **DAX Copilot** (this note) | Ambient scribe — transcribes exam-room conversations into clinical notes | Physicians / clinicians actively seeing patients |
| **Dragon Medical One** | Dictation software — physician speaks, text appears. Not ambient, not conversational. | Physicians who prefer explicit dictation |
| **[[Microsoft 365 Copilot]]** | General productivity Copilot for Word, Excel, Outlook, Teams | Healthcare administrators, operations, back-office |
| **[[Microsoft Cloud for Healthcare]]** | Industry-vertical Microsoft cloud umbrella (D365, Fabric, Azure Health Data Services) | Healthcare IT / data platform teams |

## Where it surfaces

- Mobile app (iOS) that physicians carry into the exam room
- Desktop web app
- Embedded inside Epic's Hyperspace (Haiku mobile), Cerner PowerChart, Meditech Expanse
- Post-visit review UI for the clinician to edit the generated note before signing

## VAR positioning

- **Adoption is meaningful — not fringe.** 600+ health systems including Mass General Brigham, Mount Sinai, Vanderbilt, HCA, and Providence have adopted DAX Copilot (per Microsoft's 2026 healthcare brief). This isn't a demo product; it's a live enterprise healthcare deployment target.
- **ROI story is physician burnout / time-in-EHR, not cost savings.** DAX typically extends a physician's capacity by 1-3 patients per day and cuts "pajama time" (after-hours charting) by 30-50%. The pitch is hiring-adjacent — "keep the physicians you have" — not "reduce staff."
- **Competitive vs Abridge, Nabla, Suki, Augmedix:** DAX wins on Epic depth and Microsoft security/compliance posture; competitors often undercut on price ($200-400/clinician/month range) and win speed-to-deploy. Largest displacement risk is where Epic depth isn't critical.
- **The Dragon Copilot rebrand matters.** Microsoft is unifying DAX + Dragon Medical One + Dragon for doc creation under "Dragon Copilot." When a customer says "Dragon Copilot," confirm whether they mean the ambient scribe (former DAX), the dictation tool (former DMO), or the unified brand.
- **Pair with [[Microsoft 365 Copilot]] for non-clinical staff.** A health system standardizing on DAX for clinicians commonly standardizes on M365 Copilot ($30) for administrators, revenue-cycle, and ops — the two stories reinforce each other in procurement.

## Prerequisites

- Azure tenant with HIPAA-eligible BAA
- EHR integration licensed separately (Epic Care Everywhere, Cerner SMART on FHIR, etc.)
- Physician device with microphone (iOS iPhone primarily; dedicated room mics in ambient-room deployments)

## External links

- [Microsoft Dragon Copilot (Microsoft Health Solutions)](https://www.microsoft.com/en-us/health-solutions/clinical-workflow/dragon-copilot)
- [DAX Copilot per-user on Microsoft Marketplace](https://marketplace.microsoft.com/en-us/product/saas/nuance_gskaff.dax_copilot_per_user)
- [DAX Copilot 2024 capabilities update (Microsoft Industry Blog)](https://www.microsoft.com/en-us/industry/blog/healthcare/2024/08/08/dax-copilot-new-customization-options-and-ai-capabilities-for-even-greater-productivity/)
- [Microsoft Cloud for Healthcare](https://www.microsoft.com/en-us/industry/health)
