---
type: product
suite: Security
category: device-management
status: ga
pillars: [Security]
deployment-model: [cloud]
in-skus: [Intune-Suite, M365-E5]
aliases: [Intune Suite, Microsoft Intune Suite product]
part-of:
  - "[[Microsoft Security]]"
related:
  - "[[Microsoft Intune]]"
  - "[[Intune Suite]]"
  - "[[Microsoft Defender for Endpoint]]"
  - "[[Microsoft Defender XDR]]"
  - "[[Endpoint Privilege Management]]"
  - "[[Remote Help]]"
  - "[[Microsoft Cloud PKI]]"
  - "[[Mobile Threat Defense]]"
tags: [product, security, intune, bundle]
url: https://learn.microsoft.com/en-us/mem/intune/fundamentals/intune-add-ons
---

# Microsoft Intune Suite

> **Bundle of Intune advanced add-ons sitting on top of the Intune Plan 1 base.** Eight capabilities — Endpoint Privilege Management, Remote Help, Advanced Analytics, Enterprise App Management, Microsoft Cloud PKI, Microsoft Tunnel for MAM, Firmware-over-the-air, and specialty / specialized device management. Five components are also sold standalone; three are Suite-or-Plan-2-only. Sold as a $10/user/month add-on (see [[Intune Suite]] for current price + licensing detail). **July 1, 2026 packaging shift** folds most components into [[Microsoft 365 E3]] + [[Microsoft 365 E5]], narrowing the standalone-attach value to specific edge cases. Mobile Threat Defense (MTD) is **not** an Intune Suite component — common misconception.

## What it is

Intune Suite is a *bundle SKU*, not a separately-engineered product. The eight components are real Intune capabilities that ship in the [[Microsoft Intune]] admin center; the Suite license simply turns on access to all eight at a discounted bundle price vs buying components individually.

The Suite was Microsoft's answer to two problems: (1) Intune lagged third-party EUC tooling in advanced areas (privilege elevation, remote support, certificate management, app curation, device analytics); (2) shipping each new capability as a separate $2-5/u/mo add-on created an unmanageable per-user SKU sprawl. Bundling the advanced capabilities under a single $10/u/mo line item simplified procurement and gave Microsoft a clean upsell motion off Plan 1.

## Components

Per current Microsoft Learn (`memdocs/intune/fundamentals/add-ons.md`, last updated March 2026), Intune Suite bundles eight advanced capabilities on top of the Intune Plan 1 base:

- **[[Microsoft Intune]] base (Plan 1)** — MDM / MAM, Conditional Access integration, Autopilot, policy management. The substrate the Suite extends.
- **[[Endpoint Privilege Management]] (EPM)** — least-privilege task elevation; standard users run admin tasks via approved-elevation rules. *Also sold standalone.*
- **Enterprise App Management** — Enterprise App Catalog of Win32 apps with auto-configured install / detection rules; reduces packaging effort. *Also sold standalone.*
- **Advanced Analytics** — analytics-driven endpoint experience insights (boot performance, app reliability, anomaly detection). *Also sold standalone.*
- **[[Remote Help]]** — cloud helpdesk remote-control with RBAC + Entra-native authentication; Microsoft's ScreenConnect / TeamViewer replacement. *Also sold standalone — the most-quoted single component.*
- **Microsoft Tunnel for Mobile Application Management** — extends Microsoft Tunnel VPN gateway to **unenrolled** iOS / Android devices for MAM scenarios. *Only via Intune Plan 2 or Intune Suite — no standalone SKU.*
- **[[Microsoft Cloud PKI]]** — cloud-hosted PKI for Intune-managed device certificate lifecycle. The AD CS modernization wedge — replaces customer-run on-prem CA infrastructure for Intune-managed devices. *Also sold standalone.*
- **Firmware-over-the-air update (Zebra LifeGuard)** — remote firmware updates for supported Android specialty devices. *Only via Intune Plan 2 or Intune Suite — no standalone SKU.*
- **Specialty / specialized device management** — device management for AR/VR headsets, large smart-screen devices, conference-room devices. *Only via Intune Plan 2 or Intune Suite — no standalone SKU.*

**Mobile Threat Defense (MTD) is not in the Suite.** MTD is a connector capability that integrates third-party MTD vendors (Lookout, Zimperium, Symantec, Check Point, etc.) with Intune. It works with the base Intune license; it doesn't require Intune Suite or Plan 2. Older docs sometimes listed MTD under Suite — the current Microsoft Learn add-ons page does not. Don't quote Suite for an MTD-only need.

### Plan 1 vs Plan 2 vs Suite

The relationship between the three commercial Intune licenses:

- **[[Microsoft Intune]] Plan 1** — the base. MDM / MAM, Conditional Access, Autopilot, policies. Bundled in [[Microsoft 365 E3]], [[Microsoft 365 E5]], [[Microsoft 365 Business Premium]], EMS E3, EMS E5.
- **Intune Plan 2** — Plan 1 + the *three Suite-or-Plan-2-only* capabilities (Microsoft Tunnel for MAM, Firmware-over-the-air, specialty device management). Sold standalone at $4/u/mo as a Plan 1 add-on.
- **Intune Suite** — Plan 2 + the *five standalone-also* capabilities (EPM, Enterprise App Management, Advanced Analytics, Remote Help, Cloud PKI). Sold standalone at $10/u/mo as a Plan 1 add-on.

Suite ⊃ Plan 2 ⊃ Plan 1. A customer doesn't buy both Plan 2 and Suite — Suite supersedes Plan 2.

## Where it surfaces

- **[[Microsoft Intune]] admin center** (`intune.microsoft.com`) — all eight Suite capabilities are admin-center features under Devices / Apps / Tenant administration / Reports. There's no separate "Intune Suite portal" — it's the same Intune admin experience with more menu items lit up.
- **Microsoft Defender portal** — Intune device-compliance signals feed into [[Microsoft Defender XDR]] incidents; with Intune Suite, EPM elevation events and Advanced Analytics anomalies surface here too.
- **Endpoint clients** — Suite capabilities require the Intune Management Extension (Windows), Company Portal (iOS / Android), and the Microsoft Tunnel client (mobile MAM Tunnel scenarios) on managed devices.
- **Microsoft Graph API** — every Suite capability has Graph API surfaces for automation; Cloud PKI, EPM, and Remote Help configurations are all scriptable.
- **Endpoint Manager admin role + Intune RBAC** — Suite capabilities follow standard Intune RBAC scoping. Most enterprises split admin roles by capability (Cloud PKI admins ≠ EPM admins ≠ Remote Help operators).

## Cost model

Pricing detail and current dollar figures live in the [[Intune Suite]] license note. High-level shape:

- **Bundle price ~$10 / user / month** (annual commitment) for the full Suite as a Plan 1 add-on
- **Component standalone pricing** (the five standalone-also components) ranges roughly $2-5 / user / month. Buying 3+ components à la carte typically exceeds Suite price; 4+ always does
- **Plan 2 alone is ~$4 / user / month** for the three Plan-2-only components
- **Frontline Worker variant** ("Microsoft Intune Suite Frontline Worker (User SL)") published for frontline-licensed users; pairs with [[Microsoft 365 F1]] / [[Microsoft 365 F3]]
- **Sovereign-cloud caveat** — Intune add-ons are **not supported in sovereign clouds** (Azure Gov, 21Vianet, GCC-High at minimum). Verify cloud-environment availability before quoting Suite to a regulated-industry customer
- **Channels** — CSP/NCE, MPSA, EA (+EAS, SCE), MCA-E, OVOVS, Web Direct. Academic variants in EES

### July 1, 2026 packaging shift

Per Microsoft's December 4, 2025 packaging announcement, several Suite components flowed into M365 base SKUs on **July 1, 2026**:

- **[[Microsoft 365 E3]] gained** — Remote Help, Advanced Endpoint Analytics, and Intune Plan 2 capabilities (Tunnel for MAM, Firmware-over-the-air, specialty device management)
- **[[Microsoft 365 E5]] additionally gained** — full Endpoint Privilege Management (EPM), full Enterprise Application Management (EAM), and Microsoft Cloud PKI
- **[[Microsoft 365 E7]]** inherits everything E5 gained
- **What's NOT bundled even now** — Mobile Threat Defense connector (per-vendor licensing) is not in the Suite anyway, and the standalone Intune Suite SKU remains purchasable per Microsoft's FAQ

Since July 1, 2026 the standalone Intune Suite attach value narrows to: [[Microsoft 365 Business Premium]] customers (no bundling announced), [[Microsoft Intune Plan 1]] standalone customers, E3 customers needing the E5-tier components, and the small handful of components still not bundled. Review existing multi-year Suite attaches at renewal.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Intune Suite** (this note — the product/bundle) | Bundle of 8 Intune advanced capabilities on top of Plan 1 | [[Microsoft Intune]] base | Base Intune (in M365 E3 / E5 / Business Premium) covers MDM / MAM / Autopilot / Conditional Access integration / policies. Suite adds privilege elevation, remote support, deep analytics, certificate authority, app catalog, mobile-MAM-Tunnel, specialty devices. Customers conflate the two; "we have Intune" usually means base Plan 1, not Suite. |
| **[[Intune Suite]]** (the license SKU) | $10/u/mo SKU that turns on Intune Suite | Microsoft Intune Suite (product) | Same thing, two notes. Per `feedback_product_license_naming_disambiguation` — license note has price + channel + cross-agreement detail; product note (this one) has capability + positioning detail. Product → license cross-link is the rule. |
| **Intune Plan 2** | Plan 1 + three Plan-2-only components (Tunnel for MAM, Firmware-OTA, specialty devices) | Intune Suite | Plan 2 ⊂ Suite. A customer buys Plan 2 *or* Suite, not both. The decision question is *"do you also need EPM / Remote Help / Cloud PKI / Enterprise App Management / Advanced Analytics?"* — yes → Suite; no → Plan 2 at $4/u/mo. |
| **Individual Suite components** (Remote Help / EPM / Cloud PKI / EAM / Advanced Analytics) | Each sold standalone | Intune Suite | Buy individually if 1-2 components are needed. Buy Suite at 3+ components — the math flips. The most-common single-component purchase is **Remote Help** (~$3.50/u/mo) for tech-support modernization. |
| **Mobile Threat Defense (MTD)** | Connector capability for third-party MTD vendors (Lookout / Zimperium / Symantec / Check Point) | Intune Suite | MTD is **not** in the Suite. Available with base Intune. Older docs / older M365 E5 marketing material sometimes listed MTD under Suite — current Microsoft Learn does not. Don't quote Suite for MTD. |
| **CyberArk EPM / BeyondTrust / Delinea / Tanium endpoint analytics / ScreenConnect / TeamViewer / Sectigo PKI / DigiCert / Jamf** | Best-of-breed per-component competitors | Intune Suite | Stitched best-of-breed alternative runs $30-60/u/mo across 4 vendors. Intune Suite at $10/u/mo wins on integration cost + single-pane Intune admin. **Loses on per-product depth** — CyberArk EPM is more mature than Intune EPM for high-privilege environments; Tanium has deeper endpoint analytics. The trade is ecosystem-integration value vs feature depth. |
| **Intune Education** | Education-focused Intune SKU bundled in M365 A3 / A5 | Intune Suite | Different SKU lane. Intune Education has its own capability set tuned for K-12 / HE; Intune Suite components are commercial-tier extensions. Edu customers asking about Suite usually mean *"are these capabilities in our M365 A3 / A5?"* — answer varies per component; check the Education Product Terms. |
| **[[Microsoft Defender Suite]] (Microsoft Defender for Endpoint Plan 2 + the broader Defender bundle)** | Threat protection bundle | Intune Suite | Different bundle. Endpoint *security* (MDE / Defender Suite) and endpoint *management* (Intune / Intune Suite) are complementary. Customers running both products is normal — they're not redundant. |

**Rule of thumb:** if the question is *"how do we manage devices"* → base Intune covers it. If the question is *"how do we manage devices PLUS support / privilege / certificates / advanced analytics / unenrolled mobile VPN / specialty devices"* → that's Suite (or specific standalone components). Since July 1, 2026, much of that flows into E3 + E5 — the Suite attach motion has narrowed to specific edge cases.

## Recommended companions

- **[[Microsoft Intune]]** — the substrate; you can't buy Suite without a Plan 1 entitlement
- **[[Microsoft 365 E3]] / [[Microsoft 365 E5]]** — the most common Plan 1 entitlement paths; since July 2026 these directly include most Suite components
- **[[Microsoft Defender for Endpoint]] (P2)** — endpoint security paired with endpoint management; Defender Suite + Intune Suite is the canonical full-endpoint bundle
- **[[Microsoft Defender XDR]]** — Intune device-compliance + EPM elevation + Advanced Analytics signals feed XDR incidents
- **[[Microsoft Entra ID]] (with Conditional Access)** — Intune device-compliance state is consumed by Conditional Access policies; closes the Zero Trust loop
- **[[Entra Suite]]** — identity governance + ZTNA pair naturally with endpoint privilege control
- **[[Microsoft Security Copilot]]** — Intune Copilot embedded experience consumes from the Security Copilot SCU pool

## VAR positioning

- **The component-count math is the deal trigger.** Suite at $10 wins when 3+ components are needed; 4+ always wins. 1-2 components → standalone purchase. Run the per-customer math: *"which Intune capabilities does the customer need that aren't in their base?"* Most customers don't need all eight — but most customers running mid-market or enterprise IT need 3-4. The Suite math usually wins on volume.
- **Lead-component pitches:** the most-quoted *single* component is **[[Remote Help]]** (~$3.50/u/mo) — replaces ScreenConnect / TeamViewer with Intune-native authentication and audit. The next two are **EPM** (~$3/u/mo) and **[[Microsoft Cloud PKI]]** (~$2/u/mo). Cloud PKI specifically is the AD CS modernization wedge — customers running on-prem AD CS just for Intune device certs replace it with Cloud PKI cleanly.
- **The "we have Intune" trap.** Customers in M365 E3 / E5 / Business Premium say *"we have Intune"* and assume the Suite is included. The full Suite isn't — walk customers through what they have (base Plan 1 plus, since July 2026 on E3/E5, the bundled components) vs what the Suite still adds. The gap has mostly closed for E3 / E5; Suite remains relevant for Business Premium customers (no announced bundling), Plan 1 standalone, and the few non-bundled components.
- **The July 2026 packaging shift is the most important talk track for 2026 renewals.** Customers who signed multi-year Intune Suite renewals in early 2026 are now paying for components their E3 / E5 base includes. Run the math at every renewal: for E5 customers the standalone Suite is usually no longer worth keeping — E5 now includes full EPM, EAM, and Cloud PKI. For E3 customers it still can be — full EPM, EAM, and Cloud PKI are E5-only, so an E3 + Suite posture retains value.
- **EPM positioning vs CyberArk / BeyondTrust / Delinea.** Intune EPM is fine for general-knowledge-worker privilege elevation (least-privilege task elevation, occasional admin needs). It is **not** a replacement for full PAM platforms (CyberArk, BeyondTrust, Delinea, Thycotic) in heavily-privileged environments — DBAs, network engineers, sysadmins, root-credential vaulting. Don't oversell EPM as PAM. The honest pitch is *"general-population least-privilege elevation, with PAM on top of it for high-privilege users."*
- **Cloud PKI vs running on-prem AD CS for Intune.** Customers running AD CS *only* for Intune device certificates are a textbook Cloud PKI win — the rest of the AD CS estate can stay on-prem. Customers using AD CS for everything (Wi-Fi, VPN, web servers, code signing, S/MIME) need a phased migration; Cloud PKI today doesn't replace every AD CS use case. Scope carefully.
- **Frontline Worker variant exists** — the "Microsoft Intune Suite Frontline Worker (User SL)" SKU pairs with [[Microsoft 365 F1]] / [[Microsoft F3]] for frontline-only deployments. Often missed in initial quotes when an account has a frontline cohort.
- **Sovereign-cloud blocker.** Intune Suite components are not supported in Azure Gov / 21Vianet / GCC-High. For regulated customers this is a deal-killer for the Suite — quote standalone commercial-cloud components if available, or recommend best-of-breed third-party alternatives that have FedRAMP / IL5 / equivalent coverage. This is real, not academic — multiple Suite components are commercial-cloud-only.
- **Don't quote Suite as MTD.** Mobile Threat Defense is connector licensing for third-party MTD vendors (Lookout, Zimperium, Symantec, Check Point) — it's NOT in the Suite, NOT in Plan 2, and works with base Intune. If the customer needs MTD, it's a separate per-vendor SKU procured directly from the MTD vendor with the Intune connector turned on.

## Talking points

- **Suite is a bundle, not a separately-engineered product** — eight Intune capabilities on top of Plan 1, sold under one $10/u/mo SKU
- **Suite ⊃ Plan 2 ⊃ Plan 1** — customer buys Plan 2 *or* Suite, not both. Plan 2 = Plan 1 + 3 mobile/specialty components; Suite = Plan 2 + 5 advanced-also-standalone components
- **MTD is NOT in the Suite** — common misconception. MTD is connector licensing for third-party MTD vendors and works with base Intune
- **3+ components → buy Suite** — math wins. 1-2 components → standalone purchase
- **Most-quoted standalone component is [[Remote Help]]** ($3.50/u/mo) — replaces ScreenConnect / TeamViewer
- **July 1, 2026 packaging shift** — most Suite components flow into E3 + E5; standalone-attach value narrows. Time multi-year Suite renewals carefully
- **Sovereign-cloud blocker** — Suite components not supported in Azure Gov / 21Vianet / GCC-High
- **Cloud PKI is the AD CS modernization wedge** — replaces on-prem AD CS for Intune-only certificate use cases
- **Intune EPM is not full PAM** — fine for general-population least-privilege; not a CyberArk / BeyondTrust replacement for high-privilege environments

## Related

- [[Microsoft Intune]] — the Plan 1 base; substrate the Suite extends
- [[Intune Suite]] — license note with price + channel + cross-agreement detail
- [[Microsoft Defender for Endpoint]] — endpoint security pairs with endpoint management
- [[Microsoft Defender XDR]] — Intune signals feed XDR incidents
- [[Endpoint Privilege Management]] — flagship Suite component; also sold standalone
- [[Remote Help]] — most-quoted standalone Suite component
- [[Microsoft Cloud PKI]] — AD CS modernization wedge; also sold standalone
- [[Mobile Threat Defense]] — NOT in the Suite; common misconception clarified

## External links

- [Use Microsoft Intune add-ons (Microsoft Learn)](https://learn.microsoft.com/en-us/mem/intune/fundamentals/intune-add-ons)
- [Microsoft Intune Suite (Microsoft Security)](https://www.microsoft.com/en-us/security/business/microsoft-intune-suite)
- [July 2026 packaging announcement (Microsoft licensing news, Dec 4, 2025)](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates)
- [Intune pricing page](https://www.microsoft.com/en-us/security/business/microsoft-intune-pricing)
