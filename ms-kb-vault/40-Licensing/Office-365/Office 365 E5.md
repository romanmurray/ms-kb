---
type: license
suite: M365
sku-family: Office 365
price-usd: 41.00
billing: per-user-per-month
seat-cap: unlimited
aliases: [O365 E5]
includes-products:
  - "[[Microsoft Defender for Office 365]]"
  - "[[Microsoft Purview Insider Risk Management]]"
  - "[[Microsoft Purview Communication Compliance]]"
  - "[[Microsoft Purview eDiscovery]]"
  - "[[Microsoft Purview Audit]]"
  - "[[Microsoft Purview Data Loss Prevention]]"
includes-features:
  - "[[Auto-labeling]]"
  - "[[Customer Lockbox]]"
  - "[[Premium Encryption with Customer Key]]"
  - "[[Privileged Access Management]]"
  - "[[Threat Explorer]]"
  - "[[Attack Simulation Training]]"
  - "[[Automated Investigation and Response]]"
compatible-addons:
  - "[[Enterprise Mobility + Security E5]]"
  - "[[Microsoft 365 Copilot]]"
  - "[[Teams Premium]]"
  - "[[Teams Phone]]"
step-up:
  - "[[Microsoft 365 E5]]"
step-down:
  - "[[Office 365 E3]]"
includes-licenses:
  - "[[Office 365 E3]]"
  - "[[Microsoft Defender for Office 365 Plan 2]]"
  - "[[Power BI Pro]]"
  - "[[Teams Phone]]"
tags: [license, office365, enterprise, security, compliance]
url: https://www.microsoft.com/en-us/microsoft-365/enterprise/office-365-e5
---

# Office 365 E5

> Top Office 365 SKU. O365 E3 + [[Microsoft Defender for Office 365|Defender for O365]] P2 + [[Power BI Pro]] + [[Teams Phone]] + advanced [[Microsoft Purview|Purview]] compliance. **Office-only ceiling — no EMS, no Windows, no [[Microsoft Defender for Endpoint|endpoint protection]].**

**Price:** $41.00 /user/month (annual commitment) — raised from $38.00 on July 1, 2026 (+8%) per Microsoft's [2026 M365 Packaging & Pricing Updates](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates) (Feb 16, 2026 expansion of the Dec 4, 2025 announcement). The "no Teams" EU/EEA variant rose from $29.45 to $32.45 (+10%). Packaging added Copilot Chat enhancements (inbox + calendar awareness, Word/Excel/PowerPoint agents) and Copilot Chat Analytics (July 2026).
**Seat cap:** unlimited
**Channels:** CSP/NCE, MPSA (USGCC tagged), EA (+EAS, SCE), MCA-E, Web Direct (MOSA). **Not carried in OVOVS Availability** — Open Value covers Office 365 E1 and E3 only, not E5. Special EA variants: "Office 365 E5 with calling minutes (User SL)" (USGCC-tagged) and "Office 365 E5 EEA (no Teams)".
**Variants:** With Teams / No Teams (EU/EEA, Switzerland); E5 with calling minutes (USGCC, EA only)
**Cross-agreement notes:**
- **No Office Servers Extended Use Rights** for Office 365 E5 — that benefit is reserved for [[Microsoft 365 E5]] users under EA/EAS/MPSA/OVOVS (excluded from MCA). Customers who need Exchange Server / SharePoint Server install rights must license M365 E5, not O365 E5.
- **No Office Pro Plus install rights** for Office 365 E5 — those SA-transition rights are M365 E3/E5 specific.
- **Not in OVOVS** — customers on legacy Open Value programs cannot acquire O365 E5 via that vehicle. Move them to MPSA, EA, or CSP/NCE.
- **Academic equivalent in EES**: [[Microsoft 365 A5]] / Office 365 A5 (Education Platform Product).
- License Prerequisites table is identical across MCA, EAEASSCE, MPSA — same add-on prereqs apply regardless of agreement.

## VAR positioning

- **Step-up motion (almost always the right answer):** O365 E5 → [[Microsoft 365 E5]] adds [[Enterprise Mobility + Security E5|EMS E5]] ([[Microsoft Defender for Endpoint|Defender for Endpoint]] P2 + [[Microsoft Defender for Identity]] + [[Microsoft Defender for Cloud Apps]] + [[Microsoft Entra ID P2|Entra ID P2]] + [[Microsoft Intune Plan 1|Intune]]) plus [[Windows 11 Enterprise]] E5. M365 E5 is $60 vs O365 E5 standalone $41 — only $19 more for the entire EMS + Windows stack. The TCO of stitching separately (~$72 — see below) is **far higher** than M365 E5.
- **Common misconception:** customers hear "E5" and assume "complete Microsoft security and compliance" — true for **Office surfaces** ([[Exchange Online|Exchange]], [[SharePoint Online|SharePoint]], [[Microsoft Teams|Teams]]) but missing [[Endpoint DLP]], [[Microsoft Defender for Endpoint|endpoint EDR]], [[Conditional Access]] (no [[Microsoft Entra ID]] P1!), [[Privileged Identity Management|PIM]], and full [[Microsoft Defender XDR|Defender XDR]] correlation. The "full stack" answer is M365 E5, not O365 E5.
- **Competitive vs stitching:** M365 E5 ($60) vs (O365 E5 $41 + [[Enterprise Mobility + Security E5|EMS E5]] $18 + [[Windows 11 Enterprise E5]] $12.81) = ~$72. M365 E5 wins by ~$12, plus consolidated billing. The stitched path makes sense **only** when the customer has a perpetual Windows VL agreement that can't be unwound.
- **Where O365 E5 standalone is right:** mid-migration enterprises with locked-in EMS or Windows agreements, regulated organizations needing premium [[Microsoft Purview eDiscovery|eDiscovery]] / [[Microsoft Purview Insider Risk Management|Insider Risk]] without endpoint device-management coupling, Mac-heavy shops with separate identity stacks.

## Step-up paths

- ⬇ [[Office 365 E3]]
- ⬆ [[Microsoft 365 E5]] — adds [[Enterprise Mobility + Security E5|EMS E5]] + [[Windows 11 Enterprise]] + [[Microsoft Defender for Endpoint|Defender for Endpoint]] P2 + [[Endpoint DLP]] (the recommended landing zone)

## Compatible add-ons

- 🎫 [[Enterprise Mobility + Security E5]] — but at this point you've crossed the M365 E5 break-even; model the bundle
- 🎫 [[Microsoft 365 Copilot]] — eligible (Office surfaces present)
- 🎫 [[Teams Premium]]
- 🎫 Calling Plans — pair with included [[Teams Phone]]

## Includes (licenses)

- [[Office 365 E3]] — full superset; everything in O365 E3 is bundled (Exchange Online 100 GB, Teams, SharePoint, OneDrive, desktop + web Office, basic IRM / DLP)
- [[Microsoft Defender for Office 365 Plan 2]] — also separately quotable as a $5 add-on
- [[Power BI Pro]] (per-user analytics + sharing) — also separately quotable as a standalone license
- [[Teams Phone]] (no Calling Plan — bring your own carrier or attach a plan) — also separately quotable as a standalone license

## Includes (products)

- [[Microsoft Defender for Office 365]] Plan 2 — [[Safe Links]], [[Safe Attachments]], [[Threat Explorer]], [[Attack Simulation Training]], [[Automated Investigation and Response]]
- [[Microsoft Purview Insider Risk Management]]
- [[Microsoft Purview Communication Compliance]]
- [[Microsoft Purview eDiscovery]] (Premium — case management, hold management, predictive coding)
- [[Microsoft Purview Audit]] (Premium — extended retention, high-bandwidth API, intelligent insights)
- [[Microsoft Purview Data Loss Prevention]] (Exchange + SharePoint + OneDrive + Teams chat — **no [[Endpoint DLP]]**, that's M365 E5 only)

## Includes (key features)

- [[Auto-labeling]] (server-side automatic [[Sensitivity Labels|sensitivity labels]])
- [[Customer Lockbox]] (Microsoft engineer access approval)
- [[Premium Encryption with Customer Key]]
- [[Privileged Access Management]] (M365 PAM — task-level just-in-time access)
- [[Threat Explorer]] / [[Attack Simulation Training]] / [[Automated Investigation and Response]]
- Copilot Chat enhancements (inbox + calendar awareness, Word/Excel/PowerPoint agents) + Copilot Chat Analytics (rollout June–August 2026; confirm tenant availability)
- **Not included:** Microsoft Entra ID P1 or P2, Microsoft Intune, Windows 11 Enterprise, Microsoft Defender for Endpoint, Endpoint DLP

## Best for

- Enterprises with separate [[Windows 11 Enterprise]] / [[Enterprise Mobility + Security E5|EMS]] licensing (perpetual or VL commitments)
- Compliance-driven seats (legal, finance) where Insider Risk + Premium eDiscovery matter more than endpoint security
- Mid-migration toward [[Microsoft 365 E5]]

## External links

- [Microsoft 365 service descriptions (Microsoft Learn)](https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-service-descriptions-technet-library)
- [Office 365 Enterprise plan comparison (m365maps.com)](https://m365maps.com/Office%20365%20Enterprise.htm)
- [Office 365 E5 product page](https://www.microsoft.com/en-us/microsoft-365/enterprise/office-365-e5)
