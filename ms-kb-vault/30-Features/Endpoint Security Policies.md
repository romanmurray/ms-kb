---
type: feature
category: endpoint
aliases: [Intune Endpoint Security Policies, Security Baselines]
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
  - "[[Configuration Profiles]]"
tags: [feature, intune, endpoint, security]
url: https://learn.microsoft.com/en-us/intune/intune-service/protect/endpoint-security-policy
---

# Endpoint Security Policies

> Security-focused [[Microsoft Intune]] policy type covering the control families in the Intune admin center's Endpoint Security blade: **antivirus** (Microsoft Defender Antivirus on Windows, platform-native elsewhere), **disk encryption** (BitLocker on Windows, FileVault on macOS), **firewall**, **attack surface reduction (ASR)**, **endpoint detection and response (EDR)** configuration for [[Microsoft Defender for Endpoint]], **account protection** (LAPS, local admin group membership), plus Microsoft-published **security baselines** (Windows, Microsoft Edge, Defender for Endpoint, Microsoft 365 Apps).

## Provided by

- [[Microsoft Intune]] — base Intune (Microsoft Intune Plan 1) delivers the Endpoint Security blade and all the listed control families plus Microsoft's security baselines. Deeper sub-capabilities (Endpoint Privilege Management — EPM) require Microsoft Intune Suite, or M365 E5 since the July 2026 bundling.

## Related features

- [[Mobile Device Management]] — MDM enrollment is the prerequisite; Endpoint Security Policies assign to enrolled devices.
- [[Compliance Policies]] — Endpoint Security Policies push the security configuration (turn BitLocker on, configure Defender AV); Compliance Policies verify the state landed and feed the signal to Conditional Access.
- [[Configuration Profiles]] — sibling policy type. Settings Catalog (in Configuration Profiles) overlaps heavily with Endpoint Security Policies for the same controls. Microsoft's guidance: use Endpoint Security Policies for the security families they cover and Configuration Profiles / Settings Catalog for everything else; assigning both to the same control on the same device works but is deterministic-surprising.

## Included in licenses

The Endpoint Security blade and its control families plus Microsoft's security baselines ship in Microsoft Intune Plan 1 — flat across M365 plans. **Endpoint Privilege Management (EPM)** is a separately-licensed Intune Suite capability that entered [[Microsoft 365 E5]] on July 1, 2026 — see packaging shift below.

- 🎫 [[Microsoft Intune Plan 1]] standalone ($8/user/month)
- 🎫 [[Microsoft 365 Business Premium]]
- 🎫 [[Microsoft 365 F1]] / [[Microsoft 365 F3]]
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]]
- 🎫 [[Enterprise Mobility + Security E3]] / [[Enterprise Mobility + Security E5]]

**July 2026 packaging shift — partial impact via EPM.** Microsoft's Dec 4, 2025 packaging announcement folded Intune Suite capabilities into [[Microsoft 365 E3]] and [[Microsoft 365 E5]] on July 1, 2026 (rollout completing by August 1, 2026, with 30-day advance Message Center notices per tenant). Both E3 and E5 gained Intune Plan 2 use rights, Remote Help, Advanced Endpoint Analytics, and Microsoft Tunnel for MAM. **E5 additionally gained Endpoint Privilege Management (EPM)** — the standard-user just-in-time elevation capability that sits alongside the Endpoint Security Policies blade — plus Enterprise App Management and Microsoft Cloud PKI. The core Endpoint Security Policies engine is unaffected — it's already Plan 1 — but E5 customers now have EPM bundled at no additional cost. Standalone Intune Suite continues to sell for Intune-but-not-E5 tenants.

## External links

- [Endpoint security policies overview (Microsoft Learn)](https://learn.microsoft.com/en-us/intune/intune-service/protect/endpoint-security-policy)
- [Security baselines (Microsoft Learn)](https://learn.microsoft.com/en-us/intune/intune-service/protect/security-baselines)
- [Microsoft Intune Suite add-ons (Microsoft Learn)](https://learn.microsoft.com/en-us/intune/fundamentals/intune-add-ons)
