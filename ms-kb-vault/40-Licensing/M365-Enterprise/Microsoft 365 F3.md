---
type: license
suite: M365
sku-family: Frontline
price-usd: 10.00
billing: per-user-per-month
seat-cap: unlimited
aliases: [M365 F3]
includes-products:
  - "[[Exchange Online]]"
  - "[[Microsoft Word|Word]]"
  - "[[Microsoft Excel|Excel]]"
  - "[[Microsoft PowerPoint|PowerPoint]]"
  - "[[Microsoft Outlook|Outlook]]"
  - "[[Microsoft Defender for Endpoint]]"
  - "[[Microsoft Intune]]"
  - "[[Microsoft Entra ID]]"
  - "[[Power Apps]]"
  - "[[Power Automate]]"
  - "[[Viva Connections]]"
includes-features:
  - "[[Microsoft Entra ID P1]]"
  - "[[Microsoft Intune Plan 1]]"
  - "[[Sensitivity Labels]]"
best-for-roles:
  - "[[Frontline Worker]]"
best-for-industries:
  - "[[Retail]]"
  - "[[Manufacturing]]"
  - "[[Healthcare]]"
compatible-addons:
  - "[[Microsoft 365 Copilot]]"
  - "[[Teams Phone]]"
  - "[[Teams Premium]]"
step-up:
  - "[[Microsoft 365 E3]]"
step-down:
  - "[[Microsoft 365 F1]]"
includes-licenses:
  - "[[Microsoft 365 F1]]"
tags: [license, m365, enterprise, frontline]
url: https://www.microsoft.com/en-us/microsoft-365/enterprise/frontline
---

# Microsoft 365 F3

> Full frontline SKU. F1 + 2 GB Exchange Kiosk mailbox + web/mobile Office + [[Microsoft Defender for Endpoint|Defender for Endpoint]] P1 (Frontline). The standard "deskless worker with email" tier.

**Price:** $10.00 /user/month (annual commitment) — raised from $8.00 on July 1, 2026 (+25%) per Microsoft's [2026 M365 Packaging & Pricing Updates](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates) (Feb 16, 2026 expansion of the Dec 4, 2025 announcement). The "no Teams" EU/EEA variant rose from $6.93 to $8.93 (+29%). Packaging added Copilot Chat enhancements (inbox + calendar awareness, Word/Excel/PowerPoint agents) and Copilot Chat Analytics. F3 carried one of the **largest percentage increases in the M365 SKU stack** — government variants take it phased over multiple years (>10% rule).
**Seat cap:** unlimited
**Channels:** CSP/NCE, MPSA, EA (+EAS), MCA-E, Web Direct (MOSA), OVOVS (legacy)
**Variants:** With Teams / No Teams (EU/EEA, Switzerland — $8.93 /user/month for No Teams; raised from $6.93 on July 1, 2026)
**Cross-agreement notes:**
- F3 users get sign-in rights for **5 smartphones + 5 tablets with screens ≤10.9" diagonal** for Office mobile apps. Same across all agreements.
- F3 Windows component: **no Windows Enterprise LTSC** rights, **no MDOP** install rights (modified vs the standard Win 11 Enterprise E3 use rights).
- Components: O365 F3 + EMS E3 (not E5) + Win 11 Enterprise E3.
- Academic frontline equivalent: [[Microsoft 365 A1]] (Device SL model, different from F3's User SL).

## VAR positioning

- **Step-up motion:** F3 → [[Microsoft 365 E3|E3]] when frontline workers start needing full desktop Office (Word/Excel/PowerPoint installed locally), a real mailbox (>2 GB), [[Power BI Pro]], or full [[Microsoft Defender for Endpoint|Defender for Endpoint]] P1 (information-worker SKU). The mid-tier conversation is "is this person actually frontline anymore?" — usage usually outgrows F3 before headcount does.
- **Common misconception:** customers think F3 = "F1 with email" — true, but the 2 GB mailbox is **kiosk-grade** (no archive, no Outlook desktop, web/mobile only). Likewise OneDrive is 2 GB, not 1 TB. Verify mailbox size, archive needs, and "do they install Outlook?" before quoting F3 — a single misfit user breaks the deployment.
- **Competitive vs Google Workspace Business Starter** ($7/user/month): Workspace Starter has 30 GB mailbox per user (much larger than F3's 2 GB) and is cheaper, but ships **no MDM, no SSO/Conditional Access enforcement, no endpoint EDR**. To match F3's identity + management + endpoint baseline you'd add a third-party MDM (Hexnode, Jamf, Kandji) at $3–5/seat — total $10–12. F3's win is the bundled stack, not the Office tier.
- **Frontline-specific add-ons:** [[Teams Phone]] with Frontline calling plans is the most common upsell; [[Microsoft 365 Copilot]] adoption on F3 is limited today (no desktop Office to surface in) — set expectations carefully if customers ask.

## Step-up paths

- ⬇ [[Microsoft 365 F1]] — drops Exchange mailbox and Office, keeps identity + Teams + intranet read
- ⬆ [[Microsoft 365 E3]] — full information-worker SKU (desktop Office + 100 GB mailbox + 1 TB OneDrive + [[Microsoft Defender for Endpoint|Defender for Endpoint]] P1 information-worker rights)

## Compatible add-ons

- 🎫 [[Microsoft 365 Copilot]] — usable but limited surface area on frontline devices
- 🎫 [[Teams Phone]] (with Frontline calling plans) — common in retail/contact-center deployments
- 🎫 [[Teams Premium]] — webinars, meeting templates for frontline training/town-halls

## Includes (licenses)

- [[Microsoft 365 F1]] — full superset; everything in F1 is bundled (Microsoft Teams, SharePoint Online read, OneDrive 2 GB, Microsoft Stream, Viva Engage)

## Includes (products)

- [[Exchange Online]] (Kiosk plan — 2 GB mailbox, web/mobile only, no archive)
- Web + mobile [[Microsoft Word|Word]] / [[Microsoft Excel|Excel]] / [[Microsoft PowerPoint|PowerPoint]] / [[Microsoft Outlook|Outlook]] (no desktop install rights)
- [[Microsoft Defender for Endpoint]] (Plan 1 — Frontline use rights, shared/kiosk devices)
- [[Microsoft Intune]] (Plan 1 — frontline use rights, optimized for shared/kiosk devices)
- [[Microsoft Entra ID]] (P1 tier — Frontline use rights)
- [[Power Apps]] / [[Power Automate]] for F3 (frontline limited use)
- [[Viva Connections]]

## Includes (key features)

- [[Microsoft Entra ID P1]] — [[Conditional Access]], [[Multi-Factor Authentication]], [[Single Sign-On]] (Frontline use rights)
- [[Microsoft Intune Plan 1]] — [[Mobile Device Management]] / [[Mobile Application Management]], shared device sign-in, [[App Protection Policies]]
- [[Sensitivity Labels]] (consume only — no creation)
- 2 GB Exchange Kiosk mailbox / 2 GB OneDrive quota (hard limits — verify usage profile before quoting)
- Copilot Chat enhancements (inbox + calendar awareness, Word/Excel/PowerPoint agents) + Copilot Chat Analytics (rollout June–August 2026; confirm tenant availability)

## Best for

- Roles: [[Frontline Worker]] needing email + light Office consumption
- Industries: [[Retail]] (store associates, managers), [[Manufacturing]] (line workers, supervisors), [[Healthcare]] (nurses, technicians at shared stations)
- Org pattern: deskless workforce on shared devices with email but no document-creation workload

## External links

- [Microsoft 365 service descriptions (Microsoft Learn)](https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-service-descriptions-technet-library)
- [M365 Frontline plan comparison (m365maps.com)](https://m365maps.com/Microsoft%20365%20Frontline.htm)
- [Microsoft 365 Frontline product page](https://www.microsoft.com/en-us/microsoft-365/enterprise/frontline)
