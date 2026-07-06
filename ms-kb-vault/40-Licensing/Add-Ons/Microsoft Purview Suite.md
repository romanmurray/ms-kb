---
type: license
suite: Compliance
sku-family: E5 Add-on
price-usd: 12.00
billing: per-user-per-month
aliases: [Microsoft 365 E5 Compliance, M365 E5 Compliance, E5 Compliance, Purview Suite]
prerequisites:
  - "[[Microsoft 365 E3]]"
includes-products:
  - "[[Microsoft Purview Information Protection]]"
  - "[[Microsoft Purview Data Loss Prevention]]"
  - "[[Microsoft Purview Insider Risk Management]]"
  - "[[Microsoft Purview Communication Compliance]]"
  - "[[Microsoft Purview eDiscovery]]"
  - "[[Microsoft Purview Audit]]"
includes-features:
  - "[[Endpoint DLP]]"
  - "[[Auto-labeling]]"
  - "[[Customer Lockbox]]"
  - "[[Privileged Access Management]]"
  - "[[Litigation Hold]]"
  - "[[In-Place Archive]]"
  - "[[Premium Encryption with Customer Key]]"
compatible-addons:
  - "[[Microsoft Defender Suite]]"
  - "[[Microsoft 365 Copilot]]"
  - "[[Microsoft Agent 365]]"
step-up:
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
tags: [license, addon, compliance, purview]
url: https://www.microsoft.com/en-us/security/business/compliance/e5-compliance
---

# Microsoft Purview Suite

> The [[Microsoft Purview|Purview]] upgrade pack on top of an [[Microsoft 365 E3|E3]] base. Adds [[Endpoint DLP]], [[Auto-labeling]], [[Microsoft Purview Insider Risk Management|Insider Risk]], [[Microsoft Purview Communication Compliance|Communication Compliance]], premium [[Microsoft Purview eDiscovery|eDiscovery]] / [[Microsoft Purview Audit|Audit]], [[Customer Lockbox]], [[Privileged Access Management|M365 PAM]]. Previously named **Microsoft 365 E5 Compliance**; renamed in the April 13, 2026 Microsoft Product Terms refresh (SKU and components unchanged).

**Price:** $12.00 /user/month ($144/user/year, annual commitment) — **held flat in the July 1, 2026 round** per Microsoft's [2026 M365 Packaging & Pricing Updates](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates) (one of the few SKUs that didn't move, alongside Defender Suite, Office 365 E1, and Business Premium).
**Prerequisites (any one of):**
- [[Microsoft 365 E3]]
- [[Office 365 E3]] + [[Enterprise Mobility + Security E3]] (component-equivalent base — both required)

**Channels:** CSP/NCE, MPSA, EA (+EAS, SCE), MCA-E, OVOVS, Web Direct.
**Cross-agreement notes:**
- Tagged **Additional Product** in EAEASSCE / OVOVS Availability tables.
- **Business Premium variant (April 2026):** Microsoft introduced **Microsoft Purview Suite for Business Premium** as a separate SKU — capped at **300 user SLs**, available in CSP/NCE, MPSA, EA, MCA-E, OVOVS. BP customers do NOT attach the regular Purview Suite (User SL); they buy the BP variant. The combined **Microsoft Defender and Purview Suites for Business Premium** is the BP-tier "near-E5" combo.
- **Frontline variants** (separate SKUs): **Microsoft Purview Suite FLW (User SL)** — prereq [[Microsoft 365 F1]] / [[Microsoft 365 F3]] OR ([[Office 365 F3]] + [[Enterprise Mobility + Security E3]] (K)). Combined **Microsoft Defender + Purview Suite FLW (User SL)** also exists.
- **Education / Government variants** (separate SKUs): **Microsoft Purview Suite Edu** (prereq [[Microsoft 365 A3]] OR [[Office 365 A3]] + EMS A3); **Microsoft Purview Suite Gov** (prereq M365 G3 OR Office 365 G3 + EMS G3). Plus **Microsoft Purview Suite Edu - Student Use Benefit Add-on** for tenants with M365 A5 SUB. EDU customers buy via EES; commercial Purview Suite is not available in EES.
- **No [[Office 365 E5]] attach path** — Product Terms (April 13, 2026) lists only the M365 E3 / O365 E3 + EMS E3 path. O365 E5 customers wanting Purview Suite must step up to [[Microsoft 365 E5]] or layer EMS E3 on top of their O365 E5 base.

## VAR positioning

- **Step-up motion:** the most common path is **E3 + E5 Security + E5 Compliance** as a "near-E5" build. The math: $39 + $12 + $12 = **$63** vs [[Microsoft 365 E5]] standalone $60 — E5 standalone wins by $3. **Land on M365 E5** unless the customer explicitly excludes [[Power BI Pro]] / [[Teams Phone]].
- **Business Premium pivot (April 2026):** the prior eligibility was "BP doesn't attach Purview Suite at all." Microsoft fixed that by introducing **Microsoft Purview Suite for Business Premium** as a separate 300-seat-cap SKU. BP customers can now build a near-E5 posture via BP + Defender Suite for BP + Purview Suite for BP (or the combined **Microsoft Defender and Purview Suites for Business Premium** SKU). Watch partner price-book entries — they're mid-update.
- **Common misconception:** customers think E5 Compliance = "DLP everywhere." It includes [[Endpoint DLP]] (the headline E5-only feature) but customers often want it for [[Microsoft Purview Insider Risk Management|Insider Risk Management]] (departing-employee data theft detection) and premium [[Microsoft Purview eDiscovery|eDiscovery]] (legal-hold workflows). Identify the actual driver — IRM is often the deal-maker for finance / legal verticals.
- **Pair with [[Microsoft Defender Suite|E5 Security]] motion:** the two $12 packs together give E3 customers feature parity with M365 E5 minus [[Power BI Pro]] and [[Teams Phone]]. Always quote the pair when "more security/compliance" is the customer's stated interest — splitting them rarely makes sense.

## Step-up paths

- ⬆ [[Microsoft 365 E5]] — full bundle (E3 + E5 Security + E5 Compliance equivalents + [[Power BI Pro]] + [[Teams Phone]])
- ⬆ [[Microsoft 365 E7]] (Frontier) — adds [[Microsoft 365 Copilot]] + [[Microsoft Agent 365]] + [[Entra Suite]] on top of E5

## Compatible add-ons

- 🎫 [[Microsoft Defender Suite]] — the natural pair; together near-E5 posture for E3 customers
- 🎫 [[Microsoft 365 Copilot]] — E5 Compliance's [[Microsoft Purview DSPM for AI|DSPM for AI]] integration is critical for governing Copilot prompt/response data
- 🎫 [[Microsoft Agent 365]] — agent governance pairs with [[Microsoft Purview DSPM for AI]]

## Bundled in

- ✅ [[Microsoft 365 E5]] — all E5 Compliance components are included in M365 E5
- ✅ [[Microsoft 365 E7]] (Frontier) — includes M365 E5, therefore includes E5 Compliance

## Includes (products)

- [[Microsoft Purview Information Protection]] (full — auto-labeling, server-side classification)
- [[Microsoft Purview Data Loss Prevention]] (full — including [[Endpoint DLP]])
- [[Microsoft Purview Insider Risk Management]]
- [[Microsoft Purview Communication Compliance]] (formerly Supervision)
- [[Microsoft Purview eDiscovery]] (Premium — case management, hold management, predictive coding)
- [[Microsoft Purview Audit]] (Premium — extended retention, high-bandwidth API, intelligent insights)

## Includes (key features)

- [[Endpoint DLP]] (the headline E5-only DLP capability)
- [[Auto-labeling]] (server-side automatic [[Sensitivity Labels]])
- [[Customer Lockbox]] (Microsoft engineer access approval)
- [[Privileged Access Management]] (M365 PAM — task-level just-in-time access for tenant admin actions)
- [[Litigation Hold]] (preserve content at scale for legal proceedings)
- [[In-Place Archive]] (unlimited archive mailbox storage)
- [[Premium Encryption with Customer Key]]
- **Not included:** the Defender XDR stack (that's E5 Security), Power BI Pro, Teams Phone (those are M365 E5 standalone)

## Best for

- E3 customers in regulated industries ([[Financial Services]], [[Healthcare]], [[Government]]) with compliance-driven licensing requirements
- Legal / HR-driven motions: Insider Risk + Premium eDiscovery + Communication Compliance
- Customers piloting near-E5 posture before consolidating onto [[Microsoft 365 E5]]

## External links

- [Microsoft 365 E5 Compliance product page](https://www.microsoft.com/en-us/security/business/compliance/e5-compliance)
- [Microsoft 365 security & compliance licensing guidance (Microsoft Learn)](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-365-security-compliance-licensing-guidance)
- [Microsoft Purview service description (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/purview)
