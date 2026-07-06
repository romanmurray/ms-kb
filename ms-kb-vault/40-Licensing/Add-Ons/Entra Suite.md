---
type: license
suite: Security
sku-family: Entra
price-usd: 12.00
billing: per-user-per-month
aliases: [Entra Suite license, Microsoft Entra Suite license]
prerequisites:
  - "[[Microsoft Entra ID]]"
includes-products:
  - "[[Microsoft Entra Suite]]"
  - "[[Entra Internet Access]]"
  - "[[Entra Private Access]]"
  - "[[Entra ID Governance]]"
  - "[[Microsoft Entra Verified ID]]"
includes-features:
  - "[[Microsoft Entra ID P2]]"
  - "[[Identity Protection]]"
  - "[[Privileged Identity Management]]"
  - "[[Access Reviews]]"
best-for-roles:
  - "[[IT Administrator]]"
  - "[[Security Analyst]]"
compatible-addons:
  - "[[Microsoft 365 Copilot]]"
  - "[[Microsoft Agent 365]]"
  - "[[Microsoft Defender Suite]]"
step-up:
  - "[[Microsoft 365 E7]]"
tags: [license, addon, entra, identity, sse, ztna]
url: https://www.microsoft.com/en-us/security/business/microsoft-entra-suite
---

# Entra Suite (license)

> $12/user/month bundle: [[Entra Internet Access]] (SWG) + [[Entra Private Access]] (ZTNA, replaces VPN) + [[Entra ID Governance]] + [[Microsoft Entra Verified ID|Verified ID]] + [[Microsoft Entra ID P2|Entra ID P2]] use rights. Microsoft's Security Service Edge (SSE) play.
>
> See the [[Microsoft Entra Suite|Entra Suite product note]] for what each component does and the broader Entra family context.

**Price:** $12.00 /user/month (annual commitment) — **held flat in the July 1, 2026 round**. Entra Suite itself was not in Microsoft's Dec 4, 2025 / Feb 16, 2026 announcements, though its underlying tier SKUs [[Microsoft Entra ID P1]] (now $7) and [[Microsoft Entra ID P2]] (now $10) both rose in the same round — which narrows the P2-to-Suite delta to $2.
**Add-on SKU for P2 customers:** "Microsoft Entra Suite Add-on for Microsoft Entra ID P2 (User SL)" — separate published SKU in EAEASSCE / MPSA / OVOVS / MCA Product Terms April 13, 2026 — for customers who already have Entra ID P2 entitlement (M365 E5, EMS E5, Entra ID P2 standalone). Saves the duplicate P2 entitlement embedded in the base Suite SKU; quote this variant whenever the base SKU has M365 E5 or EMS E5 underneath.
**FLW variant:** "Microsoft Entra Suite FLW (User SL)" published for frontline workers — pairs with M365 F1 / F3.
**Prerequisites:** [[Microsoft Entra ID]] P1 minimum (any base SKU including [[Microsoft Entra ID P1]] qualifies — most M365 enterprise/Business Premium customers already have this); per Microsoft's pricing page: "The Entra Suite requires a subscription to Microsoft Entra ID P1 or a package that includes Microsoft Entra ID P1."
**Channels:** CSP/NCE, MPSA, EA (+EAS, SCE), MCA-E, OVOVS, Web Direct. Academic variant ("Microsoft Entra Suite for EDU") in EES.
**Cross-agreement notes:** All four Entra Suite variants (base, Add-on for P2, FLW, FLW Add-on for F2) carry "Additional Product" attribute in EAEASSCE / MPSA Availability tables — meaning they sit outside the base Online Services bucket and require explicit attach. Component services (Entra Internet Access, Private Access, ID Governance) also publish standalone in MCA / EAEASSCE / MPSA / OVOVS — useful when customers want only one component rather than the full Suite. **Bundled-in detection:** Entra Suite is a headline component of [[Microsoft 365 E7]] — M365 E7 customers already have full Suite entitlement.

## VAR positioning

- **Step-up motion:** Entra Suite → bundled in [[Microsoft 365 E7]] (Frontier). Customers buying Entra Suite at $12 plus [[Microsoft 365 E5]] at $60 = $72; M365 E7 at $99 includes both **plus** [[Microsoft 365 Copilot]] ($30) **plus** [[Microsoft Agent 365]] ($15) — total à-la-carte ~$117 vs E7 $99 = ~15% saving. **Lead with E7** for any customer interested in Entra Suite + Copilot + Agent governance simultaneously.
- **Common misconception:** customers think Entra Suite = "Entra ID P2." It's not — **Entra Suite is FOUR additional product lines on top of Entra ID P2** ([[Entra Internet Access|Internet Access]], [[Entra Private Access|Private Access]], [[Entra ID Governance|ID Governance]], [[Microsoft Entra Verified ID|Verified ID]]). [[Microsoft Entra ID P2|Entra ID P2]] alone ($10/u/mo standalone — $3 over P1's $7) is a different SKU. Don't confuse the two on a quote.
- **Quote the Add-on for P2 SKU when the base has P2 already.** M365 E5 and EMS E5 already include Entra ID P2 entitlement. Buying the base Entra Suite SKU on top of M365 E5 means paying twice for P2. The "Microsoft Entra Suite Add-on for Microsoft Entra ID P2" SKU exists for exactly this scenario — same four product lines (Internet Access / Private Access / ID Governance / Verified ID) without the duplicate P2 entitlement. Microsoft's consumer pricing page lists only the base $12 SKU — partners need to know the Add-on variant exists in Product Terms.
- **Competitive vs Zscaler ZIA + ZPA + Okta Identity Governance:** the SSE space is the most contested in modern enterprise security. Zscaler (ZIA + ZPA) runs $7-10/user/month each = $14-20/user; add Okta IGA at $5-15/user = $19-35/user total. Entra Suite at $12 is dramatically cheaper, with native [[Microsoft Entra ID|Entra ID]] integration. The catch: Microsoft's SSE product depth (Internet Access, Private Access) is **newer and less mature** than Zscaler. Win on price + integration; lose on feature parity for very large enterprises with mature SSE programs.
- **VPN-replacement motion:** the strongest single use case. Customers replacing legacy VPN (Cisco AnyConnect, Palo Alto GlobalProtect) with [[Entra Private Access]] (ZTNA) get a Conditional-Access-driven private-app reach without the VPN concentrator overhead. Pair with [[Entra Internet Access]] for full SSE coverage. This is the most repeatable Entra Suite deal pattern in 2026.

## Step-up paths

- ⬆ Bundled in [[Microsoft 365 E7]] (Frontier Suite) — adds [[Microsoft 365 Copilot]] + [[Microsoft Agent 365]] + full M365 E5 base

## Compatible add-ons

- 🎫 [[Microsoft 365 Copilot]] — Copilot's grounding benefits from Entra ID P2's [[Identity Protection|risk signals]]
- 🎫 [[Microsoft Agent 365]] — agent identity governance pairs with [[Entra ID Governance]]
- 🎫 [[Microsoft Defender Suite]] — full [[Microsoft Defender XDR|Defender XDR]] for the broader security posture

## Bundled in

- ✅ [[Microsoft 365 E7]] (Frontier Suite) — Entra Suite is one of the four headline Frontier components

## Includes (products)

- [[Microsoft Entra Suite]] (the product family — see product note for component-level detail)
- [[Entra Internet Access]] (Secure Web Gateway / SWG with Conditional Access)
- [[Entra Private Access]] (ZTNA — replaces traditional VPN with per-app, Conditional-Access-gated reach)
- [[Entra ID Governance]] (lifecycle workflows, access reviews, entitlement management)
- [[Microsoft Entra Verified ID]] (decentralized verifiable credentials)

## Includes (key features)

- [[Microsoft Entra ID P2]] use rights (if not already on a P2-included base)
- [[Identity Protection]] (risk-based [[Conditional Access]])
- [[Privileged Identity Management]] (PIM — just-in-time admin elevation)
- [[Access Reviews]]
- ZTNA per-app private reach via Entra Private Access
- SWG / branch internet egress via Entra Internet Access

## Best for

- Roles: [[IT Administrator]], [[Security Analyst]]
- Org pattern: enterprises consolidating SSE / replacing legacy VPN
- Identity-mature orgs ready to operationalize ID Governance lifecycle workflows

## External links

- [Microsoft Entra Suite product page](https://www.microsoft.com/en-us/security/business/microsoft-entra-suite)
- [Microsoft Entra service description (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/fundamentals/whatis)
- [Microsoft Entra pricing](https://www.microsoft.com/en-us/security/business/microsoft-entra-pricing)
