---
type: license
suite: Security
sku-family: MDO
price-usd: 5.00
billing: per-user-per-month
aliases: [MDO P2, Defender for Office 365 Plan 2]
prerequisites:
  - "[[Office 365 E1]]"
  - "[[Office 365 E3]]"
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 Business Standard]]"
  - "[[Exchange Online Plan 1]]"
  - "[[Exchange Online Plan 2]]"
includes-products:
  - "[[Microsoft Defender for Office 365]]"
includes-features:
  - "[[Threat Explorer]]"
  - "[[Attack Simulation Training]]"
  - "[[Automated Investigation and Response]]"
  - "[[Threat Trackers]]"
step-down:
  - "[[Microsoft Defender for Office 365 Plan 1]]"
step-up:
  - "[[Microsoft Defender Suite]]"
includes-licenses:
  - "[[Microsoft Defender for Office 365 Plan 1]]"
tags: [license, addon, defender, email]
url: https://learn.microsoft.com/en-us/defender-office-365/mdo-about
---

# Microsoft Defender for Office 365 Plan 2

> [[Microsoft Defender for Office 365 Plan 1|MDO P1]] + [[Threat Explorer]] + [[Attack Simulation Training]] + [[Automated Investigation and Response|AIR]] + [[Threat Trackers]]. The SOC-grade email security tier; bundled in [[Office 365 E5]] / [[Microsoft 365 E5]].

**Price:** $5.00 /user/month — **unchanged in the July 2026 update** (standalone SKU, not part of the M365 suite increase).
**Prerequisites (any one of):**
- Any [[Exchange Online]] plan ([[Exchange Online Plan 1]] / [[Exchange Online Plan 2]])
- [[Office 365 E1]] / [[Office 365 E3]]
- [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard]]

**Channels:** CSP/NCE, EA (+EAS, SCE), MCA-E, OVOVS, Web Direct.
**Cross-agreement notes:**
- Tagged **Additional Product** in EAEASSCE; **Non-Organization Wide in Open Value** in OVOVS.
- **NOT in MPSA Availability table (April 13, 2026 Product Terms)** — MPSA carries MDO P1 only. MPSA customers wanting MDO P2 capabilities must step up to [[Office 365 E5]] / [[Microsoft 365 E5]] / [[Microsoft Defender Suite]] (all of which include MDO P2) or run the SKU on a separate channel.
- **Frontline variant** (separate SKU): **Microsoft Defender for Office 365 F2 (User SL)** — Frontline equivalent, bundled in [[Microsoft 365 F3]] (per the F3 Frontline License entitlement table).
- Prerequisite scope per all channels: any [[Microsoft 365]] / [[Office 365]] / [[Exchange Online]] / [[SharePoint Online]] / [[OneDrive]] license — same as P1.

## VAR positioning

- **Step-up motion:** MDO P2 customers don't typically step further up to [[Microsoft Defender Suite|E5 Security]] alone — they consolidate into [[Microsoft Defender Suite]] (which includes MDO P2 + the rest of [[Microsoft Defender XDR|Defender XDR]]) when the SOC needs cross-product correlation. Sell MDO P2 as a destination for security-mature mid-market; sell E5 Security to enterprises needing endpoint + identity + cloud-app correlation.
- **Common misconception:** [[Attack Simulation Training]] is the #1 reason customers buy MDO P2 over P1, but it's often confused with KnowBe4 / Hoxhunt / Proofpoint training platforms. MDO's tool is good for tenant-native delivery (no SSO required, runs from M365 admin) but lighter on content/curriculum. For phishing-training depth, third-parties still win — sell MDO P2 for the *combination* (detonation + investigation + tenant-native simulation), not for simulation alone.
- **Pair-quote vs E3 base:** [[Microsoft 365 E3]] + MDO P2 = $36 + $5 = $41 for an E3 customer who only wants the email-security upgrade (not the full Defender XDR stack). Compare against [[Microsoft Defender Suite]] at $36 + $12 = $48 — the $7 delta buys [[Microsoft Defender for Endpoint|MDE]] P2 + [[Microsoft Defender for Identity|MDI]] + [[Microsoft Defender for Cloud Apps|MDA]] + [[Microsoft Entra ID P2|Entra ID P2]]. If the customer's threat profile is endpoint-or-identity-driven, E5 Security is dramatically better value.
- **Already-bundled check:** [[Office 365 E5]], [[Microsoft 365 E5]], [[Microsoft Defender Suite]], and [[Microsoft 365 E7]] all include MDO P2. Don't double-quote.

## Step-up paths

- ⬇ [[Microsoft Defender for Office 365 Plan 1]] (drop investigation features, keep protection)
- ⬆ [[Microsoft Defender Suite]] — includes MDO P2 + full [[Microsoft Defender XDR]] stack

## Bundled in

- ✅ [[Office 365 E5]]
- ✅ [[Microsoft 365 E5]]
- ✅ [[Microsoft Defender Suite]]
- ✅ [[Microsoft 365 E7]] (via M365 E5)

## Includes (licenses)

- [[Microsoft Defender for Office 365 Plan 1]] — full superset; everything in MDO P1 is bundled (Safe Links, Safe Attachments, Anti-phishing, Real-time detections)

## Includes (products)

- [[Microsoft Defender for Office 365]] (Plan 2 entitlement — full investigation surface)

## Includes (key features)

- [[Threat Explorer]] (interactive hunting / threat investigation)
- [[Attack Simulation Training]] (tenant-native phishing simulation + training assignment)
- [[Automated Investigation and Response]] (AIR — cross-product playbooks)
- [[Threat Trackers]] (campaign-level threat telemetry)

## Best for

- Mid-market with internal SOC or MSSP investigating email-borne incidents
- Customers running tenant-native phishing simulations
- E3 customers wanting only the email-security upgrade (without full E5 Security stack)

## External links

- [Microsoft Defender for Office 365 docs (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/mdo-about)
- [MDO Plan 1 vs Plan 2 comparison (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/mdo-security-comparison)
- [Microsoft Defender for Office 365 product page](https://www.microsoft.com/en-us/security/business/siem-and-xdr/microsoft-defender-office-365)
