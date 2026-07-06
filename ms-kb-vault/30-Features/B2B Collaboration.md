---
type: feature
category: identity
aliases: [B2B, Entra B2B, External Collaboration, Guest Access]
provided-by:
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Entra External ID]]"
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
  - "[[Conditional Access]]"
  - "[[Multi-Factor Authentication]]"
tags: [feature, identity, external-id]
url: https://learn.microsoft.com/en-us/entra/external-id/what-is-b2b
---

# B2B Collaboration

> The workforce-tenant side of Microsoft Entra External ID: invite external business partners (suppliers, contractors, customer-facing reps from another org) into your tenant as **guest users**, and they authenticate with their **home identity** — their own Entra tenant, a Microsoft account, a Google or Facebook social identity, or email-OTP. No shared credentials, no separate guest account to rotate, no helpdesk ticket when the guest's password expires on the partner's side. Cross-tenant access settings determine what the guest can reach, and Conditional Access treats them the same way as internal users.

## Provided by

- [[Microsoft Entra ID]] — B2B Collaboration is one of two capabilities inside [[Microsoft Entra External ID]] (the other being "External ID in external tenants" for consumer-facing / CIAM apps). Workforce-tenant B2B is by far the more common motion for M365 customers.

## Related features

- [[Conditional Access]] — guest sessions honor CA policies the same way internal users do; cross-tenant access settings let the resource tenant trust MFA / device-compliance claims from the guest's home tenant so the guest doesn't get double-challenged.
- [[Multi-Factor Authentication]] — guest MFA can be enforced by the resource tenant's CA policies or trusted from the home tenant's claim via cross-tenant access trust settings.

## Included in licenses

**Core B2B Collaboration — invite + authenticate + access — is included with every Entra ID tenant including Free.** Microsoft's External ID monthly-active-user (MAU) billing model covers the first 50,000 MAU/month free across all tiers, which covers nearly every M365 customer's guest-collaboration load. Advanced capabilities — self-service sign-up user flows, Conditional Access for external users with risk-based policies, custom-branded guest sign-in experiences, entitlement management for access packages — require Entra ID P1 or P2 on the *inviting* tenant, and MAU above the free tier is metered per-MAU under External ID pricing.

- 🎫 Any tenant — baseline guest invite + authenticate + collaborate (free up to External ID MAU limits)
- 🎫 [[Microsoft Entra ID P1]] / [[Microsoft Entra ID P2]] standalone — for advanced CA and entitlement-management features
- 🎫 [[Microsoft 365 Business Premium]] / [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]] (include P1 or P2)
- 🎫 [[Microsoft 365 F1]] / [[Microsoft 365 F3]] (include P1)
- 🎫 [[Enterprise Mobility + Security E3]] / [[Enterprise Mobility + Security E5]]

⚠ **VAR framing — "B2B Collaboration" and "External ID" are the same product family now.** Microsoft's 2024 rebrand consolidated B2B Collaboration (workforce-tenant guest access) and Azure AD B2C (customer-facing consumer identity) under the Microsoft Entra External ID umbrella. "B2B Collaboration" continues as the Microsoft Learn topic name and the feature name in the Entra admin center — but "External ID" is the product name on the pricing page and in all newer marketing. **Azure AD B2C is end-of-sale for new customers as of May 1, 2025**; existing B2C tenants continue indefinitely, but net-new customer-identity deployments route through External ID's external-tenant configuration instead. On a quote, expect B2B usage to appear as "External ID monthly active users (MAU)" — 50,000 MAU/month free, then per-MAU pricing for the core B2B collaboration tier and higher per-MAU pricing for premium-authentication features.

## External links

- [B2B collaboration overview (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/external-id/what-is-b2b)
- [Microsoft Entra External ID overview (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/external-id/external-identities-overview)
- [External ID pricing (Microsoft Entra)](https://www.microsoft.com/en-us/security/business/microsoft-entra-external-id-pricing)
