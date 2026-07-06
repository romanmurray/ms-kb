---
type: license
suite: Security
sku-family: E5 Add-on
price-usd: 12.00
billing: per-user-per-month
aliases: [Microsoft 365 E5 Security, M365 E5 Security, E5 Security, Defender Suite]
prerequisites:
  - "[[Microsoft 365 E3]]"
includes-products:
  - "[[Microsoft Defender for Endpoint]]"
  - "[[Microsoft Defender for Office 365]]"
  - "[[Microsoft Defender for Identity]]"
  - "[[Microsoft Defender for Cloud Apps]]"
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Defender XDR]]"
includes-features:
  - "[[Microsoft Entra ID P2]]"
  - "[[Automated Investigation and Response]]"
  - "[[Threat Explorer]]"
  - "[[Attack Simulation Training]]"
compatible-addons:
  - "[[Microsoft Purview Suite]]"
  - "[[Microsoft 365 Copilot]]"
  - "[[Microsoft Agent 365]]"
  - "[[Entra Suite]]"
  - "[[Intune Suite]]"
  - "[[Microsoft Security Copilot]]"
step-up:
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
includes-licenses:
  - "[[Microsoft Defender for Office 365 Plan 2]]"
tags: [license, addon, security, defender, xdr]
url: https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-365-security-compliance-licensing-guidance
---

# Microsoft Defender Suite

> The E3-to-E5 security bridge add-on. Adds the full [[Microsoft Defender XDR]] stack ([[Microsoft Defender for Endpoint|Endpoint]] P2 + [[Microsoft Defender for Office 365|Office 365]] P2 + [[Microsoft Defender for Identity|Identity]] + [[Microsoft Defender for Cloud Apps|Cloud Apps]]) and [[Microsoft Entra ID]] P2 on top of an E3 base — without forcing a full M365 E5 step-up. Previously named **Microsoft 365 E5 Security**; renamed in the April 13, 2026 Microsoft Product Terms refresh (SKU and components unchanged).

**Price:** $12.00 /user/month ($144/user/year, annual commitment) — **held flat in the July 1, 2026 round** per Microsoft's [2026 M365 Packaging & Pricing Updates](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates). Defender Suite was one of a small number of SKUs that didn't move (alongside Purview Suite, Office 365 E1, and Business Premium) while most M365 / O365 / Business / Frontline / Apps / Windows / EMS / Entra ID SKUs rose.
**Prerequisites (any one of):**
- [[Microsoft 365 E3]]
- [[Office 365 E3]] + [[Enterprise Mobility + Security E3]] (component-equivalent base — both required)

**Channels:** CSP/NCE, MPSA, EA (+EAS, SCE), MCA-E, OVOVS, Web Direct.
**Cross-agreement notes:**
- Tagged **Additional Product** in EAEASSCE / OVOVS Availability tables (i.e., not bundled into base SKU prerequisites — explicit attach line).
- **Business Premium pivot (April 2026):** Microsoft REMOVED [[Microsoft 365 Business Premium]] as a direct prerequisite for the regular Defender Suite (User SL). BP customers now buy a separate variant — **Microsoft Defender Suite for Business Premium** — capped at **300 user SLs**, available in CSP/NCE, MPSA, EA, MCA-E, OVOVS. Don't quote the regular Defender Suite to BP customers; quote the BP variant.
- **Frontline variants** (separate SKU): **Microsoft Defender Suite FLW (User SL)** — prereq [[Microsoft 365 F1]] / [[Microsoft 365 F3]] OR ([[Office 365 F3]] + [[Enterprise Mobility + Security E3]] (K)). Combined: **Microsoft Defender + Purview Suite FLW (User SL)** for customers wanting both stacks at the FLW tier.
- **Education / Government variants** (separate SKUs): **Microsoft Defender Suite Edu** (prereq [[Microsoft 365 A3]] OR [[Office 365 A3]] + EMS A3); **Microsoft Defender Suite Gov** (prereq M365 G3 OR Office 365 G3 + EMS G3). EDU customers buy via [[Enrollment for Education Solutions]] (EES); commercial Defender Suite is not available in EES.
- **No [[Office 365 E5]] attach path** — Product Terms (April 13, 2026) lists only the M365 E3 / O365 E3 + EMS E3 path. O365 E5 customers wanting the rest of [[Microsoft Defender XDR]] (MDE P2 + MDI + MDCA + Entra ID P2) must step up to [[Microsoft 365 E5]].
- **Microsoft Defender Threat Intelligence (MDTI) removed** from Availability and Prerequisite Tables in the same April 13, 2026 Product Terms refresh — MDTI is no longer separately licensable; its capabilities are now consumed via the unified Defender portal as part of Defender Suite / [[Microsoft Sentinel]] entitlements rather than as a standalone seat.

## VAR positioning

- **Step-up motion:** the most common path is **E3 + E5 Security + [[Microsoft Purview Suite|E5 Compliance]]** as a "near-E5" build for customers who don't want [[Power BI Pro]] or [[Teams Phone]] in their base. The math: $39 + $12 + $12 = **$63** vs [[Microsoft 365 E5]] standalone $60 — E5 standalone wins by $3 (and since July 2026 also carries the Intune Suite components and Security Copilot the à-la-carte build lacks). **Land on M365 E5** unless the customer explicitly excludes Power BI Pro / Teams Phone from their stack.
- **Common misconception:** customers think E5 Security = "just MDE Plan 2" or "Defender for Endpoint upgrade." It's actually the **entire [[Microsoft Defender XDR]] stack** (4 Defender products) PLUS [[Microsoft Entra ID P2|Entra ID P2]] (which unlocks [[Identity Protection]], [[Privileged Identity Management|PIM]], [[Access Reviews]]). The Entra ID P2 inclusion alone is worth ~$3/user incremental over P1 — easy to undersell.
- **Competitive vs à-la-carte buying:** Microsoft cites a **~57% saving** vs purchasing the five components individually (per the [March 2025 Business Premium add-on announcement](https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e5-security-is-now-available-as-an-add-on-to-microsoft-365-busines/4388436)). Few customers actually price the à-la-carte build before quoting — bring Microsoft's number to the table.
- **Business Premium pivot (April 2026):** the old "BP attach" motion changed shape. Microsoft removed BP as a direct prerequisite for the regular Defender Suite, but introduced **Microsoft Defender Suite for Business Premium** as a separate SKU (300-seat cap, same components, available in all major channels). The customer math is the same — BP + the BP-variant Defender Suite stacks the full [[Microsoft Defender XDR|Defender XDR]] stack on top of BP — but the line item on the PO is now the BP-specific variant, not the regular User SL. Watch for partner price-book entries that still carry the old BP-attach mapping; explicitly quote the BP variant going forward.
- **Pair with the Defender Suite for BP variant** when the customer also needs compliance: Microsoft separately publishes **Microsoft Purview Suite for Business Premium** and a combined **Microsoft Defender and Purview Suites for Business Premium**. The combined SKU is the BP-tier equivalent of the "near-E5 build" motion.
- **Pair with [[Microsoft Purview Suite|E5 Compliance]] motion:** the two $12 packs together (Security + Compliance) give E3 customers feature parity with M365 E5 minus Power BI Pro and Teams Phone. Always quote the pair when the customer's interest is "more security/compliance" — splitting them rarely makes sense. **At BP tier**, the equivalent motion is the combined **Microsoft Defender and Purview Suites for Business Premium** SKU.

## Step-up paths

- ⬆ [[Microsoft 365 E5]] — full bundle (E3 + E5 Security + E5 Compliance equivalents + [[Power BI Pro]] + [[Teams Phone]])
- ⬆ [[Microsoft 365 E7]] (Frontier) — adds [[Microsoft 365 Copilot]] + [[Microsoft Agent 365]] + [[Entra Suite]] on top of E5

## Compatible add-ons

- 🎫 [[Microsoft Purview Suite]] — the natural pair; together they give E3 customers near-E5 posture
- 🎫 [[Microsoft 365 Copilot]] — E5 Security is a strong Copilot foundation (governance + Defender XDR for AI exposure)
- 🎫 [[Microsoft Agent 365]] — pairs with [[Microsoft Defender for Cloud Apps]] for agent-discovery / shadow-AI use cases
- 🎫 [[Entra Suite]] — extends [[Microsoft Entra ID P2|Entra ID P2]] with SSE / [[Entra Internet Access]] / [[Entra Private Access]]
- 🎫 [[Intune Suite]] — endpoint mgmt depth pairs naturally with [[Microsoft Defender for Endpoint]] P2
- 🎫 [[Microsoft Security Copilot]] — SOC analyst layer on top of [[Microsoft Defender XDR|Defender XDR]] data

## Bundled in

- ✅ [[Microsoft 365 E5]] — all E5 Security components are included in M365 E5
- ✅ [[Microsoft 365 E7]] (Frontier Suite) — includes M365 E5, therefore includes E5 Security

## Includes (licenses)

- [[Microsoft Defender for Office 365 Plan 2]] — full anti-phishing investigation surface; also separately quotable as a $5 add-on

## Includes (products)

- [[Microsoft Defender for Endpoint]] (Plan 2 — adds [[Automated Investigation and Response|AIR]], Threat & Vulnerability Management, advanced hunting, live response)
- [[Microsoft Defender for Office 365]] (Plan 2 — adds [[Threat Explorer]], [[Attack Simulation Training]], Campaign Views)
- [[Microsoft Defender for Identity]] (on-prem AD signal correlation into [[Microsoft Defender XDR|Defender XDR]])
- [[Microsoft Defender for Cloud Apps]] (CASB — full SaaS discovery + governance, beyond EMS E3's Discovery-only tier)
- [[Microsoft Entra ID]] (P2 tier — formerly Azure AD Premium P2)
- [[Microsoft Defender XDR]] portal entitlement (correlation across the four Defenders)

## Includes (key features)

- [[Microsoft Entra ID P2]] — [[Identity Protection]] (risk-based Conditional Access), [[Privileged Identity Management]] (just-in-time admin elevation), [[Access Reviews]]
- [[Automated Investigation and Response]] (cross-product, via Defender XDR)
- [[Threat Explorer]] / [[Attack Simulation Training]]
- **Not included:** Endpoint DLP (that's Microsoft Purview Suite), Insider Risk (Purview Suite), Premium eDiscovery (Purview Suite), Power BI Pro, Teams Phone (those are M365 E5 standalone)

## Best for

- E3 customers wanting full [[Microsoft Defender XDR|Defender XDR]] without committing to a full E5 step-up
- Customers piloting a near-E5 posture before consolidating onto M365 E5 at next renewal
- Compliance-light orgs (security needs > compliance needs) — pair with [[Microsoft Purview Suite|E5 Compliance]] only when regulatory drivers exist

## External links

- [Microsoft 365 security & compliance licensing guidance (Microsoft Learn)](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-365-security-compliance-licensing-guidance) — authoritative source for prerequisite and component eligibility
- [Microsoft 365 service descriptions (Microsoft Learn)](https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-service-descriptions-technet-library)
- [Defender for Endpoint licensing requirements](https://learn.microsoft.com/en-us/defender-endpoint/minimum-requirements)
- [Microsoft Entra ID pricing](https://www.microsoft.com/en-us/security/business/microsoft-entra-pricing)
