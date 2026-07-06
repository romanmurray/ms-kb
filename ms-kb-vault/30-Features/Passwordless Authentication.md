---
type: feature
category: identity
aliases: [Passwordless, Passwordless sign-in]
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
  - "[[FIDO2]]"
  - "[[Windows Hello for Business]]"
  - "[[Conditional Access]]"
tags: [feature, identity, authentication, passwordless]
url: https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-passwordless
---

# Passwordless Authentication

> Eliminates the password from the sign-in flow entirely — users authenticate with [[FIDO2]] security keys or passkeys, [[Windows Hello for Business]] (PIN + biometric bound to the device's TPM), Microsoft Authenticator phone sign-in (number-match push), or certificate-based authentication. Not "MFA with a password as one factor" — there is no password in the flow. Stronger security posture (phishing-resistant, credential-stuffing-immune) **and** better user experience (no typed secrets, no password rotations) reinforce each other — a rare combination.

## Provided by

- [[Microsoft Entra ID]] — passwordless authentication methods are baseline Entra capabilities. Tenant enablement is via the Authentication methods policy; no license is required to turn on the methods themselves.

## Related features

- [[Multi-Factor Authentication]] — passwordless is the next rung: users still present a second factor (the key, the device, the biometric), but the password is absent entirely.
- [[FIDO2]] — the phishing-resistant flavor: hardware security keys and platform passkeys.
- [[Windows Hello for Business]] — the Windows-platform-authenticator flavor; a passwordless method that ships with any Windows Pro or Enterprise SKU.
- [[Conditional Access]] — CA authentication-strength policies can require phishing-resistant passwordless for admins or sensitive apps; weaker methods block at sign-in.

## Included in licenses

All three Microsoft-supported passwordless methods — FIDO2, Windows Hello for Business, Microsoft Authenticator phone sign-in — work on **every Entra tenant tier including Free**. The licensing cost is in Conditional Access: *requiring* passwordless (versus making it optional) needs P1 or higher for authentication-strength policies.

- 🎫 Any tenant — baseline passwordless registration and sign-in (free)
- 🎫 [[Microsoft Entra ID P1]] / [[Microsoft Entra ID P2]] standalone — for CA authentication-strength enforcement
- 🎫 [[Microsoft 365 Business Premium]] / [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]] (include P1 or P2)
- 🎫 [[Microsoft 365 F1]] / [[Microsoft 365 F3]] (include P1)
- 🎫 [[Enterprise Mobility + Security E3]] / [[Enterprise Mobility + Security E5]]

⚠ **VAR framing — passwordless is the deployment story, not a SKU sale.** No separate per-user license, no add-on to quote. The value-add is the **deployment project** — enrolling users in FIDO2 keys or Windows Hello, writing the Conditional Access policies that require passwordless for sensitive apps or privileged roles, communicating the rollout, and handling the few-percent-of-users who need compensating controls. For managed-services customers on M365 E3 / E5, the services motion around passwordless rollout is typically more revenue than any license attach.

## External links

- [Passwordless authentication options (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-passwordless)
- [Conditional Access authentication strengths (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-strengths)
