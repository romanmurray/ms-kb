---
type: feature
category: endpoint
aliases: [Device Configuration Profiles, Intune Configuration Profiles]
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
  - "[[Mobile Device Management]]"
  - "[[Compliance Policies]]"
  - "[[Endpoint Security Policies]]"
  - "[[Conditional Access]]"
tags: [feature, intune, endpoint]
url: https://learn.microsoft.com/en-us/intune/intune-service/configuration/device-profiles
---

# Configuration Profiles

> The [[Microsoft Intune]] policy type that **sets** device configuration — Wi-Fi and 802.1X profiles, VPN profiles, Trusted Root / S/MIME / SCEP certificates, BitLocker / FileVault / dm-crypt disk encryption, Windows Update rings, Settings Catalog settings, OEMConfig for Android Enterprise, iOS / iPadOS / macOS restrictions, and the full per-platform Configuration Service Provider (CSP) surface. Companion to [[Compliance Policies]] (which **check** state) and [[Endpoint Security Policies]] (which push security-specific controls).

## Provided by

- [[Microsoft Intune]] — base Intune (Microsoft Intune Plan 1) capability. Settings Catalog, OEMConfig, ADMX import, and the full per-platform CSP surface all ship in Plan 1.

## Related features

- [[Mobile Device Management]] — MDM enrollment is the prerequisite. Configuration Profiles assign to users or devices; unenrolled devices can't receive them.
- [[Compliance Policies]] — canonical pair pattern: the profile **sets** the state, the compliance policy **checks** it. Typical: a Configuration Profile turns on BitLocker and sets a minimum PIN length; a Compliance Policy marks the device non-compliant if encryption is disabled. Compliance feeds [[Conditional Access]] for the enforcement teeth.
- [[Endpoint Security Policies]] — sibling policy type scoped to security-specific controls (AV, firewall, ASR, account protection). Settings Catalog and Endpoint Security Policies overlap for the same controls; Microsoft's guidance is to use Endpoint Security Policies for the security families they cover and Configuration Profiles / Settings Catalog for everything else — and avoid assigning both to the same control on the same device.

## Included in licenses

Bundled into every SKU that includes Microsoft Intune Plan 1 — flat across M365 plans, no tier variability.

- 🎫 [[Microsoft Intune Plan 1]] standalone ($8/user/month)
- 🎫 [[Microsoft 365 Business Premium]]
- 🎫 [[Microsoft 365 F1]] / [[Microsoft 365 F3]] (frontline SKUs include Intune Plan 1)
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]]
- 🎫 [[Enterprise Mobility + Security E3]] / [[Enterprise Mobility + Security E5]]

**July 2026 packaging shift — no impact on Configuration Profiles.** Microsoft's Dec 4, 2025 packaging announcement folded Intune Suite capabilities into [[Microsoft 365 E3]] and [[Microsoft 365 E5]] on July 1, 2026 (rollout completing by August 1, 2026, with 30-day advance Message Center notices per tenant). Configuration Profiles are already in Plan 1 — already in every Intune-including SKU — so the packaging change doesn't touch them. Suite-entering capabilities are Intune Plan 2, Remote Help, Advanced Endpoint Analytics, Microsoft Tunnel for MAM (all E3/E5) plus EPM, Enterprise App Management, and Cloud PKI (E5-only) — not the Plan 1 policy engines.

## External links

- [Device profiles overview (Microsoft Learn)](https://learn.microsoft.com/en-us/intune/intune-service/configuration/device-profiles)
- [Settings Catalog (Microsoft Learn)](https://learn.microsoft.com/en-us/intune/intune-service/configuration/settings-catalog)
