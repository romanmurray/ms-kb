---
type: product
suite: Security
category: identity
status: ga
pillars: [EMS, Security]
deployment-model: [cloud]
in-skus: [Entra-Suite]
aliases: [Entra Suite, Microsoft Entra Suite product]
part-of:
  - "[[Microsoft Security]]"
related:
  - "[[Microsoft Entra ID]]"
  - "[[Entra Suite]]"
  - "[[Entra Internet Access]]"
  - "[[Entra Private Access]]"
  - "[[Entra ID Governance]]"
  - "[[Microsoft Entra Verified ID]]"
  - "[[Microsoft 365 E7]]"
tags: [product, security, identity, bundle, sse, ztna]
url: https://www.microsoft.com/en-us/security/business/microsoft-entra-suite
---

# Microsoft Entra Suite

> **Microsoft's Security Service Edge (SSE) + identity-governance bundle.** Five components on top of [[Microsoft Entra ID]] P2 use rights: [[Entra Internet Access]] (Secure Web Gateway), [[Entra Private Access]] (ZTNA — the VPN-replacement story), [[Entra ID Governance]] (identity lifecycle + access reviews), [[Microsoft Entra Verified ID]] (decentralized verifiable credentials), and [[Microsoft Entra ID P2]] entitlement. Sold as a $12/user/month Plan-1-add-on (see [[Entra Suite]] for current price + licensing detail). Bundled into [[Microsoft 365 E7]]. Distinct from Entra ID P2 alone — Entra Suite **adds four product lines on top of P2**, it isn't another name for P2.

## What it is

Entra Suite consolidates Microsoft's SSE and identity-governance push into one license SKU. The strategic shape: as customers Zero-Trust their network and modernize identity, the standalone product menu (Entra ID P2, ID Governance, Internet Access, Private Access, Verified ID) sprawled into 4-5 separate per-user attaches. The Suite collapses the modern-identity and SSE story into a single line item — VPN replacement, SWG, access governance, and verifiable credentials all in the same SKU.

The five components serve different but adjacent needs:

- **Network-side modernization** — Internet Access (SWG, web filtering, branch egress) + Private Access (ZTNA, per-app private reach replacing legacy VPN). Together these are Microsoft's SSE.
- **Identity-side modernization** — ID Governance (lifecycle workflows, access reviews, entitlement management) + Verified ID (decentralized credentials, e.g. employee-issued or partner-issued verifiable claims).
- **The risk + Conditional Access foundation** — [[Microsoft Entra ID P2]] entitlement (Identity Protection, PIM, Access Reviews). Required for the SSE story to do meaningful Conditional Access decisions.

The deal pattern that closes most consistently in 2026 is **VPN replacement via Private Access**, with the rest of the Suite included. SSE-centric procurement tends to lead with that conversation and pull in the identity-governance value as a secondary benefit.

## Components

| Component | What it does | Standalone $/u/mo | In Suite |
|---|---|---|---|
| **[[Microsoft Entra ID P2]]** | Identity Protection (risk-based CA), PIM (just-in-time admin elevation), Access Reviews | ~$9 (~$3 over P1's $6) | ✓ use rights included |
| **[[Entra Internet Access]]** | Secure Web Gateway with Conditional Access — web filtering, branch internet egress, MS365-traffic acceleration | Standalone published in MCA / EAEASSCE | ✓ |
| **[[Entra Private Access]]** | ZTNA — per-app private reach via Conditional Access, replaces legacy VPN concentrator + Application Proxy at scale | Standalone published in MCA / EAEASSCE | ✓ |
| **[[Entra ID Governance]]** | Lifecycle workflows (joiner / mover / leaver), access reviews, entitlement management, separation-of-duties | Standalone in MCA / EAEASSCE | ✓ |
| **[[Microsoft Entra Verified ID]]** | Decentralized verifiable credentials (W3C Verifiable Credentials standard) for employee, partner, customer identity claims | Free for issuance; some patterns metered | ✓ |

**Component services also publish standalone in MCA / EAEASSCE / MPSA / OVOVS.** Customers needing only one component can buy à la carte rather than the full Suite. The Suite math wins when 2-3+ components are needed.

## Where it surfaces

- **Microsoft Entra admin center** (`entra.microsoft.com`) — the unified admin surface for every Entra product including Suite components. Internet Access, Private Access, ID Governance, and Verified ID each have their own admin sections; component visibility tracks license activation
- **Microsoft Defender portal** — Entra ID Protection, ID Governance signals, and Internet Access / Private Access user activity feed XDR incidents
- **Endpoint clients** — Internet Access + Private Access require the Global Secure Access client (Windows / Mac / iOS / Android); some scenarios use a remote-network connector instead of per-device clients
- **Microsoft Authenticator** — credential surface for Verified ID issuance and presentation
- **Microsoft Graph API** — every component has Graph surfaces for automation; ID Governance lifecycle workflows, Verified ID issuance, and Conditional Access policies are all programmable

## Cost model

Pricing detail and current dollar figures live in the [[Entra Suite]] license note. Key shape:

- **Bundle price ~$12 / user / month** (annual commitment) as a Plan-1 add-on. **Unchanged in the July 2026 update** — Entra Suite was not in Microsoft's December 4, 2025 packaging announcement nor the February 16, 2026 expansion (which added Frontline / Business / standalones / Government / Nonprofit but did not touch Entra Suite)
- **Add-on for P2 SKU** — *"Microsoft Entra Suite Add-on for Microsoft Entra ID P2 (User SL)"* — separately published SKU for customers who already have Entra ID P2 entitlement (M365 E5, EMS E5, Entra ID P2 standalone). Avoids paying twice for P2. **Quote this variant whenever M365 E5 / EMS E5 is the base** — Microsoft's consumer pricing page lists only the $12 base SKU, but the Add-on variant exists in Product Terms
- **Frontline Worker variant** ("Microsoft Entra Suite FLW") for [[Microsoft 365 F1]] / [[Microsoft 365 F3]]
- **Bundled in [[Microsoft 365 E7]]** — E7 customers already have full Suite entitlement; don't double-attach
- **Channels** — CSP/NCE, MPSA, EA (+EAS, SCE), MCA-E, OVOVS, Web Direct. Academic variant ("Microsoft Entra Suite for EDU") in EES
- **Prerequisites** — [[Microsoft Entra ID]] P1 minimum (any base SKU including P1 qualifies; most M365 enterprise / Business Premium customers already have this)

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Entra Suite** (this note — the product/bundle) | Bundle of 4 product lines + Entra ID P2 use rights on top of Entra ID P1 | [[Microsoft Entra ID]] P2 | **Entra Suite is FOUR additional product lines on top of P2.** P2 alone gives Identity Protection + PIM + Access Reviews; Entra Suite adds Internet Access + Private Access + ID Governance + Verified ID on top of that. The most-common Entra Suite quote misconception. |
| **[[Entra Suite]]** (the license SKU) | $12/u/mo SKU (or ~$8 Add-on for P2 variant) | Microsoft Entra Suite (this product note) | Same thing, two notes. License note has price + channel + cross-agreement detail; product note (this one) has capability + positioning detail. Per `feedback_product_license_naming_disambiguation`. |
| **[[Microsoft Entra ID]] P2 (standalone)** | Identity Protection + PIM + Access Reviews | Entra Suite | P2 ⊂ Entra Suite. P2 alone is the *risk + governance foundation*; Entra Suite *adds the SSE + ID Governance product lines on top*. Two different price points, two different scopes. Customers asking *"do we need P2 or Suite?"* mean *"do we need the SSE + ID Governance product lines?"* — that's the scoping question. |
| **Individual Entra Suite components** | Internet Access / Private Access / ID Governance / Verified ID each sold standalone | Entra Suite | Buy individually if 1 component is needed (e.g. ID-Governance-only deployment). Buy Suite at 2-3+ components. The most-common single-component sale is **[[Entra Private Access]]** for VPN replacement when the customer doesn't yet need the rest of the Suite. |
| **[[Microsoft 365 E7]]** | Frontier Suite — M365 E5 + Copilot + Agent 365 + Entra Suite | Entra Suite | Entra Suite is *bundled inside* M365 E7. E7 customers already have Suite entitlement — don't double-attach. The E7 step-up is the right path when Copilot + Agent 365 + Entra Suite are all in scope. |
| **Zscaler ZIA + ZPA / Netskope SSE / Palo Alto Prisma Access / Cisco Secure Connect** | SSE + ZTNA competitors | Entra Suite | Direct competitors. Zscaler is the SSE incumbent in large enterprises; Netskope strong in CASB-led shops; Palo Alto in customers already deep in Prisma / Cortex. Entra Suite wins on **price + native Entra ID integration + bundle economics with E5 / E7**; loses on **product depth at the very top end** — Microsoft's SSE products are newer and less mature than Zscaler / Netskope for very large enterprises with mature SSE programs. |
| **Okta Identity Governance / SailPoint IdentityNow / Saviynt** | Identity-governance competitors | Entra Suite | Direct competitors for the ID Governance component. Okta IGA wins where the customer is Okta-shop for primary identity; SailPoint + Saviynt win in regulated finance / government with mature IGA programs. Entra Suite wins where the customer is already Entra ID — native integration, no separate identity bridge to maintain. |
| **Cisco AnyConnect / Palo Alto GlobalProtect / Pulse Secure / Fortinet FortiGate VPN** | Legacy VPN concentrators | Entra Suite Private Access | The replacement target. Customers running these for remote-access VPN are the primary Private Access conversation. Migration is multi-quarter (per-app config, identity-source unification, network-architecture rework) but the end-state economics + security posture both improve. |

**Rule of thumb:** if the question is *"VPN replacement + modern SWG + identity governance"* → Entra Suite. If it's *"just identity risk + admin elevation"* → Entra ID P2 alone. If it's *"single capability"* (e.g. only ZTNA, only ID Governance) → standalone component. If Copilot + Agent 365 are also in scope → step up to M365 E7.

## Recommended companions

- **[[Microsoft Entra ID]]** — P1 minimum is required as the substrate; most enterprise base SKUs already include this
- **[[Microsoft 365 E5]]** — quote the **Add-on for P2** Suite variant; E5 already has Entra ID P2 entitlement
- **[[Microsoft 365 E7]]** — Entra Suite is bundled; the cleanest path when Copilot + Agent 365 are also in scope
- **[[Microsoft Defender XDR]]** — Internet Access + Private Access + ID Governance signals feed XDR incidents
- **[[Microsoft Defender Suite]]** — security-side complement to Entra Suite's identity-side
- **[[Microsoft Intune Suite]]** — endpoint-management complement; device-compliance feeds Conditional Access policies that gate Internet Access + Private Access
- **[[Microsoft 365 Copilot]]** — Copilot's grounding benefits from Entra ID P2 risk signals + ID Governance lifecycle data
- **[[Microsoft Agent 365]]** — agent identity governance pairs with Entra ID Governance for the agents-as-identities story

## VAR positioning

- **The VPN-replacement motion is the strongest single use case.** Customers replacing legacy VPN (Cisco AnyConnect, Palo Alto GlobalProtect, Pulse, Fortinet) with [[Entra Private Access]] get Conditional-Access-driven per-app private reach without VPN concentrator overhead. Pair with [[Entra Internet Access]] for full SSE coverage. This is the most repeatable 2026 Entra Suite deal pattern. Lead every Suite conversation with *"what does your remote-access VPN look like today?"*
- **Entra Suite ≠ Entra ID P2.** The most-common quote misconception. Walk customers through the Suite-equals-P2-plus-four-product-lines framing every time. Customers conflating the two end up either underbuying (paying for Suite, expecting only P2 features) or overbuying (paying for Suite, expecting it to come with M365 E5 — it doesn't, except as Add-on-for-P2).
- **Quote the Add-on for P2 SKU when the base has P2 already.** M365 E5 + EMS E5 already include Entra ID P2 entitlement. Buying the base Entra Suite SKU on top means paying twice for P2. The *"Microsoft Entra Suite Add-on for Microsoft Entra ID P2"* SKU exists for exactly this scenario — same four product lines without the duplicate P2. **Microsoft's consumer pricing page lists only the $12 base SKU; partners need to know the Add-on variant exists in Product Terms** (saves the customer ~$3-4/u/mo).
- **M365 E7 step-up math.** Customers buying Entra Suite at $12 + M365 E5 at $60 pay $72/u/mo. M365 E7 at $99/u/mo includes both **plus** [[Microsoft 365 Copilot]] ($30) **plus** [[Microsoft Agent 365]] ($15) — total à-la-carte ~$117 vs E7 $99 = ~15% saving. **Lead with E7** for any customer interested in Entra Suite + Copilot + Agent governance simultaneously.
- **SSE competitive landscape.**
  - **Zscaler (ZIA + ZPA)** — SSE incumbent in large enterprises. ZIA + ZPA stitched together typically $14-20/user/month. Entra Suite at $12 is dramatically cheaper. Microsoft loses on product depth at the very top end (very large enterprises with mature SSE programs); wins on bundle economics + native Entra ID integration + the M365 E7 step-up path.
  - **Netskope SSE** — strong in CASB-led shops. Microsoft wins where the customer is Microsoft-stack-heavy and the SSE conversation is consolidation-led, not best-of-breed-CASB-led.
  - **Palo Alto Prisma Access + Prisma SD-WAN** — wins in customers already deep in Palo Alto for next-gen firewall + Cortex. Microsoft is the harder sell into Palo Alto-shop accounts unless cost pressure is acute.
  - **Cisco Secure Connect / Cisco+ Secure Connect** — wins in Cisco networking accounts. Microsoft wins where the customer is consolidating off Cisco for cost / cloud-modernization reasons.
- **ID Governance competitive landscape.**
  - **Okta Identity Governance** — direct competitor in Okta-shop accounts. Microsoft wins on Entra-native integration + bundle pricing; loses where Okta is already the primary identity source and the customer doesn't want to replatform.
  - **SailPoint IdentityNow / Saviynt** — mature IGA platforms in regulated finance / government. Microsoft's ID Governance is competitive for *new* IGA programs; loses against incumbent SailPoint / Saviynt deployments at the very top end of regulated environments.
- **Verified ID is mostly future value.** Decentralized verifiable credentials (W3C standard) are still early-adopter territory in commercial deployments. Don't lead with Verified ID in the pitch — lead with VPN replacement + SWG + ID Governance, position Verified ID as included-future-value. Customers asking specifically about Verified ID are usually doing partner / contractor / customer-onboarding scenarios.
- **Component-standalone motion when Suite is overkill.** A customer who only needs ZTNA buys [[Entra Private Access]] standalone. A customer who only needs ID Governance buys [[Entra ID Governance]] standalone. The Suite math wins at 2-3+ components — under that, standalone is cheaper and cleaner.
- **Frontline Worker variant exists** — *"Microsoft Entra Suite FLW (User SL)"* for frontline-licensed users. Often missed in initial quotes when an account has a frontline cohort.

## Talking points

- **Five components**: Entra ID P2 use rights + Internet Access + Private Access + ID Governance + Verified ID. **Not** another name for Entra ID P2 — Suite *adds* four product lines on top.
- **$12/u/mo Plan-1 add-on** (see [[Entra Suite]] license note for current detail). **Unchanged in the July 2026 update.**
- **Add-on for P2 SKU** — separately published variant that strips the duplicate P2 entitlement; quote whenever M365 E5 / EMS E5 is the base.
- **Frontline Worker variant** — *Microsoft Entra Suite FLW* for F1 / F3 deployments.
- **Bundled in [[Microsoft 365 E7]]** — Frontier Suite includes Entra Suite plus Copilot + Agent 365 + M365 E5 base.
- **VPN-replacement motion is the lead use case** — Private Access ZTNA replacing legacy VPN concentrators is the most repeatable Entra Suite deal pattern in 2026.
- **SSE competitors:** Zscaler (ZIA + ZPA $14-20/user), Netskope, Palo Alto Prisma Access, Cisco Secure Connect. Entra Suite wins on price + Entra-native integration; loses on product depth at the top end.
- **IGA competitors:** Okta IGA, SailPoint, Saviynt. Entra Suite wins in Entra-shop accounts; loses against mature SailPoint / Saviynt deployments.
- **Verified ID is mostly future value** — don't lead with it. Lead with VPN replacement + SWG + ID Governance.
- **Component-standalone motion** — single-component buyers (just ZTNA, just IGA) buy standalone, not Suite. Suite math wins at 2-3+ components.

## Related

- [[Microsoft Entra ID]] — P1 substrate; the Suite extends Entra ID P2 entitlement plus four product lines
- [[Entra Suite]] — license note with price + channel + cross-agreement detail
- [[Entra Internet Access]] — Secure Web Gateway component
- [[Entra Private Access]] — ZTNA component; the VPN-replacement story
- [[Entra ID Governance]] — lifecycle / access-review / entitlement-management component
- [[Microsoft Entra Verified ID]] — decentralized verifiable credentials component
- [[Microsoft 365 E7]] — Frontier Suite that bundles Entra Suite + Copilot + Agent 365

## External links

- [Microsoft Entra Suite product page](https://www.microsoft.com/en-us/security/business/microsoft-entra-suite)
- [Microsoft Entra service description (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/fundamentals/whatis)
- [Microsoft Entra pricing](https://www.microsoft.com/en-us/security/business/microsoft-entra-pricing)
- [Get started with Entra Internet Access (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/global-secure-access/concept-internet-access)
- [Get started with Entra Private Access (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/global-secure-access/concept-private-access)
