---
type: license
suite: Security
sku-family: Entra
price-usd: 10.00
billing: per-user-per-month
seat-cap: unlimited
aliases: [Entra ID P2, Azure AD Premium P2, AAD P2]
prerequisites: []
includes-products:
  - "[[Microsoft Entra ID]]"
includes-features:
  - "[[Microsoft Entra ID P1]]"
  - "[[Identity Protection]]"
  - "[[Privileged Identity Management]]"
  - "[[Access Reviews]]"
compatible-addons:
  - "[[Entra Suite]]"
step-up:
  - "[[Entra Suite]]"
  - "[[Enterprise Mobility + Security E5]]"
step-down:
  - "[[Microsoft Entra ID P1]]"
best-for-roles:
  - "[[Security Analyst]]"
  - "[[Executive]]"
tags: [license, addon, security, identity, entra]
url: https://www.microsoft.com/en-us/security/business/microsoft-entra-pricing
---

# Microsoft Entra ID P2

> The standalone SKU for the [[Microsoft Entra ID]] P2 tier — everything in [[Microsoft Entra ID P1|P1]] plus [[Identity Protection]] (risk-based Conditional Access), [[Privileged Identity Management]], [[Access Reviews]], and entitlement management. The adaptive-identity tier that turns static Conditional Access into risk-driven policy. Price raised from $9.00 to **$10.00 (+11%)** on July 1, 2026.

**Price:** $10.00 /user/month (annual commitment) — raised from $9.00 on July 1, 2026 (+11%) per Microsoft's [2026 M365 Packaging & Pricing Updates](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates) (announced Dec 4, 2025; expanded Feb 16, 2026). The +11% exceeds 10%, so government pricing takes the increase phased over multiple years — verify year-1 government figures at quote time.
**Add-on SKU:** "Microsoft Entra ID P2 Add-On for Microsoft 365 E3" was added to the MCA tables in Product Terms April 13, 2026 — E3 customers can now attach the P2 delta directly without jumping to E5 or EMS E5.
**Prerequisites:** none — standalone SKU; P2 supersets P1.
**Channels:** EA/EAS, MPSA, CSP/NCE, MCA-E, OVOVS, Web Direct; listed under the Azure product offering in Product Terms (April 13, 2026).

## VAR positioning

- **Check ownership first:** P2 is already inside [[Microsoft 365 E5]], [[Enterprise Mobility + Security E5]], and [[Microsoft Defender Suite]]. The standalone SKU fits E3-tier or non-Microsoft-stack customers adding the risk layer only.
- **[[Privileged Identity Management|PIM]] is the quick win.** Standing-admin elimination for Global/Security/Billing Admin roles is the highest-leverage short services engagement, and most customers who already own P2 never turned it on.
- **[[Identity Protection]] completes Conditional Access.** Static CA (P1) plus risk-based CA (P2) is the actual Zero Trust posture — customers running P1-only policies are at half posture.
- **The E3 + P2 attach path (new April 2026)** undercuts a full E5 step-up when identity risk is the only E5 driver — but run the math: E3 $39 + P2 $10 = $49 vs [[Microsoft 365 E5]] $60, and E5 also brings MDO P2, MDE P2, Purview, Power BI, and (since July 2026) Security Copilot and Intune Suite components.
- **Don't confuse P2 with [[Entra Suite]]:** the Suite is four product lines layered *on top of* P2 use rights (Internet Access, Private Access, ID Governance, Verified ID) at $12 — see the "Entra Suite Add-on for Microsoft Entra ID P2" SKU when the customer already owns P2.

## Step-up paths

- ⬆ [[Entra Suite]] — adds SSE/ZTNA network identity + governance; the "Add-on for Entra ID P2" variant avoids double-paying the P2 base
- ⬆ [[Enterprise Mobility + Security E5]] — P2 + full Defender for Cloud Apps + Defender for Identity + auto-labeling
- ⬇ [[Microsoft Entra ID P1]] — drop the risk layer, keep Conditional Access

## Compatible add-ons

- 🎫 [[Entra Suite]] — quote the P2 add-on variant for existing P2 owners

## Bundled in

- ✅ [[Microsoft 365 E5]] / [[Microsoft 365 E7]] / [[Microsoft 365 A5|A5]] (and G5 government equivalent)
- ✅ [[Enterprise Mobility + Security E5]]
- ✅ [[Microsoft Defender Suite]]

## Includes (products)

- [[Microsoft Entra ID]] (P2 tier — supersets P1)

## Includes (key features)

- Everything in [[Microsoft Entra ID P1]] ([[Conditional Access]], [[Multi-Factor Authentication]], [[Single Sign-On]], [[Self-Service Password Reset]])
- [[Identity Protection]] — sign-in risk + user risk signals feeding risk-based Conditional Access
- [[Privileged Identity Management]] — just-in-time role elevation, approval workflows
- [[Access Reviews]] + entitlement management (access packages)

## Best for

- Roles: [[Security Analyst]], [[Executive]]
- E3-tier customers adding identity risk management without a full E5 step
- Compliance-driven orgs needing recurring access certification (SOX, ISO 27001)

## External links

- [Microsoft Entra pricing](https://www.microsoft.com/en-us/security/business/microsoft-entra-pricing)
- [Entra ID Protection overview (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/id-protection/overview-identity-protection)
- [2026 M365 Packaging & Pricing Updates](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates)
