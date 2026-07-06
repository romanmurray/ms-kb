---
type: license
suite: Security
sku-family: Entra
price-usd: 7.00
billing: per-user-per-month
seat-cap: unlimited
aliases: [Entra ID P1, Azure AD Premium P1, AAD P1]
prerequisites: []
includes-products:
  - "[[Microsoft Entra ID]]"
includes-features:
  - "[[Conditional Access]]"
  - "[[Multi-Factor Authentication]]"
  - "[[Single Sign-On]]"
  - "[[Self-Service Password Reset]]"
  - "[[Application Proxy]]"
compatible-addons:
  - "[[Microsoft Entra ID P2]]"
  - "[[Entra Suite]]"
step-up:
  - "[[Microsoft Entra ID P2]]"
  - "[[Enterprise Mobility + Security E3]]"
  - "[[Entra Suite]]"
best-for-roles:
  - "[[Security Analyst]]"
  - "[[Developer]]"
tags: [license, addon, security, identity, entra]
url: https://www.microsoft.com/en-us/security/business/microsoft-entra-pricing
---

# Microsoft Entra ID P1

> The standalone SKU for the [[Microsoft Entra ID]] P1 tier — [[Conditional Access]], [[Multi-Factor Authentication]], [[Single Sign-On]] across 50,000+ SaaS apps, [[Self-Service Password Reset]] with writeback, dynamic groups, and [[Application Proxy]]. The Zero Trust baseline tier. Price raised from $6.00 to **$7.00 (+16%)** on July 1, 2026.

**Price:** $7.00 /user/month (annual commitment) — raised from $6.00 on July 1, 2026 (+16%) per Microsoft's [2026 M365 Packaging & Pricing Updates](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates) (announced Dec 4, 2025; expanded Feb 16, 2026). The +16% exceeds 10%, so government pricing takes the increase phased over multiple years — verify year-1 government figures at quote time.
**Prerequisites:** none — standalone identity SKU; attaches to any tenant.
**Channels:** EA/EAS, MPSA, CSP/NCE, MCA-E, OVOVS, Web Direct; listed under the Azure product offering in Product Terms (April 13, 2026).

## VAR positioning

- **Almost nobody should buy this standalone.** P1 is already inside [[Microsoft 365 E3]], [[Microsoft 365 Business Premium]], [[Enterprise Mobility + Security E3]], and the F-tier suites. The standalone SKU exists for customers on bare [[Office 365 E1|O365 E1]]/E3 or non-Microsoft stacks who need Conditional Access without the rest of EMS. Check what the customer already owns before quoting — double-paying for P1 is the most common Entra quoting error.
- **[[Conditional Access]] is the Zero Trust gate.** Customers without P1 have static MFA at best; every Zero Trust architecture conversation starts with this tier.
- **Step-up logic:** P1 + a second identity need (PIM, risk-based access, access reviews) → quote [[Microsoft Entra ID P2]] at $10. P1 + device management need → [[Enterprise Mobility + Security E3]] at $12 (P1 + [[Microsoft Intune|Intune]] + more). Identity-network consolidation (ZTNA/SWG) → [[Entra Suite]] at $12 (requires P1 as its base).

## Step-up paths

- ⬆ [[Microsoft Entra ID P2]] — adds [[Identity Protection]], [[Privileged Identity Management|PIM]], [[Access Reviews]], entitlement management
- ⬆ [[Enterprise Mobility + Security E3]] — P1 + Intune + Information Protection + Defender for Cloud Apps Discovery
- ⬆ [[Entra Suite]] — requires P1 minimum; adds Internet/Private Access, ID Governance, Verified ID
- ⬇ Microsoft Entra ID Free — basic SSO + security defaults, no Conditional Access

## Compatible add-ons

- 🎫 [[Microsoft Entra ID P2]] — effectively the tier upgrade
- 🎫 [[Entra Suite]] — P1 satisfies the Suite's license prerequisite

## Bundled in

- ✅ [[Microsoft 365 E3]] / [[Microsoft 365 A3|A3]] (and G3 government equivalent)
- ✅ [[Microsoft 365 F1]] / [[Microsoft 365 F3]]
- ✅ [[Microsoft 365 Business Premium]]
- ✅ [[Enterprise Mobility + Security E3]]

## Includes (products)

- [[Microsoft Entra ID]] (P1 tier)

## Includes (key features)

- [[Conditional Access]], [[Multi-Factor Authentication]], [[Single Sign-On]]
- [[Self-Service Password Reset]] with on-prem writeback, dynamic groups, group-based licensing
- [[Application Proxy]] (being superseded by [[Entra Private Access]] for new deployments)

## Best for

- Roles: [[Security Analyst]], [[Developer]]
- Non-Microsoft-stack customers needing Conditional Access + SSO for SaaS
- Bridging identity maturity before an EMS or M365 E3 consolidation

## External links

- [Microsoft Entra pricing](https://www.microsoft.com/en-us/security/business/microsoft-entra-pricing)
- [Entra ID plans and features (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/fundamentals/whatis)
- [2026 M365 Packaging & Pricing Updates](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates)
