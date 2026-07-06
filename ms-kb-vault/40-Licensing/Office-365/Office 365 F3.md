---
type: license
suite: M365
sku-family: Office 365 Frontline
price-usd: 4.00
billing: per-user-per-month
seat-cap: unlimited
aliases: [O365 F3]
includes-products:
  - "[[Exchange Online]]"
  - "[[Microsoft Teams]]"
  - "[[SharePoint Online]]"
  - "[[OneDrive for Business]]"
  - "[[Microsoft Word|Word]]"
  - "[[Microsoft Excel|Excel]]"
  - "[[Microsoft PowerPoint|PowerPoint]]"
  - "[[Microsoft Outlook|Outlook]]"
  - "[[Microsoft Stream]]"
  - "[[Microsoft Forms]]"
compatible-addons:
  - "[[Microsoft Defender for Office 365 Plan 1]]"
  - "[[Teams Phone]]"
step-up:
  - "[[Microsoft 365 F3]]"
tags: [license, office365, frontline]
url: https://www.microsoft.com/en-us/microsoft-365/enterprise/frontline
---

# Office 365 F3

> Frontline cloud productivity **without identity, without device management, without endpoint protection**. Pairs with [[Enterprise Mobility + Security E3|EMS]] for a full F-tier — or just buy [[Microsoft 365 F3]] and skip the stitching.

**Price:** $4.00 /user/month (annual commitment) — **price unchanged on July 1, 2026.** Office 365 F-tier standalone SKUs are not in Microsoft's [2026 M365 Packaging & Pricing Updates](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates); the frontline price increase in that round applies to **Microsoft 365 F1 ($2.25 → $3.00)** and **Microsoft 365 F3 ($8.00 → $10.00)** — not Office 365 F1/F3. Verify at quote time before extrapolating.
**Seat cap:** unlimited
**Channels:** CSP/NCE, Web Direct (MCA-E). **Not carried in MPSA, EA/EAS/SCE, OVOVS, or EES Availability** — Office 365 F3 is a CSP/Web-Direct-only SKU. (Frontline SKU references in volume agreements' prerequisite tables are cross-customer references for buyers who already hold F3 via CSP.)
**Variants:** With Teams / No Teams (EU/EEA, Switzerland); EEA (no Teams) variant tagged separately in MCA Availability
**Cross-agreement notes:**
- **Frontline Worker License eligibility** (per MCA general terms): may only be assigned to users whose primary work device has a single screen smaller than 10.9" diagonal, OR who share their primary work device with other Frontline-Worker-licensed users across shifts. Misassigned F3 users are out of compliance.
- **No Office Servers Extended Use Rights**, no Office Pro Plus install rights — those benefits are M365 E3/E5 (Enterprise) only, never frontline.
- **Academic equivalent in EES**: schools use [[Microsoft 365 A1]] (Student Offering) for kiosk-style frontline-equivalent — there is no Office 365 academic frontline SKU.
- **Step-up to [[Microsoft 365 F3]]** (also CSP/Web-Direct + EAEASSCE; M365 F3 has wider channel availability than O365 F3).

## VAR positioning

- **Step-up motion (almost universal):** O365 F3 → [[Microsoft 365 F3]] adds [[Microsoft Entra ID]] P1 (Frontline) + [[Microsoft Intune]] Plan 1 (Frontline) + [[Microsoft Defender for Endpoint|Defender for Endpoint]] P1 (Frontline) for **$4 more per user**. There is essentially no good standalone-O365-F3 story for a real frontline rollout — without identity + MDM you can't enforce [[Conditional Access]], wipe a lost device, or push apps to a shared tablet. M365 F3 should be the default quote.
- **Common misconception:** customers see "$4 frontline Office" and think "great, lowest-cost productivity SKU." True until they realize **shared kiosk devices** (the actual frontline scenario) need MDM enrollment, Conditional Access, and endpoint protection — none of which are in O365 F3. Buying O365 F3 then adding a third-party MDM costs more and integrates worse than M365 F3.
- **Competitive vs Google Workspace Business Starter** ($7/user/month) + separate MDM: Workspace Starter has a 30 GB mailbox per user (vs O365 F3's 2 GB) and no MDM. Adding a third-party MDM (Hexnode, ManageEngine, Jamf for iOS) costs $3–5/seat — total $10–12/user. For a genuine frontline scenario M365 F3 ($8) is cheaper *and* tightly integrated. O365 F3 alone loses to either Google or M365 F3 in nearly every scenario.
- **When O365 F3 standalone is right:** customers with an existing enterprise MDM platform (Workspace ONE, Mosyle) who only need to add Microsoft productivity, or organizations with a strict "no Microsoft device management" policy. Both are rare.

## Step-up paths

- ⬆ [[Microsoft 365 F3]] — adds [[Microsoft Entra ID]] P1 (Frontline) + [[Microsoft Intune]] Plan 1 (Frontline) + [[Microsoft Defender for Endpoint|Defender for Endpoint]] P1 (Frontline) + [[Power Apps]] / [[Power Automate]] for F3 + [[Viva Connections]] (the recommended landing zone)

## Compatible add-ons

- 🎫 [[Microsoft Defender for Office 365 Plan 1]] — Safe Links + Safe Attachments for the Kiosk mailbox
- 🎫 [[Teams Phone]] (with Frontline Calling Plan) — common in retail / contact-center scenarios

## Includes (products)

- [[Exchange Online]] (Kiosk plan — 2 GB mailbox, web/mobile only, no archive, no Outlook desktop)
- [[Microsoft Teams]]
- [[SharePoint Online]] (read-only access to intranet content; no full site authoring)
- [[OneDrive for Business]] (2 GB quota — frontline tier)
- Web + mobile [[Microsoft Word|Word]] / [[Microsoft Excel|Excel]] / [[Microsoft PowerPoint|PowerPoint]] / [[Microsoft Outlook|Outlook]] (no desktop install rights)
- [[Microsoft Stream]] (consumption)
- [[Microsoft Forms]]

## Includes (key features)

- 2 GB Exchange Kiosk mailbox / 2 GB OneDrive quota (hard limits — verify usage profile)
- **Not included:** Microsoft Entra ID P1 (so **no Conditional Access**), Microsoft Intune (so **no MDM / MAM**), Microsoft Defender for Endpoint (so **no endpoint EDR**), Sensitivity Labels creation rights, Power Apps / Power Automate use rights

## Best for

- Frontline workers when identity / MDM is licensed separately via a non-Microsoft EMM
- Productivity-only seats on managed-elsewhere shared devices
- Niche scenarios — the default frontline quote should be [[Microsoft 365 F3]]

## External links

- [Microsoft 365 service descriptions (Microsoft Learn)](https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-service-descriptions-technet-library)
- [M365 Frontline plan comparison (m365maps.com)](https://m365maps.com/Microsoft%20365%20Frontline.htm)
- [Microsoft 365 Frontline product page](https://www.microsoft.com/en-us/microsoft-365/enterprise/frontline)
