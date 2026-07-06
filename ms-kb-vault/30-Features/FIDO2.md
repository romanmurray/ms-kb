---
type: feature
category: identity
aliases: [FIDO2 security keys, Passkey, WebAuthn]
provided-by:
  - "[[Microsoft Entra ID]]"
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
  - "[[Passwordless Authentication]]"
  - "[[Conditional Access]]"
  - "[[Windows Hello for Business]]"
tags: [feature, identity, authentication, passwordless]
url: https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-passwordless
---

# FIDO2

> The open WebAuthn / FIDO2 standard for phishing-resistant authentication. Users prove identity with a hardware security key (YubiKey, Feitian, TrustKey), a platform authenticator built into the device, or a passkey synced across Apple / Google / Microsoft accounts. No password flows over the wire, no OTP to phish, and the credential is **bound to the relying-party URL** — a phishing site on a lookalike domain cannot replay the challenge. **The current gold standard for high-assurance authentication** and the piece of passwordless that defeats adversary-in-the-middle phishing kits (EvilProxy, Mamba2FA, Tycoon2FA) that bypass push-notification and SMS-OTP MFA.

## Provided by

- [[Microsoft Entra ID]] — FIDO2 security keys and platform passkeys are an Entra ID authentication method, available on every tenant tier including Free. Admin enablement is via the Authentication methods policy in the Entra admin center.

## Related features

- [[Multi-Factor Authentication]] — FIDO2 qualifies as a strong second factor, or as the primary factor in a passwordless deployment.
- [[Passwordless Authentication]] — FIDO2 is one of three Microsoft-supported passwordless methods ([[Windows Hello for Business]] and Microsoft Authenticator phone sign-in being the others).
- [[Conditional Access]] — CA authentication-strength policies can require FIDO2 specifically for sensitive apps or privileged roles, blocking weaker factors even when they're registered.
- [[Windows Hello for Business]] — the Windows-platform-authenticator flavor of WebAuthn; same underlying cryptographic model as security-key FIDO2.

## Included in licenses

The FIDO2 authentication method works on **every Entra tenant tier including Free**. Tenant-wide enablement is free; the licensing cost comes from the Entra tier needed to enforce Conditional Access policies that *require* FIDO2 (authentication strength, require-FIDO2-for-admins, require-FIDO2-for-app-X) — that's P1 and higher.

- 🎫 Any tenant — baseline FIDO2 registration and sign-in (free)
- 🎫 [[Microsoft Entra ID P1]] / [[Microsoft Entra ID P2]] standalone — for CA authentication-strength enforcement
- 🎫 [[Microsoft 365 Business Premium]] / [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]] (include P1 or P2)
- 🎫 [[Microsoft 365 F1]] / [[Microsoft 365 F3]] (include P1)
- 🎫 [[Enterprise Mobility + Security E3]] / [[Enterprise Mobility + Security E5]]

⚠ **VAR framing — FIDO2 is the answer to modern MFA-bypass phishing.** Adversary-in-the-middle phishing kits (EvilProxy, Mamba2FA, Tycoon2FA) defeat push-notification MFA and SMS OTP by proxying the real sign-in flow and stealing the session cookie. FIDO2 / passkeys break this attack class because the cryptographic challenge is bound to the legitimate relying-party origin; a proxy site on a lookalike domain can't replay it. For customers on any M365 SKU bundling Entra P1 or higher, the net-new cost to deploy FIDO2 is $25-50 per security key (one-time, per user) — dramatically cheaper than the cost of a single credential-phish-driven ransomware event. Lead with this motion for financial-services, healthcare, and government-adjacent customers on MFA-fatigued security programs.

## External links

- [Passwordless authentication options (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-passwordless)
- [Conditional Access authentication strengths (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-strengths)
