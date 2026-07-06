---
type: license
suite: Security
sku-family: EMS
price-usd: 12.00
billing: per-user-per-month
aliases: [EMS E3, Enterprise Mobility Security E3]
prerequisites: []
includes-products:
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Intune]]"
  - "[[Microsoft Purview Information Protection]]"
  - "[[Microsoft Defender for Cloud Apps]]"
includes-features:
  - "[[Microsoft Entra ID P1]]"
  - "[[Microsoft Intune Plan 1]]"
  - "[[Sensitivity Labels]]"
compatible-addons:
  - "[[Enterprise Mobility + Security E5]]"
step-up:
  - "[[Enterprise Mobility + Security E5]]"
  - "[[Microsoft 365 E3]]"
tags: [license, addon, ems, security, identity]
url: https://www.microsoft.com/en-us/security/business/microsoft-enterprise-mobility-security
---

# Enterprise Mobility + Security E3

> The identity + management bundle: [[Microsoft Entra ID]] P1 + [[Microsoft Intune]] + basic [[Microsoft Purview Information Protection|Information Protection]] + [[Microsoft Defender for Cloud Apps]] (Discovery only). Same components included in [[Microsoft 365 E3]] — buy EMS standalone only when paired with non-Microsoft email. **Price raised from $10.60 to $12.00 (+13%) on July 1, 2026.**

**Price:** $12.00 /user/month (annual commitment) — raised from $10.60 on July 1, 2026 (+13%) per Microsoft's [2026 M365 Packaging & Pricing Updates](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates) (Dec 4, 2025). Packaging added (July 2026): Intune Remote Help, Advanced Endpoint Analytics, and Intune Plan 2 capabilities — paralleling the [[Microsoft 365 E3]] additions, since EMS E3 is M365 E3's Intune-bearing component.
**Prerequisites:** none — EMS is a standalone identity/management bundle, attaches to any base or runs on its own.
**Add-on SKU:** "Enterprise Mobility + Security E3 Add-on (User SL)" published in EAEASSCE / MPSA / OVOVS / MCA Product Terms April 13, 2026 — for customers with a qualifying base SKU (Office 365 E3 / E5 / F3, etc.) who want to add EMS components piecemeal. Same component set; different transaction shape.
**Channels:** CSP/NCE, MPSA, EA (+EAS, SCE), MCA-E, OVOVS, Web Direct. Academic equivalents (EMS A3 with Entra ID P1, Intune for Education) listed in EES; GCC variants in MCA.
**Cross-agreement notes:** Listed as "Enterprise Online Service" in EAEASSCE / MPSA Availability tables, "Non-Organization Wide in Open Value" in OVOVS. Both base **EMS E3 (User SL)** and **EMS E3 Add-on (User SL)** publish across all four enterprise channels per Product Terms April 13, 2026. **EES Academic — A3 variant**: bundles Entra ID P1 + Advanced Threat Analytics + Intune for Education at 40 points. **Bundled-in detection** — M365 E3 / E5 / E7 / A3 / A5 / G3 / G5 / F1 / F3 / Business Premium all carry full EMS E3 entitlement (per MCA components-table); customers on these SKUs do not need a separate EMS purchase.

## VAR positioning

- **Step-up motion:** EMS E3 → [[Microsoft 365 E3]] is the canonical motion. M365 E3 ($39) bundles EMS E3 ($12) + [[Office 365 E3]] ($26) + [[Windows 11 Enterprise E3]] ($7.63) + [[Microsoft Defender for Endpoint]] P1 — stitched separately ~$45+; M365 E3 stays cheaper. EMS standalone is almost always a transitional or specialty SKU.
- **July 2026 price increase — renewal math.** EMS E3 rose from $10.60 to **$12.00 (+13%)** on July 1, 2026 (matched by Office 365 E3 +13%, M365 E3 +8%, M365 E5 +5%). Existing customers stay on the old rate until renewal; renewals from July 1 quote $12.00. The $1.40/u/mo delta is small per seat but compounds across thousands of users and multi-year terms — re-baseline TCO sheets.
- **Common misconception:** customers think EMS = "the Microsoft security bundle" — it's the **identity + management** bundle. Email security ([[Microsoft Defender for Office 365|MDO]]), endpoint EDR ([[Microsoft Defender for Endpoint|MDE]]), DLP, and information protection at scale are NOT in EMS E3 (only the Purview Information Protection basic tier is). EMS is the foundation; the threat-protection layer is separate.
- **When EMS standalone is right:** customers running non-Microsoft email (Google Workspace, on-prem Exchange) who need [[Conditional Access]], [[Microsoft Intune|Intune]] device management, and [[Single Sign-On]] for SaaS apps — but don't want to migrate Office. EMS attaches to anything; that's its differentiator.
- **Competitive vs Okta + Jamf + a separate MDM:** Okta ($2-8/user) + Jamf for Mac ($3-10/seat) + a separate Windows MDM = $10-20/user with three vendors and three integration burdens. EMS E3 at $12.00 covers identity + multi-OS MDM + basic IRM in one bundle, with native [[Microsoft Entra ID|Entra ID]] integration. Win on integration cost and operational overhead, not on best-of-breed feature depth.

## Step-up paths

- ⬆ [[Enterprise Mobility + Security E5]] — adds [[Microsoft Entra ID P2|Entra ID P2]] ([[Identity Protection]], [[Privileged Identity Management|PIM]]) + full [[Microsoft Defender for Cloud Apps|Defender for Cloud Apps]] CASB + [[Microsoft Defender for Identity]] + [[Microsoft Purview Information Protection]] auto-labeling
- ⬆ [[Microsoft 365 E3]] — bundles EMS E3 + [[Office 365 E3]] + [[Windows 11 Enterprise]] + [[Microsoft Defender for Endpoint]] P1

## Compatible add-ons

- 🎫 [[Enterprise Mobility + Security E5]] — but at this point you've crossed the M365 E3 break-even; model the bundle

## Bundled in

- ✅ [[Microsoft 365 E3]] (includes all EMS E3 components)
- ✅ [[Microsoft 365 E5]] (via M365 E3 + adds EMS E5 components)
- ✅ [[Microsoft 365 E7]] (via M365 E5)
- ✅ [[Microsoft 365 F1]] / [[Microsoft 365 F3|F3]] (frontline-tier EMS use rights)

## Includes (products)

- [[Microsoft Entra ID]] (P1 tier)
- [[Microsoft Intune]] (Plan 1 — full multi-OS MDM + MAM)
- [[Microsoft Purview Information Protection]] (basic, manual labels — no auto-classification)
- [[Microsoft Defender for Cloud Apps]] (**Discovery only** — full CASB requires EMS E5)

## Includes (key features)

- [[Microsoft Entra ID P1]] — [[Conditional Access]], [[Multi-Factor Authentication]], [[Single Sign-On]], [[Self-Service Password Reset]]
- [[Microsoft Intune Plan 1]] — [[Mobile Device Management]] / [[Mobile Application Management]]
- Basic [[Sensitivity Labels]] (manual creation only — no auto-classification)
- Remote Help, Intune Advanced Endpoint Analytics, Intune Plan 2 capabilities (added July 2026)

## Best for

- Customers with non-Microsoft email (Google Workspace, on-prem Exchange) needing identity + MDM
- Transitional / migration phase before consolidating to [[Microsoft 365 E3]]
- Mac-heavy / cross-platform shops with separate productivity stack

## External links

- [Microsoft Entra + EMS pricing](https://www.microsoft.com/en-us/security/business/microsoft-entra-pricing)
- [Enterprise Mobility + Security product page](https://www.microsoft.com/en-us/security/business/microsoft-enterprise-mobility-security)
- [Microsoft Entra service description (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/fundamentals/whatis)
