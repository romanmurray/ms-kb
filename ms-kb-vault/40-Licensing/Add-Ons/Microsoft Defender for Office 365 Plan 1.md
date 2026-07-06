---
type: license
suite: Security
sku-family: MDO
price-usd: 2.00
billing: per-user-per-month
aliases: [MDO P1, Defender for Office 365 Plan 1]
prerequisites:
  - "[[Office 365 E1]]"
  - "[[Office 365 E3]]"
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 Business Standard]]"
  - "[[Exchange Online Plan 1]]"
  - "[[Exchange Online Plan 2]]"
includes-features:
  - "[[Safe Links]]"
  - "[[Safe Attachments]]"
  - "[[Anti-phishing]]"
  - "[[Real-time detections]]"
compatible-addons:
  - "[[Microsoft Defender Suite]]"
step-up:
  - "[[Microsoft Defender for Office 365 Plan 2]]"
tags: [license, addon, defender, email]
url: https://learn.microsoft.com/en-us/defender-office-365/mdo-about
---

# Microsoft Defender for Office 365 Plan 1

> The cheapest meaningful security add-on in the M365 stack. [[Safe Links]] + [[Safe Attachments]] + [[Anti-phishing|Anti-phishing protection]] + [[Real-time detections]] for $2/user/month. Bundled in [[Microsoft 365 Business Premium]] and — since July 2026 — [[Microsoft 365 E3]] / [[Office 365 E3]] and up; the standalone attach now targets E1 / Business Basic / Business Standard / Exchange-standalone customers.

**Price:** $2.00 /user/month — standalone price unchanged, but the **SKU was bundled into [[Microsoft 365 E3]] and [[Office 365 E3]] on July 1, 2026** (per Microsoft's Dec 4, 2025 packaging announcement; [[Microsoft 365 Business Premium]] already included it). The standalone $2 add-on now only matters for customers on [[Office 365 E1]] / [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard]] or Exchange-standalone SKUs. URL time-of-click checks (a Safe Links subset) were also added to E1 / Business Basic / Business Standard at no additional cost — narrower than P1; customers needing full Safe Links / Safe Attachments still attach P1.
**Prerequisites (any one of):**
- Any [[Exchange Online]] plan ([[Exchange Online Plan 1]] / [[Exchange Online Plan 2]])
- [[Office 365 E1]] / [[Office 365 E3]]
- [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard]]

**Channels:** CSP/NCE, MPSA (USGCC), EA (+EAS, SCE), MCA-E, OVOVS, Web Direct.
**Cross-agreement notes:**
- Tagged **Additional Product, USGCC** in EAEASSCE; **USGCC** in MPSA; **Non-Organization Wide in Open Value** in OVOVS.
- **Frontline variant** (separate SKU): **Microsoft Defender for Office 365 F1 (User SL)** — bundled in [[Microsoft 365 F1]]; available standalone for [[Office 365 F3]] / Exchange Online Kiosk customers.
- Prerequisite scope per all four channels: any [[Microsoft 365]] / [[Office 365]] / [[Exchange Online]] / [[SharePoint Online]] / [[OneDrive]] license — broadest base of any Defender add-on.

## VAR positioning

- **Step-up motion:** MDO P1 → [[Microsoft Defender for Office 365 Plan 2|MDO P2]] ($5) for any customer doing post-incident investigation, simulating phishing campaigns, or running an active SOC. P1 protects; P2 investigates. Most SMB customers stay on P1; enterprises with security teams move to P2.
- **Common misconception:** customers on [[Office 365 E1]] / [[Microsoft 365 Business Basic]] often assume "anti-phishing is included." Microsoft's free [[Exchange Online Protection]] (EOP) handles bulk spam/malware but not modern phishing — MDO P1's Safe Links + Safe Attachments are the actual link/attachment detonation layer.
- **Highest-leverage attach:** for E1 / Business Basic / Business Standard / Exchange-standalone customers, MDO P1 at $2/user is the single best security upgrade per dollar — quote it on every renewal where MDO isn't bundled. The former E3-attach motion ended in July 2026: M365 E3 / O365 E3 customers get MDO P1 bundled automatically.
- **Already-bundled check:** [[Microsoft 365 Business Premium]] (MDO P1), [[Microsoft 365 E5]] / [[Office 365 E5]] (MDO P2), and — since July 2026 — [[Microsoft 365 E3]] and [[Office 365 E3]] (MDO P1). The remaining standalone-attach audience is E1 / Business Basic / Business Standard customers and Exchange-standalone tenants.
- **Renewal hygiene:** strip standalone MDO P1 line items from M365 E3 / O365 E3 renewal quotes — the component is bundled since July 2026; a leftover attach is double-billing.

## Step-up paths

- ⬆ [[Microsoft Defender for Office 365 Plan 2]] — adds [[Threat Explorer]], [[Attack Simulation Training]], [[Automated Investigation and Response]], [[Threat Trackers]]

## Compatible add-ons

- 🎫 [[Microsoft Defender Suite]] — superset (includes MDO P2 + the rest of [[Microsoft Defender XDR|Defender XDR]])

## Bundled in

- ✅ [[Microsoft 365 Business Premium]]
- ✅ [[Microsoft Defender for Office 365 Plan 2]] (P2 includes everything in P1)
- ✅ [[Office 365 E5]] (includes MDO P2)
- ✅ [[Microsoft 365 E5]] (includes MDO P2)
- ✅ [[Microsoft Defender Suite]] (includes MDO P2)
- ✅ [[Microsoft 365 E7]] (includes MDO P2 via M365 E5)
- ✅ [[Microsoft 365 E3]] / [[Office 365 E3]] — MDO P1 (not P2) included since July 1, 2026, per the Dec 4, 2025 packaging announcement.

## Includes (key features)

- [[Safe Links]] (URL detonation at click-time, including in Teams + Office)
- [[Safe Attachments]] (sandboxed file detonation before delivery)
- [[Anti-phishing]] — impersonation protection, mailbox intelligence, spoof intelligence
- [[Real-time detections]] (basic threat investigation surface — limited vs P2's Threat Explorer)

## Best for

- E1 / E3 / Business Basic / Business Standard customers without MDO bundled
- Cost-conscious SMBs not ready for [[Microsoft 365 Business Premium]]
- Exchange Online standalone customers who need phishing protection beyond [[Exchange Online Protection|EOP]]

## External links

- [Microsoft Defender for Office 365 docs (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/mdo-about)
- [MDO Plan 1 vs Plan 2 comparison (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/mdo-security-comparison)
- [Microsoft Defender for Office 365 product page](https://www.microsoft.com/en-us/security/business/siem-and-xdr/microsoft-defender-office-365)
