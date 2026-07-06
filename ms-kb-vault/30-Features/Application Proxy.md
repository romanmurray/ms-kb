---
type: feature
category: identity
in-skus: [Entra-ID-P1]
aliases: [Entra Application Proxy, Azure AD Application Proxy]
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
  - "[[Single Sign-On]]"
  - "[[Conditional Access]]"
  - "[[Multi-Factor Authentication]]"
tags: [feature, identity, hybrid]
url: https://learn.microsoft.com/en-us/entra/identity/app-proxy/overview-what-is-app-proxy
---

# Application Proxy

> Publishes on-premises web applications to the internet through [[Microsoft Entra ID]] — no inbound firewall ports, no VPN concentrator, no DMZ. A lightweight connector installed inside the corporate network brokers all traffic outbound-only to the Entra App Proxy service, which sits in front of the app and applies [[Conditional Access]], [[Multi-Factor Authentication]], and [[Single Sign-On]] just as it would for a native Entra-registered SaaS app. Supports Kerberos Constrained Delegation (KCD), header-based auth, and password-vaulting SSO for legacy apps that don't speak modern SAML / OIDC.

## Provided by

- [[Microsoft Entra ID]] — Application Proxy is a P1-and-higher Entra feature. The connector is free to install; per-user licensing applies to everyone accessing proxied apps.

## Related features

- [[Single Sign-On]] — App Proxy supports KCD, header-based auth, and password-vaulting SSO modes for legacy on-prem apps.
- [[Conditional Access]] — proxied apps inherit CA policies identically to Entra-registered SaaS apps (require compliant device, MFA, country-based block, session controls).
- [[Multi-Factor Authentication]] — MFA enforcement via CA works on proxied apps even when the app itself doesn't support MFA natively.

## Included in licenses

Requires [[Microsoft Entra ID P1]] or higher on every user accessing proxied applications.

- 🎫 [[Microsoft Entra ID P1]] / [[Microsoft Entra ID P2]] standalone
- 🎫 [[Microsoft 365 Business Premium]] (includes P1)
- 🎫 [[Microsoft 365 F1]] / [[Microsoft 365 F3]] (include P1)
- 🎫 [[Microsoft 365 E3]] (P1) / [[Microsoft 365 E5]] / [[Microsoft 365 E7]] (P2)
- 🎫 [[Enterprise Mobility + Security E3]] (P1) / [[Enterprise Mobility + Security E5]] (P2)

⚠ **VAR framing — Application Proxy is the legacy-app migration bridge.** Customers migrating from ADFS / on-prem SSO don't have to re-platform legacy web apps to the cloud before getting Entra-integrated access. App Proxy lets the customer publish the app as-is, Entra-front-end the auth, and move users onto Conditional Access and MFA without touching the app's code. The **successor motion** for net-new deployments and ZTNA-first architectures is Entra Private Access (part of the Entra Suite) — which handles non-HTTP protocols (SSH, RDP, thick clients, legacy TCP/UDP apps) App Proxy doesn't cover. Position App Proxy as "the low-friction bridge you already own at P1" and Private Access as "the full ZTNA motion for everything beyond web apps."

## External links

- [What is Application Proxy (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/identity/app-proxy/overview-what-is-app-proxy)
- [Entra Private Access (successor for non-HTTP apps, Microsoft Learn)](https://learn.microsoft.com/en-us/entra/global-secure-access/concept-private-access)
