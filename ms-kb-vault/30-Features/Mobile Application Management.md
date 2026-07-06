---
type: feature
category: endpoint
aliases: [MAM, MAM-WE, App Management]
provided-by:
  - "[[Microsoft Intune]]"
included-in:
  - "[[Microsoft Intune Plan 1]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 F1]]"
  - "[[Microsoft 365 F3]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Enterprise Mobility + Security E3]]"
  - "[[Enterprise Mobility + Security E5]]"
related-features:
  - "[[App Protection Policies]]"
  - "[[Mobile Device Management]]"
  - "[[Conditional Access]]"
tags: [feature, intune, endpoint, byod]
url: https://learn.microsoft.com/en-us/intune/intune-service/apps/app-management
---

# Mobile Application Management

> The app-layer side of [[Microsoft Intune]]: deploy, configure, update, and protect corporate apps on **managed devices** (devices enrolled in [[Mobile Device Management]]) and **unmanaged devices** (MAM-without-enrollment, aka MAM-WE — the BYOD scenario). The two primary surfaces are [[App Protection Policies]] (data-leak controls inside Outlook / Teams / OneDrive / Word / Excel on personal phones) and app deployment and configuration for Microsoft and third-party apps on managed endpoints. Pairs with [[Conditional Access]]'s "require app protection policy" control to block unprotected apps from reaching Exchange / SharePoint / Teams.

## Provided by

- [[Microsoft Intune]] — core MAM, including MAM-WE on unenrolled devices, is a base Intune (Microsoft Intune Plan 1) capability. **Microsoft Tunnel for MAM** (per-app VPN from managed mobile apps to on-prem resources, no device enrollment required) ships in Microsoft Intune Suite and, since July 1, 2026, in the M365 E3 / E5 baseline — see packaging shift below.

## Related features

- [[App Protection Policies]] — the primary MAM-WE surface: per-app encryption, copy/paste restrictions, save-to-personal-storage blocks, managed-browser routing, conditional-launch PIN. Works on unenrolled BYO devices where MDM isn't an option.
- [[Mobile Device Management]] — sibling: MDM manages the device, MAM manages the app. Often deployed together on corporate-owned devices (MDM for enrollment, config, and compliance; MAM layered on top for app-specific protection).
- [[Conditional Access]] — the "require app protection policy" CA clause blocks any app without a MAM policy from reaching Entra-integrated resources. CA + MAM is the pairing that gives MAM-WE actual enforcement teeth.

## Included in licenses

Core MAM and MAM-WE (App Protection Policies, app deployment and configuration on managed devices) ship in Microsoft Intune Plan 1. Microsoft Tunnel for MAM was Intune Suite-only until July 1, 2026, when it entered the M365 E3 / E5 baseline (see packaging shift below).

- 🎫 [[Microsoft Intune Plan 1]] standalone ($8/user/month)
- 🎫 [[Microsoft 365 Business Premium]]
- 🎫 [[Microsoft 365 F1]] / [[Microsoft 365 F3]] (frontline SKUs include Intune Plan 1 — corporate apps can be protected on frontline-worker personal phones)
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]]
- 🎫 [[Enterprise Mobility + Security E3]] / [[Enterprise Mobility + Security E5]]

⚠ **VAR framing — MAM-WE is the BYOD enabler.** Customers who don't want to (or can't) require employees to enroll personal phones in MDM still get the compliance-grade "no corporate data leaks to personal iCloud / Google Drive / WhatsApp" story entirely through MAM-WE. The policy targets the **app**, not the **device** — there's no MDM management surface on the personal phone, so employees' personal apps and data are untouched. **Not separately licensed:** every Intune-including SKU bundles MAM and MDM as one per-user license. Intune doesn't split MAM-only and MDM-only on commercial paper — unlike Microsoft Defender for Office 365 where P1 and P2 ARE separately-priced SKUs. On a quote line, the customer sees one "Microsoft Intune" line item covering both capabilities.

**July 2026 packaging shift — Microsoft Tunnel for MAM entered the M365 E3 and E5 baseline.** Microsoft's Dec 4, 2025 packaging announcement folded Intune Suite capabilities into [[Microsoft 365 E3]] and [[Microsoft 365 E5]] on July 1, 2026 (rollout completing by August 1, 2026, with 30-day advance Message Center notices per tenant). Both E3 and E5 gained Intune Plan 2 use rights, Remote Help, Advanced Endpoint Analytics, and **Microsoft Tunnel for MAM** — previously a Suite-only per-app VPN capability for managed mobile apps reaching on-prem resources without device enrollment. E5 additionally gained Endpoint Privilege Management, Enterprise App Management, and Microsoft Cloud PKI. **VAR impact for MAM:** customers who attached Intune Suite at $10/user/month primarily for Tunnel get it at no additional cost on M365 E3 / E5 since July 2026 — drop the redundant attach at renewal; standalone Intune Suite continues to sell for Intune-but-not-E3/E5 tenants.

## External links

- [Intune app management overview (Microsoft Learn)](https://learn.microsoft.com/en-us/intune/intune-service/apps/app-management)
- [App protection policies (Microsoft Learn)](https://learn.microsoft.com/en-us/intune/intune-service/apps/app-protection-policy)
- [Microsoft Tunnel for MAM (Microsoft Learn)](https://learn.microsoft.com/en-us/intune/intune-service/apps/microsoft-tunnel-mam)
