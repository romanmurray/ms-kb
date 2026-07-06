---
type: feature
category: endpoint
aliases: [Device Compliance Policies, Intune Compliance Policies]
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
  - "[[Mobile Application Management]]"
  - "[[Configuration Profiles]]"
  - "[[Endpoint Security Policies]]"
  - "[[Conditional Access]]"
tags: [feature, intune, endpoint]
url: https://learn.microsoft.com/en-us/intune/intune-service/protect/device-compliance-get-started
---

# Compliance Policies

> The [[Microsoft Intune]] policy type that defines "what makes a device healthy" — OS version floors, encryption state, jailbreak / root detection, password complexity, antivirus and firewall state, threat-level thresholds from mobile-threat-defense or [[Microsoft Defender for Endpoint]]. Each enrolled device evaluates against its assigned policies and reports a **compliance state** (compliant / non-compliant / in-grace-period / error) back to Microsoft Entra ID. That state is what [[Conditional Access]] reads when deciding whether to let a device's user reach Exchange, SharePoint, Teams, or any Entra-integrated app. Without a compliance policy, the CA clause "require compliant device" has nothing to evaluate against.

## Provided by

- [[Microsoft Intune]] — Compliance Policies are a base Intune capability (shipped in Microsoft Intune Plan 1), not an Intune Suite / "Plan 2" add-on. Every Intune-including SKU gets the full policy engine.

## Related features

- [[Mobile Device Management]] — MDM enrollment is the prerequisite: a device must be Intune-enrolled before a compliance policy can evaluate it. Unenrolled personal devices can't be targeted — that's where MAM-without-enrollment (see [[Mobile Application Management]]) applies instead, with its own app-level protection layer rather than device-level compliance signal.
- [[Configuration Profiles]] — sibling Intune policy type. Configuration Profiles **set** device settings (Wi-Fi, VPN, certificates, BitLocker, Windows Update rings); Compliance Policies **check** that those settings are in the right state. Typical deployment pairs them — a Configuration Profile turns on disk encryption, a Compliance Policy marks the device non-compliant if encryption isn't on.
- [[Endpoint Security Policies]] — sibling policy type for endpoint-security-specific controls (antivirus, firewall, attack-surface-reduction rules, account protection). Endpoint Security Policies push the security configuration; Compliance Policies verify it landed and is healthy. Many controls (disk encryption, AV state) are pushed by one and checked by the other.
- [[Conditional Access]] — the consumer of the compliance signal. Compliance policies have no enforcement teeth on their own; a device marked non-compliant still works unless a CA policy is configured to require compliance for the resource being accessed. This pairing — Compliance Policies (Intune) feeding Conditional Access (Entra ID P1) — is the headline Intune + identity story.

## Included in licenses

Bundled into every SKU that includes base Intune ([[Microsoft Intune Plan 1]]) — no Intune Suite / "Plan 2" upgrade required, no tier variability across M365 plans. Compliance Policies are one of the original Intune capabilities and there is no "advanced compliance" differentiator in Intune Suite; the Suite adds things like Endpoint Privilege Management and Cloud PKI, not additional policy-engine power.

- 🎫 [[Microsoft Intune Plan 1]] standalone ($8/user/month)
- 🎫 [[Microsoft 365 Business Premium]]
- 🎫 [[Microsoft 365 F1]] / [[Microsoft 365 F3]] (frontline SKUs — Intune Plan 1 is unusually included at the frontline tier; F1 and F3 devices are as manageable as E3/E5 devices, even though F1 has no mailbox and F3 has only a 2 GB kiosk mailbox)
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]]
- 🎫 [[Enterprise Mobility + Security E3]] / [[Enterprise Mobility + Security E5]]

⚠ **VAR framing — Compliance Policies alone ≠ device-security enforcement.** The closed loop is **Compliance Policies (Intune Plan 1) + Conditional Access (Microsoft Entra ID P1)**. A customer on standalone [[Microsoft Intune Plan 1]] at $8/user/month can write compliance rules, see non-compliant devices in reports, and send notification emails to non-compliant end users — but can't actually *block* anything without Conditional Access, which requires Microsoft Entra ID P1 ($6) or a bundled SKU above the Free tier. Quote the pair together, always. [[Microsoft 365 Business Premium]], [[Microsoft 365 E3]] / [[Microsoft 365 E5]], and [[Enterprise Mobility + Security E3]] / [[Enterprise Mobility + Security E5]] all bundle both; Intune Plan 1 standalone + Entra ID Free leaves a customer with visibility but zero enforcement.

**Disambiguate from sibling "compliance" products.** Customers and even Microsoft partners routinely conflate three separately-licensed things — all of which people call "compliance policies":
1. **Compliance Policies** (this note) — an Intune policy type for device health, licensed with Intune Plan 1.
2. **Microsoft Purview Compliance Manager** — a Purview tool for regulatory-framework risk scoring (NIST, ISO 27001, HIPAA, etc.), licensed with E3/E5 or Purview add-ons. Under the Microsoft Purview umbrella.
3. **DLP, retention, and records-management policies** under the Purview umbrella — governance policies that apply to *data*, not devices.

Three completely different products, three completely different purchase orders. On a sales call, prefix "device compliance policies" or "Intune compliance policies" when precision matters — plain "compliance policies" is ambiguous.

**July 2026 packaging shift — no impact on Compliance Policies.** Microsoft's Dec 4, 2025 packaging announcement folded Intune Suite capabilities into [[Microsoft 365 E3]] and [[Microsoft 365 E5]] on July 1, 2026 (rollout completing by August 1, 2026, with 30-day advance Message Center notices per tenant). Both E3 and E5 gained **Microsoft Intune Plan 2**, **Remote Help**, **Advanced Endpoint Analytics**, and **Microsoft Tunnel for MAM**. E5 additionally gained **Endpoint Privilege Management (EPM)**, **Enterprise App Management**, and **Microsoft Cloud PKI**. Standalone Intune Suite continues to sell alongside for tenants that don't carry E3/E5 SKUs. Compliance Policies are already in Plan 1 — already in every Intune-including SKU — so the packaging change doesn't touch them. The shift matters for EPM / Remote Help / Tunnel / Cloud PKI positioning, not for Plan 1 features like Compliance Policies, Configuration Profiles, or basic endpoint security.

## External links

- [Device compliance policies overview (Microsoft Learn)](https://learn.microsoft.com/en-us/intune/intune-service/protect/device-compliance-get-started)
- [Conditional Access + Intune compliance integration (Microsoft Learn)](https://learn.microsoft.com/en-us/intune/intune-service/protect/conditional-access)
- [Microsoft 365 packaging and pricing updates FAQ (Microsoft Licensing)](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates-FAQ)
