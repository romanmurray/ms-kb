---
type: license
suite: M365
sku-family: Office 365
price-usd: 10.00
billing: per-user-per-month
seat-cap: unlimited
aliases: [O365 E1]
includes-products:
  - "[[Exchange Online]]"
  - "[[Microsoft Teams]]"
  - "[[SharePoint Online]]"
  - "[[OneDrive for Business]]"
  - "[[Microsoft Word|Word]]"
  - "[[Microsoft Excel|Excel]]"
  - "[[Microsoft PowerPoint|PowerPoint]]"
  - "[[Microsoft Outlook|Outlook]]"
  - "[[Microsoft OneNote|OneNote]]"
  - "[[Microsoft Loop]]"
  - "[[Microsoft Forms]]"
  - "[[Microsoft Lists]]"
  - "[[Microsoft Planner]]"
  - "[[Microsoft Stream]]"
  - "[[Microsoft Clipchamp]]"
includes-features:
  - "[[Exchange Online Plan 1]]"
  - "[[SharePoint Online Plan 1]]"
  - "[[OneDrive for Business Plan 1]]"
compatible-addons:
  - "[[Microsoft Defender for Office 365 Plan 1]]"
  - "[[Microsoft Defender for Office 365 Plan 2]]"
  - "[[Teams Phone]]"
  - "[[Teams Premium]]"
  - "[[Power BI Pro]]"
  - "[[Microsoft 365 Copilot]]"
step-up:
  - "[[Office 365 E3]]"
  - "[[Microsoft 365 E3]]"
tags: [license, office365, enterprise]
url: https://www.microsoft.com/en-us/microsoft-365/enterprise/office-365-e1
---

# Office 365 E1

> Cloud-only Office: [[Exchange Online]] (50 GB), [[Microsoft Teams|Teams]], [[SharePoint Online|SharePoint]], web/mobile Office. **No desktop apps, no information protection, no security stack.**

**Price:** $10.00 /user/month (annual commitment) — **held flat in the July 1, 2026 round** per Microsoft's [2026 M365 Packaging & Pricing Updates](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates). O365 E1 was one of a small number of SKUs that didn't move (alongside Business Premium, Defender Suite, and Purview Suite) while most M365 / O365 / Business / Frontline / Apps / Windows / EMS / Entra ID SKUs rose. Packaging added (July 2026): **URL time-of-click protection** (Safe Links subset — narrower than full MDO P1, no Office-apps coverage / no Teams toggle / no per-policy scoping) plus Copilot Chat enhancements and Copilot Chat Analytics.
**Seat cap:** unlimited
**Channels:** CSP/NCE, MPSA (USGCC tagged), EA (+EAS, SCE), MCA-E, Web Direct (MOSA), OVOVS (legacy Open Value — Open Minimum, Non-Organization Wide). The "Office 365 E1 and E3 (User SL)" notation is shared across agreements: same SL, plan assigned per user.
**Variants:** With Teams / No Teams (EU/EEA, Switzerland)
**Cross-agreement notes:**
- **No Office Servers Extended Use Rights** for Office 365 E1 — that benefit is reserved for [[Microsoft 365 E3]]/[[Microsoft 365 E5|E5]] users under EA/EAS/MPSA/OVOVS (and is excluded from MCA in any case).
- **No Office Pro Plus install rights** under any agreement — those SA-transition rights are M365 E3/E5 specific.
- **Academic equivalent in EES**: [[Microsoft 365 A1]] / Office 365 A1 (Student Offering) — schools buy A1 instead.
- License Prerequisites table is identical across MCA, EAEASSCE, MPSA, OVOVS — same add-on prereqs apply regardless of agreement.

## VAR positioning

- **Step-up motion:** O365 E1 → [[Office 365 E3]] adds desktop Office + basic IRM/DLP; O365 E1 → [[Microsoft 365 E3]] adds [[Enterprise Mobility + Security E3|EMS E3]] + [[Windows 11 Enterprise]] + [[Microsoft Defender for Endpoint|Defender for Endpoint]] P1. **M365 E3 is the better long-term landing zone** — once a customer needs information protection, conditional access enforcement, or device management, the à-la-carte path becomes more expensive than M365 E3 outright.
- **Common misconception:** customers conflate E1 with "E3 minus advanced features" — it's actually "E3 minus desktop Office AND minus information protection AND minus advanced eDiscovery." Audit how many users genuinely never open Outlook desktop or Excel desktop before recommending E1 — most "knowledge workers" think they're web-only until you ask.
- **Competitive vs Google Workspace Business Standard** ($14/user/month, 2 TB pooled): Workspace Standard is web-native and includes 2 TB pooled storage. E1 at $10 is cheaper and includes 1 TB OneDrive + 50 GB Exchange. The decision lever is **file-format fidelity** — if the org runs on Excel macros, complex PowerPoint, or Outlook-managed calendars/shared mailboxes, E1 is the cheap-Office answer. If file fidelity isn't load-bearing, Workspace's storage and collab UX wins.
- **Compatible add-on play:** [[Microsoft Defender for Office 365 Plan 1|Defender for O365 P1]] ($2/user/month) is a high-value attach for E1 customers — full [[Safe Links]] (beyond the URL time-of-click subset E1 gained in July 2026) + Safe Attachments + anti-phishing, without forcing a step-up.

## Step-up paths

- ⬆ [[Office 365 E3]] — adds desktop Office + [[Microsoft Purview Information Protection|Information Protection]] + basic [[Microsoft Purview eDiscovery|eDiscovery]]
- ⬆ [[Microsoft 365 E3]] — adds [[Enterprise Mobility + Security E3|EMS E3]] + [[Windows 11 Enterprise]] + [[Microsoft Defender for Endpoint|Defender for Endpoint]] P1

## Compatible add-ons

- 🎫 [[Microsoft Defender for Office 365 Plan 1]] — Safe Links + Safe Attachments
- 🎫 [[Microsoft Defender for Office 365 Plan 2]] — adds Threat Explorer + Attack Simulation Training
- 🎫 [[Teams Phone]] (with Calling Plan)
- 🎫 [[Teams Premium]]
- 🎫 [[Power BI Pro]]
- 🎫 [[Microsoft 365 Copilot]] — eligible but limited surface (no desktop Office to surface in; mostly Teams + Outlook web)

## Includes (products)

- [[Exchange Online]] (50 GB mailbox)
- [[Microsoft Teams]]
- [[SharePoint Online]]
- [[OneDrive for Business]] (1 TB)
- Web + mobile [[Microsoft Word|Word]] / [[Microsoft Excel|Excel]] / [[Microsoft PowerPoint|PowerPoint]] / [[Microsoft Outlook|Outlook]] / [[Microsoft OneNote|OneNote]] (no desktop install rights)
- [[Microsoft Loop]] / [[Microsoft Forms]] / [[Microsoft Lists]] / [[Microsoft Planner]] / [[Microsoft Stream]] / [[Microsoft Clipchamp]]

## Includes (key features)

- [[Exchange Online Plan 1]] (50 GB mailbox, no archive, no DLP)
- [[SharePoint Online Plan 1]] (1 TB tenant + 10 GB/licensed-user pool)
- [[OneDrive for Business Plan 1]] (1 TB per user)
- Web/mobile Office only — **no desktop install rights**
- URL time-of-click protection (Safe Links subset — added July 2026)
- Copilot Chat enhancements (inbox + calendar awareness, Word/Excel/PowerPoint agents) + Copilot Chat Analytics (rollout June–August 2026; confirm tenant availability)
- No Microsoft Purview Information Protection, no Microsoft Purview DLP, no Conditional Access (Conditional Access requires Microsoft Entra ID P1, which is **not** included in O365 E1)

## Best for

- Org size: enterprises with existing perpetual Office desktop licensing or BYOD-only workforce
- Use case: kiosk-grade enterprise users who only need email + Teams + web Office

## External links

- [Microsoft 365 service descriptions (Microsoft Learn)](https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-service-descriptions-technet-library)
- [Office 365 Enterprise plan comparison (m365maps.com)](https://m365maps.com/Office%20365%20Enterprise.htm)
- [Office 365 E1 product page](https://www.microsoft.com/en-us/microsoft-365/enterprise/office-365-e1)
