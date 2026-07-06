---
type: license
suite: Security
sku-family: Intune
price-usd: 10.00
billing: per-user-per-month
aliases: [Intune Suite license, Microsoft Intune Suite license]
prerequisites:
  - "[[Microsoft Intune]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
includes-products:
  - "[[Microsoft Intune Suite]]"
best-for-roles:
  - "[[IT Administrator]]"
compatible-addons:
  - "[[Microsoft Defender Suite]]"
  - "[[Entra Suite]]"
tags: [license, addon, intune, endpoint]
url: https://www.microsoft.com/en-us/security/business/microsoft-intune-suite
---

# Intune Suite (license)

> $10/user/month bundle of [[Microsoft Intune|Intune]] advanced add-ons: Endpoint Privilege Management, Remote Help, Advanced Endpoint Analytics, Specialty Device Management, Enterprise App Management, Microsoft Cloud PKI, Microsoft Tunnel for MAM. Five components also sold standalone; three are Suite-or-Plan-2-only. **Mobile Threat Defense is not in the Suite** — it works with base Intune.
>
> See the [[Microsoft Intune Suite|Intune Suite product note]] for component-level descriptions.

**Price:** $10.00 /user/month (annual commitment) — standalone SKU price unchanged in the July 2026 round, but **several Suite components were bundled into [[Microsoft 365 E3]] and [[Microsoft 365 E5]] on July 1, 2026** (per Microsoft's [Dec 4, 2025 packaging announcement](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates)). The standalone Suite at $10 continues to be sold per Microsoft's FAQ — but its value shrank for E3 / E5 customers, who now get most of what they were paying for in the base SKU.
**Prerequisites:** any base SKU that includes [[Microsoft Intune]] entitlement — [[Microsoft 365 Business Premium]] / [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / standalone [[Microsoft Intune Plan 1]] ($8/u/mo); EMS E3 / E5 also qualify since they include Intune Plan 1.
**FLW variant:** "Microsoft Intune Suite Frontline Worker (User SL)" published for frontline-licensed users — pairs with M365 F1 / F3.
**Channels:** CSP/NCE, MPSA, EA (+EAS, SCE), MCA-E, OVOVS, Web Direct. Academic variants in EES.
**Component standalone pricing (per Microsoft Intune pricing page, April 2026):** **Remote Help $3.50** /u/mo · **Endpoint Privilege Management $3.00** /u/mo · **Advanced Analytics $5.00** /u/mo · **Enterprise App Management $2.00** /u/mo · **Microsoft Cloud PKI $2.00** /u/mo · **Intune Plan 2 $4.00** /u/mo (Plan 1 add-on with Tunnel for MAM, Specialty Devices). Microsoft Tunnel for MAM is included with Plan 2 / Suite, not separately listed standalone. Mobile Threat Defense is not in the Suite — it is a connector capability available with base Intune. **Suite math:** all six bundled components à la carte = ~$19.50/u/mo; the $10 Suite is a 49% discount when 4+ components are needed.
**Cross-agreement notes:** Intune Suite (User SL) and Intune Suite Frontline Worker (User SL) carry "Additional Product" attribute in EAEASSCE / MPSA Availability tables. Component standalone SKUs (Remote Help, EPM, Cloud PKI, Advanced Analytics, Enterprise App Management, Plan 1 Add-on, Plan 2) all publish individually in EAEASSCE / MPSA / OVOVS / MCA per Product Terms April 13, 2026. **The full Suite is not bundled in any base SKU** — but component-level bundling into M365 E3 / E5 took effect July 1, 2026 (see VAR positioning).

## VAR positioning

- **Step-up motion (lateral, not vertical):** Intune Suite is the top of its lane — there's no higher per-user Intune SKU. The "step-up" question is **which components do you need bundled vs standalone**. If a customer needs 2+ Intune Suite components, the Suite at $10 beats stitching individuals (Remote Help $3.50 + EPM $3.00 + Cloud PKI $2 = $8.50 — close to Suite price; Remote Help + EPM + EAM + Cloud PKI = $10.50 — already over Suite). 3+ components = always quote the Suite.
- **Common misconception:** customers think the Suite is "everything for Intune." It's not — base Intune (in [[Microsoft 365 Business Premium|BP]] / [[Microsoft 365 E3|E3]] / [[Microsoft 365 E5|E5]]) covers MDM/MAM, Conditional Access integration, Autopilot, and policy management. The **Suite adds advanced capabilities** that aren't in base Intune: privilege elevation, remote tech support, deep analytics, certificate authority. Don't oversell — most SMB / mid-market customers only need 1-2 components.
- **Competitive vs CyberArk EPM + ScreenConnect + Sectigo PKI + Tanium endpoint analytics:** the stitched best-of-breed alternative runs $30-60/user/month across four vendors. Intune Suite at $10 is dramatically cheaper, with single-pane Intune admin. **The catch:** depth — CyberArk EPM is more mature than Intune EPM for high-privilege environments; Tanium has deeper endpoint analytics. Win on integration cost; lose on per-product depth for heavily regulated / highly-privileged-user environments.
- **Single-component motion (most common):** the most popular standalone is **[[Remote Help]]** ($3.50/u/mo) — replaces ScreenConnect / TeamViewer for tech-support sessions, with Intune-native authentication. Sell standalone Remote Help to customers who don't need the rest of the Suite. **EPM at $3.00** and **Microsoft Cloud PKI at $2.00** are the next two most-quoted standalone components — Cloud PKI specifically for AD CS modernization wedge.
- **July 2026 packaging shift:** M365 E3 and E5 customers were the primary Intune Suite attach audience. Since July 1, 2026, [[Microsoft 365 E3]] includes Remote Help, Advanced Endpoint Analytics, and Intune Plan 2 capabilities (Tunnel for MAM, Specialty Device Management); [[Microsoft 365 E5]] includes those plus full Endpoint Privilege Management, Enterprise App Management, and Microsoft Cloud PKI. **Remaining standalone-attach value is narrow:** M365 Business Premium customers (no bundling announced), Intune Plan 1 standalone customers, E3 customers needing the E5-tier components.

## Step-up paths

- No vertical step-up — Intune Suite is the top of its per-user lane
- Component standalone: each Suite component (Remote Help, EPM, Cloud PKI, EPA, Enterprise App Management, Specialty Devices) sold individually if Suite is overkill

## Compatible add-ons

- 🎫 [[Microsoft Defender Suite]] — pairs Intune Suite endpoint depth with [[Microsoft Defender for Endpoint|MDE]] P2 + full [[Microsoft Defender XDR|Defender XDR]]
- 🎫 [[Entra Suite]] — identity governance + ZTNA pairs with endpoint privilege control

## Bundled in

- ❌ Not bundled **as a whole Suite** in any base SKU, including [[Microsoft 365 E5]] / [[Microsoft 365 E7|E7]]. Always a separate per-user attach if you want the full set.
- ➕ **Since July 1, 2026 (component-level bundling):** [[Microsoft 365 E3]] includes Intune Remote Help, Advanced Endpoint Analytics, and Intune Plan 2 capabilities. [[Microsoft 365 E5]] includes those plus full Endpoint Privilege Management, Enterprise App Management, and Microsoft Cloud PKI. [[Microsoft 365 E7]] inherits via E5. Standalone Intune Suite SKU remains purchasable per Microsoft's FAQ.
- (Before July 2026, E7 included [[Microsoft 365 Copilot]] + [[Microsoft Agent 365]] + [[Entra Suite]] but **not** Intune Suite — a common quoting trap. Since July 2026 most Suite components flow in via E5, so the trap has narrowed.)

## Includes (products)

- [[Microsoft Intune Suite]] (the product family — see product note for component-level detail)

## Includes (key features)

- **Endpoint Privilege Management (EPM)** — request-and-elevate workflows for standard users running admin-required apps
- **Remote Help** — Intune-native remote tech support sessions (Windows, macOS, mobile)
- **Advanced Endpoint Analytics (EPA)** — deeper signal beyond base Intune (anomaly detection, performance forecasting)
- **Specialty Device Management** — Apple Volume Purchase Program, AVD, Windows 365 device patterns
- **Enterprise App Management** — patch + update orchestration for third-party Win32 apps
- **Microsoft Cloud PKI** — managed certificate authority replacing on-prem Microsoft AD CS
- **Microsoft Tunnel for MAM** — VPN-less access to private resources from MAM-enrolled mobile apps

## Best for

- Roles: [[IT Administrator]] (specifically endpoint engineering / desktop ops teams)
- Org pattern: customers replacing 2+ point endpoint tools (CyberArk + ScreenConnect + Sectigo PKI etc.) with a single Intune-integrated stack
- Microsoft Cloud PKI is a particularly strong wedge for AD CS modernization projects

## External links

- [Microsoft Intune Suite product page](https://www.microsoft.com/en-us/security/business/microsoft-intune-suite)
- [Intune Suite add-ons (Microsoft Learn)](https://learn.microsoft.com/en-us/mem/intune/fundamentals/intune-add-ons)
- [Microsoft Intune service description (Microsoft Learn)](https://learn.microsoft.com/en-us/intune/intune-service/fundamentals/microsoft-intune-service-description)
