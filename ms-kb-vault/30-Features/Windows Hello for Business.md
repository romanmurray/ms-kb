---
type: feature
category: identity
in-skus: [M365-E3]
aliases: [WHfB, Windows Hello]
provided-by:
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Intune]]"
included-in:
  - "[[Microsoft Entra ID P1]]"
  - "[[Microsoft Entra ID P2]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 F1]]"
  - "[[Microsoft 365 F3]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Enterprise Mobility + Security E3]]"
  - "[[Enterprise Mobility + Security E5]]"
related-features:
  - "[[Multi-Factor Authentication]]"
  - "[[FIDO2]]"
  - "[[Passwordless Authentication]]"
  - "[[Conditional Access]]"
tags: [feature, identity, authentication, windows, passwordless]
url: https://learn.microsoft.com/en-us/windows/security/identity-protection/hello-for-business/
---

# Windows Hello for Business

> Phishing-resistant sign-in for Windows endpoints: users unlock the device with a PIN plus biometric (face, fingerprint) bound to the **TPM of that specific machine**. The credential is an asymmetric WebAuthn-style key — the private key never leaves the TPM, biometrics and the PIN don't cross the wire, and the credential is bound to the device. **Distinct from consumer Windows Hello** (the personal-account equivalent on Windows Home and Pro); WHfB is the enterprise variant that provisions through Entra ID, on-prem AD, or Intune and integrates with [[Conditional Access]].

## Provided by

- [[Microsoft Entra ID]] — the identity provider for cloud-trust and hybrid-trust WHfB deployments. The WHfB key registers against Entra ID and participates in CA policies like any FIDO2-class authentication method.
- [[Microsoft Intune]] — the recommended provisioning surface. The Intune WHfB policy (under Endpoint Security) pushes PIN complexity, biometric enablement, and trust-type configuration to enrolled devices. Standalone GPO / Configuration Manager provisioning is still supported but discouraged for net-new.

## Related features

- [[Multi-Factor Authentication]] — WHfB is a strong authentication method that qualifies as multi-factor on its own (device-bound credential + PIN / biometric).
- [[FIDO2]] — WHfB and FIDO2 security keys share the underlying WebAuthn cryptographic model; CA treats both as phishing-resistant authentication strength.
- [[Passwordless Authentication]] — WHfB is the primary passwordless method for Windows endpoints.
- [[Conditional Access]] — "authentication strength = phishing-resistant" CA policies accept WHfB.

## Included in licenses

WHfB itself ships with Windows Pro and Enterprise — no separate per-user Windows licensing. **The management and conditional-access story requires [[Microsoft Entra ID P1]] or higher (for CA) and ideally Microsoft Intune Plan 1 (for policy push).** Any M365 SKU that bundles Windows Enterprise + Entra P1 + Intune Plan 1 (Business Premium, E3, E5, F1, F3) covers the whole WHfB deployment surface end-to-end.

- 🎫 Any Windows Pro or Enterprise endpoint — baseline WHfB capability (free, on-device)
- 🎫 [[Microsoft Entra ID P1]] / [[Microsoft Entra ID P2]] — for CA integration
- 🎫 [[Microsoft 365 Business Premium]] (Windows 11 Pro + Entra P1 + Intune Plan 1)
- 🎫 [[Microsoft 365 F1]] / [[Microsoft 365 F3]] (frontline tier; Entra P1 + Intune Plan 1)
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]] (full stack including Windows 11 Enterprise)
- 🎫 [[Enterprise Mobility + Security E3]] / [[Enterprise Mobility + Security E5]] — for the Entra + Intune side when paired with standalone Windows licensing

⚠ **VAR framing — WHfB is the cheapest passwordless motion on Windows.** For Windows-heavy customers, WHfB is the highest-leverage passwordless deployment: free on the device, enroll via Intune policy, require via Conditional Access authentication-strength. No hardware keys to buy, no physical inventory to manage (unlike FIDO2 security keys at $25-50 each). The catch: **cloud-trust provisioning** (the modern, recommended model) requires Windows 10 21H2+ / Windows 11 and a cloud-joined or hybrid-joined device; legacy domain-joined-only devices need the **hybrid-trust** or **key-trust** models with more infrastructure (AD schema extensions, on-prem issuing CA for key-trust). Pair WHfB with FIDO2 keys for scenarios WHfB doesn't fit — shared kiosks, Linux / macOS endpoints, break-glass admin accounts on cloud-only tenants.

## External links

- [Windows Hello for Business (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/security/identity-protection/hello-for-business/)
- [WHfB deployment planning guide (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/security/identity-protection/hello-for-business/hello-planning-guide)
