---
type: license
suite: Security
sku-family: EMS
price-usd: 18.00
billing: per-user-per-month
aliases: [EMS E5, Enterprise Mobility Security E5]
prerequisites: []
includes-products:
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Defender for Cloud Apps]]"
  - "[[Microsoft Defender for Identity]]"
  - "[[Microsoft Purview Information Protection]]"
  - "[[Azure Information Protection]]"
includes-features:
  - "[[Microsoft Entra ID P2]]"
  - "[[Microsoft Intune Plan 1]]"
  - "[[Auto-labeling]]"
step-down:
  - "[[Enterprise Mobility + Security E3]]"
step-up:
  - "[[Microsoft 365 E5]]"
compatible-addons:
  - "[[Microsoft Defender for Office 365 Plan 1]]"
  - "[[Microsoft Defender for Office 365 Plan 2|P2]]"
includes-licenses:
  - "[[Enterprise Mobility + Security E3]]"
tags: [license, addon, ems, security, identity]
url: https://www.microsoft.com/en-us/security/business/microsoft-enterprise-mobility-security
---

# Enterprise Mobility + Security E5

> [[Enterprise Mobility + Security E3|EMS E3]] + [[Microsoft Entra ID P2|Entra ID P2]] + full [[Microsoft Defender for Cloud Apps|Defender for Cloud Apps]] CASB + [[Microsoft Defender for Identity]] + [[Microsoft Purview Information Protection]] auto-labeling. The identity-and-CASB step-up; bundled inside [[Microsoft 365 E5]]. **Price raised from $16.40 to $18.00 (+10%) on July 1, 2026.**

**Price:** $18.00 /user/month (annual commitment) — raised from $16.40 on July 1, 2026 (+10%) per Microsoft's [2026 M365 Packaging & Pricing Updates](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates) (Dec 4, 2025). Packaging: inherits the [[Enterprise Mobility + Security E3|EMS E3]] July 2026 additions (Intune Remote Help, Advanced Endpoint Analytics, Intune Plan 2 capabilities); still differentiated from E3 by the Entra ID P2 / CASB / Defender for Identity components it already carried.
**Prerequisites:** none — standalone bundle.
**Add-on SKU:** "Enterprise Mobility + Security E5 Add-on (User SL)" published in EAEASSCE / MPSA / OVOVS / MCA Product Terms April 13, 2026 — for customers with Office 365 E5 (or other qualifying base) who want EMS E5 components added on top. Same component set; different transaction shape.
**Channels:** CSP/NCE, MPSA, EA (+EAS, SCE), MCA-E, OVOVS, Web Direct. Academic A5 variant (with EMS A3 SUB + Defender for Identity + Entra ID P2 + Defender for Cloud Apps at 40 points) listed in EES; GCC variants in MCA.
**Cross-agreement notes:** Listed as "Enterprise Online Service" in EAEASSCE / MPSA Availability tables, "Non-Organization Wide in Open Value" in OVOVS. Both base **EMS E5 (User SL)** and **EMS E5 Add-on (User SL)** publish across all four enterprise channels per Product Terms April 13, 2026. **Bundled-in detection** — M365 E5 / E7 / A5 / G5 carry full EMS E5 entitlement (per MCA components-table); the only standalone EMS E5 audience is non-Microsoft-email enterprises or Office 365 E5 customers using the Add-on SKU. **No Azure Hybrid Benefit relevance** — EMS is identity / management, not infrastructure.

## VAR positioning

- **Step-up motion:** EMS E5 → [[Microsoft 365 E5]] is the canonical motion. M365 E5 ($60) bundles EMS E5 ($18) + [[Office 365 E5]] ($41) + [[Windows 11 Enterprise E5]] + [[Microsoft Defender for Endpoint]] P2 + [[Endpoint DLP]] + [[Microsoft Purview]] premium suite. EMS E5 standalone is almost always a transitional SKU on the way to M365 E5.
- **July 2026 price increase — renewal math.** EMS E5 rose from $16.40 to **$18.00 (+10%)** on July 1, 2026 (matched by O365 E5 +8%, M365 E5 +5%). Existing customers stay on the old rate until renewal; renewals from July 1 quote $18.00. The +$1.60/u/mo delta is meaningful at scale — re-baseline TCO sheets for EMS-E5-standalone customers (most are non-Microsoft-email enterprises).
- **Common misconception:** customers conflate EMS E5's [[Microsoft Defender for Identity]] with [[Microsoft Defender for Endpoint|Defender for Endpoint]] — they're different products. Defender for Identity surfaces on-prem AD threat signal (lateral movement, golden ticket detection, SAMR/DCSync abuse) into [[Microsoft Defender XDR]]. It does **not** protect endpoints. Endpoint EDR requires MDE, which is in M365 E3+ but **not** in EMS standalone.
- **Competitive vs Okta Identity Cloud + Netskope CASB + CrowdStrike Identity Protection:** EMS E5 covers the same three pillars (identity P2, CASB, AD-signal-correlation) at $18.00 in a single bundle. The stitched best-of-breed runs $30-50/user across three vendors. EMS E5 wins on integration cost; loses on per-product depth (Okta's identity governance + lifecycle is more mature than Entra ID Governance for very large orgs).
- **When EMS E5 standalone is right:** non-Microsoft email customers wanting full identity + CASB + AD-protection, or transitional customers piloting EMS E5 before consolidating to M365 E5 at next renewal.

## Step-up paths

- ⬇ [[Enterprise Mobility + Security E3]] (drops Entra ID P2, full CASB, MDI, AIP P2)
- ⬆ [[Microsoft 365 E5]] — bundles EMS E5 + [[Office 365 E5]] + [[Windows 11 Enterprise]] + [[Microsoft Defender for Endpoint]] P2

## Compatible add-ons

- 🎫 [[Microsoft Defender for Office 365 Plan 1]] / [[Microsoft Defender for Office 365 Plan 2|P2]] — pairs with non-Microsoft email scenarios

## Bundled in

- ✅ [[Microsoft 365 E5]] (includes all EMS E5 components)
- ✅ [[Microsoft 365 E7]] (via M365 E5)

## Includes (licenses)

- [[Enterprise Mobility + Security E3]] — full superset; everything in EMS E3 is bundled

## Includes (products)

- [[Microsoft Entra ID]] (P2 tier — adds [[Identity Protection]], [[Privileged Identity Management]])
- [[Microsoft Defender for Cloud Apps]] (full CASB — Discovery + Conditional Access app control + Cloud DLP)
- [[Microsoft Defender for Identity]] (on-prem AD threat signal into [[Microsoft Defender XDR]])
- [[Microsoft Purview Information Protection]] (P2 — auto-labeling, server-side classification)
- [[Azure Information Protection]] P2 (legacy AIP capabilities)

## Includes (key features)

- [[Microsoft Entra ID P2]] — [[Identity Protection]] (risk-based [[Conditional Access]]), [[Privileged Identity Management]] (just-in-time admin), [[Access Reviews]]
- [[Microsoft Intune Plan 1]] (multi-OS MDM + MAM)
- [[Auto-labeling]] (server-side automatic [[Sensitivity Labels]])
- Remote Help, Intune Advanced Endpoint Analytics, Intune Plan 2 capabilities (added July 2026, inherited from the EMS E3 additions)
- **Not included:** Microsoft Defender for Endpoint (endpoint EDR — that's in M365 E3+), MDO (email security — separate add-on)

## Best for

- Non-Microsoft-email enterprises (Google Workspace, hybrid Exchange) needing full identity + CASB
- Transitional customers piloting EMS E5 before [[Microsoft 365 E5]] consolidation
- Identity-mature orgs adding CASB + on-prem AD signal correlation

## External links

- [Microsoft Entra + EMS pricing](https://www.microsoft.com/en-us/security/business/microsoft-entra-pricing)
- [Enterprise Mobility + Security product page](https://www.microsoft.com/en-us/security/business/microsoft-enterprise-mobility-security)
- [EMS service description (Microsoft Learn)](https://learn.microsoft.com/en-us/enterprise-mobility-security/solutions/ems-overview)
