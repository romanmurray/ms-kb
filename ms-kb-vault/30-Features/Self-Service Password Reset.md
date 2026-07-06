---
type: feature
category: identity
in-skus: [Entra-ID-P1, M365-Business-Premium]
aliases: [SSPR, Password Reset]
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
tags: [feature, identity, authentication, helpdesk]
url: https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sspr-howitworks
---

# Self-Service Password Reset

> Users reset their own Entra password without calling the helpdesk — after registering one or more second factors (Authenticator app, phone, email, security questions), a forgot-password workflow on `login.microsoftonline.com` lets them authenticate with the second factor and pick a new password. **Two tier-flavored variants:** cloud-only SSPR (cloud-mastered Entra accounts) available at the Free tier, and **SSPR with writeback to on-prem Active Directory** (for hybrid-identity customers synced via Entra Connect) gated to [[Microsoft Entra ID P1]] and higher. Writeback is what turns SSPR into a full helpdesk-ticket-deflection story for hybrid customers.

## Provided by

- [[Microsoft Entra ID]] — SSPR is an Entra authentication method. The *cloud-only* flavor ships in Entra Free; *writeback* (to on-prem AD via Entra Connect) requires P1 and higher.

## Related features

- [[Multi-Factor Authentication]] — SSPR registration shares second-factor methods with MFA registration — users typically register once (Authenticator, phone) and both features consume the same factors.
- [[Passwordless Authentication]] — deploying passwordless eliminates password rotations entirely; SSPR remains valuable for break-glass password-set scenarios and for password-required hybrid workloads.
- [[Conditional Access]] — SSPR can enforce registration for CA-scoped user populations.

## Included in licenses

Tier-grouped by capability — cloud-only SSPR is universal on any Entra tenant; **writeback to on-prem AD** (the hybrid-identity unlock) is P1 and higher.

**Cloud-only SSPR — every Entra tenant (including Free):**

- 🎫 Any tenant — cloud user password reset (free)

**SSPR with on-prem writeback — Entra ID P1 and higher:**

- 🎫 [[Microsoft Entra ID P1]] / [[Microsoft Entra ID P2]] standalone
- 🎫 [[Microsoft 365 Business Premium]] (includes P1)
- 🎫 [[Microsoft 365 F1]] / [[Microsoft 365 F3]] (include P1)
- 🎫 [[Microsoft 365 E3]] (P1) / [[Microsoft 365 E5]] / [[Microsoft 365 E7]] (P2)
- 🎫 [[Enterprise Mobility + Security E3]] (P1) / [[Enterprise Mobility + Security E5]] (P2)

⚠ **VAR framing — writeback is the ROI story for hybrid-identity shops.** For cloud-only customers (all-Entra, no on-prem AD), cloud SSPR at the Free tier is already fine. The P1 unlock is **writeback to on-prem AD** — when a user resets their password through SSPR, the new password flows back to the domain controller and the user can immediately log in to domain-joined Windows workstations with the new credential. Without writeback, hybrid customers' SSPR resets *only* the cloud mirror, and the user is stuck with two passwords (old one still works on-prem, new one in cloud). For any customer running Entra Connect sync, quote P1 or a P1-including bundle for SSPR to be useful at all — cloud-only SSPR is effectively broken in hybrid tenants.

## External links

- [How it works: SSPR (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sspr-howitworks)
- [SSPR writeback (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sspr-writeback)
