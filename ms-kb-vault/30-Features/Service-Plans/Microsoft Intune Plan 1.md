---
type: feature
category: service-plan
in-skus: [EMS-E3, EMS-E5, M365-A3, M365-A5, M365-E3, M365-F3]
aliases: [Intune Plan 1, Intune P1, MEM Plan 1]
provided-by:
  - "[[Microsoft Intune]]"
included-in:
  - "[[Enterprise Mobility + Security E3]]"
  - "[[Enterprise Mobility + Security E5]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 F1]]"
  - "[[Microsoft 365 F3]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
related-features:
  - "[[Mobile Device Management]]"
  - "[[Mobile Application Management]]"
  - "[[Windows Autopilot]]"
  - "[[Conditional Access]]"
  - "[[Configuration Profiles]]"
tags: [feature, service-plan]
---

# Microsoft Intune Plan 1

> The core cloud endpoint-management SKU: cross-platform MDM/MAM, Conditional Access integration, Autopilot, basic endpoint security and analytics, Configuration Manager co-management. **This is the only standalone Intune SKU** — Plan 2 is an add-on delivered exclusively through [[Microsoft Intune Suite]], not sold as a separate per-user license.

**Price:** $8.00 /user/month (annual commitment) for the standalone SKU. Almost always attached via a bundled SKU rather than standalone — see "Included in licenses" below.

## What it does

Microsoft Intune Plan 1 is Microsoft's cloud-based unified endpoint management service. It covers the full "base Intune" scope: mobile device management (MDM) and mobile application management (MAM) for Windows, macOS, iOS, iPadOS, Android, and Linux; device configuration profiles; Conditional Access integration with [[Microsoft Entra ID]]; [[Windows Autopilot]]; policy-based app deployment; basic endpoint security (antivirus, firewall, disk encryption, attack surface reduction rules via [[Microsoft Defender for Endpoint]] integration); basic endpoint analytics (device health, startup performance); co-management with [[Microsoft Configuration Manager]] (including auto-enrollment, which also requires [[Microsoft Entra ID P1]]); and the Intune admin center.

### What Plan 1 does *not* include (the Intune Suite / Plan 2 delta)

The following are **add-on capabilities** delivered via [[Microsoft Intune Suite]] (the $10/user/month bundle) or as component-standalone add-ons — not in Plan 1:

- **Endpoint Privilege Management (EPM)** — request-and-elevate for standard users
- **Remote Help** — Intune-native remote tech support sessions
- **Advanced Endpoint Analytics** — anomaly detection, performance forecasting
- **Specialty Device Management** — AVP / AVD / Windows 365 device patterns
- **Enterprise App Management** — third-party Win32 patch orchestration
- **Microsoft Cloud PKI** — managed certificate authority
- **Mobile Threat Defense (Intune)** — mobile-OS threat protection
- **Microsoft Tunnel for MAM** — VPN-less access from MAM-enrolled mobile apps

These collectively are what Microsoft labels **"Microsoft Intune Plan 2"** in its licensing docs — but Plan 2 is not a standalone SKU. It is *only* available bundled inside Intune Suite or as per-component à la carte add-ons.

## Talking points

- **"Intune Plan 2" is a licensing construct, not a purchasable SKU.** If a customer asks to "buy Plan 2 for 50 users," the answer is one of: (1) attach Intune Suite at $10/user/month for the full set, (2) attach individual Suite components à la carte if only 1-2 capabilities are needed (Remote Help at $3.50 being the most common single-component buy), or (3) step up to an M365 E3/E5 SKU — since July 2026 those bundle most Plan 2 capabilities directly (per Microsoft's Dec 4, 2025 packaging announcement).
- **Plan 1 is included in F1 — unusual among service plans.** Most per-user Microsoft service plans don't ship in [[Microsoft 365 F1]] because F1 is frontline-tier (no mailbox, no Office apps, limited SharePoint). Intune Plan 1 is an exception. If a customer has F1 frontline seats, those users already have full MDM/MAM coverage — don't double-buy.
- **Standalone Plan 1 at $8 is rarely the right attach.** Business Premium includes Intune Plan 1 at a fraction of the effective per-service cost once Exchange/SharePoint/Teams are factored in. Standalone Plan 1 only makes sense for BYO-identity scenarios (e.g., managing non-M365 users), kiosk-device-only deployments (see the [device-only subscription](https://learn.microsoft.com/en-us/intune/fundamentals/licensing) option), or partner-managed scenarios where the base tenant doesn't have M365.
- **Co-management with Configuration Manager requires [[Microsoft Entra ID P1]] too**, not just Intune Plan 1. Customers on [[Enterprise Mobility + Security E3]] get both; customers on Intune standalone need to add Entra P1 separately.

## Provided by

- [[Microsoft Intune]]

## Related features

- [[Mobile Device Management]] — cross-platform MDM core capability
- [[Mobile Application Management]] — MAM for BYOD scenarios
- [[Windows Autopilot]] — zero-touch Windows provisioning
- [[Conditional Access]] — Intune compliance signals feed CA policies
- [[Configuration Profiles]] — declarative device configuration

## Included in licenses

- 🎫 [[Enterprise Mobility + Security E3]]
- 🎫 [[Enterprise Mobility + Security E5]]
- 🎫 [[Microsoft 365 Business Premium]]
- 🎫 [[Microsoft 365 F1]]
- 🎫 [[Microsoft 365 F3]]
- 🎫 [[Microsoft 365 E3]]
- 🎫 [[Microsoft 365 E5]]
- 🎫 [[Microsoft 365 E7]] — inherits via E5

## External links

- [Licenses available for Microsoft Intune](https://learn.microsoft.com/en-us/intune/fundamentals/licensing)
- [Microsoft Intune plans and pricing](https://www.microsoft.com/security/business/microsoft-intune-pricing)
- [Microsoft Intune service description](https://learn.microsoft.com/en-us/intune/intune-service/fundamentals/microsoft-intune-service-description)
