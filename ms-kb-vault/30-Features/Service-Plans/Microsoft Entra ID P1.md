---
type: feature
category: service-plan
in-skus: [EMS-E3, Entra-ID-P2, M365-A3, M365-E3, M365-F3, Teams-Rooms-Pro]
aliases: [Entra ID P1, AAD P1, Azure AD P1, Entra P1]
provided-by:
  - "[[Microsoft Entra ID]]"
included-in:
  - "[[Enterprise Mobility + Security E3]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 F1]]"
  - "[[Microsoft 365 F3]]"
related-features:
  - "[[Microsoft Entra ID P2]]"
  - "[[Conditional Access]]"
  - "[[Multi-Factor Authentication]]"
  - "[[Self-Service Password Reset]]"
  - "[[Application Proxy]]"
tags: [feature, service-plan]
---

# Microsoft Entra ID P1

> The Premium 1 tier of [[Microsoft Entra ID]]: Conditional Access, MFA with rich factors, dynamic/self-service groups, group-based licensing, SSPR with on-prem writeback, Application Proxy, Entra Connect Health, and hybrid identity tooling. **This is the identity floor for any serious enterprise deployment** — below P1 (the Free tier) lacks Conditional Access entirely.

**Price:** $6.00 /user/month (annual commitment) for the standalone SKU. [[Microsoft Entra ID P2|P2]] is $9.00 — the $3 delta buys risk-based CA, PIM, and Access Reviews.

## What it does

Microsoft Entra ID P1 is the baseline Premium tier of Microsoft's cloud identity and access management service. Everything in Entra ID Free — directory, SSO to thousands of SaaS apps, basic MFA via Microsoft Authenticator, security defaults, basic reporting — plus the rich identity-governance and hybrid-identity features below.

### Key additions over Entra ID Free

- **Conditional Access** — policy-based access control (device state, location, risk, app, session controls). The headline P1 feature.
- **Full MFA** — all second-factor methods (phone call, SMS, hardware tokens, FIDO2 keys, certificate-based auth), plus fraud alerts, MFA reports, trusted IPs, custom caller ID/greetings, MFA for on-premises applications
- **Self-Service Password Reset (SSPR) with writeback** — end-user password reset including writeback to on-prem Active Directory (Free SSPR is cloud-only)
- **Dynamic membership groups** and **group-based licensing**
- **Application Proxy** — publish on-prem web apps to the internet via Entra ID without opening inbound firewall ports
- **[[Microsoft Entra Connect Health]]** — monitoring for Entra Connect sync and on-prem AD
- **Cloud App Discovery** — identify Shadow IT via log analysis
- **Custom role-based access control (RBAC)** in Entra
- **Administrative units** — delegate admin scope to subsets of users/devices
- **Cross-tenant synchronization** (source tenant requires P1)
- **Identity governance dashboard**, basic terms-of-use attestation, basic provisioning logs

## Talking points

- **P1 is the minimum viable enterprise identity tier.** Any customer running SaaS apps, BYOD, hybrid AD, or remote workers needs Conditional Access — which means P1 or higher. The Free tier's lack of Conditional Access means no device-compliance enforcement, no location-based policies, no app-scoped session controls. Free-tier-only is acceptable only for very small shops with no compliance requirements.
- **SSPR with writeback is the hybrid-identity unlock.** Customers running Entra Connect sync from on-prem AD need writeback to let end users reset passwords and have it flow back to the domain controller. That's P1+ only; Free's SSPR doesn't write back.
- **The P1 → P2 step-up is often smaller than customers think.** P1 already includes the identity-governance *dashboard* and basic entitlement-management building blocks. P2 adds the *risk-based* CA, PIM, and full Access Reviews — valuable, but customers without privileged admin tiers or high-regulatory exposure often don't need P2 day one.
- **Business Premium is the cheapest entry to P1 for SMB.** [[Microsoft 365 Business Premium]] includes Entra ID P1 plus Intune Plan 1, Defender for Business, and the full Office/Exchange/SharePoint/Teams stack. A 25-user customer gets the entire identity + endpoint + productivity stack for less than standalone P1 + Office would cost.
- **Conditional Access features work even when the license expires** (existing policies viewable and deletable but not updatable) — Microsoft's published "grace period" behavior lets customers plan migration off P1 without immediate security posture collapse.

## Provided by

- [[Microsoft Entra ID]]

## Related features

- [[Microsoft Entra ID P2]] — peer tier, adds risk-based CA, PIM, Access Reviews
- [[Conditional Access]] — the headline P1 feature
- [[Multi-Factor Authentication]] — full MFA factors gated to P1+
- [[Self-Service Password Reset]] — SSPR with writeback is P1+
- [[Application Proxy]] — on-prem app publishing without inbound ports

## Included in licenses

- 🎫 [[Enterprise Mobility + Security E3]]
- 🎫 [[Microsoft 365 Business Premium]]
- 🎫 [[Microsoft 365 E3]]
- 🎫 [[Microsoft 365 F1]]
- 🎫 [[Microsoft 365 F3]]

## External links

- [Microsoft Entra licensing](https://learn.microsoft.com/en-us/entra/fundamentals/licensing)
- [Microsoft Entra plans and pricing](https://www.microsoft.com/security/business/microsoft-entra-pricing)
- [Conditional Access documentation](https://learn.microsoft.com/en-us/entra/identity/conditional-access/overview)
