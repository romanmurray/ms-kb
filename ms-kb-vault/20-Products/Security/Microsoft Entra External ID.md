---
type: product
suite: Security
category: identity
pillars: [Security]
deployment-model: [cloud]
aliases: [Entra External ID, External ID, Azure AD External Identities]
related:
  - "[[Microsoft Entra ID]]"
  - "[[B2B Collaboration]]"
  - "[[Microsoft Entra Verified ID]]"
  - "[[Conditional Access]]"
prerequisites:
  - "[[Microsoft Entra ID]]"
tags: [product, security, identity, external-identity, ciam, b2b]
url: https://www.microsoft.com/en-us/security/business/identity-access/microsoft-entra-external-id
---

# Microsoft Entra External ID

> **Umbrella product for external identity on Microsoft Entra.** Consolidates two previously-separate offerings: **workforce-tenant guest access** (what the admin center and Microsoft Learn still call [[B2B Collaboration]]) and **customer-facing CIAM** (what was Azure AD B2C). The consolidation was announced in Microsoft's 2024 rebrand; the feature-level name "B2B Collaboration" persists for the workforce-invite scenario, while "External ID for customers" is the marketing framing for the CIAM scenario. **Pricing is MAU-based** — Monthly Active Users authenticating into the tenant — with a free baseline, so small external populations cost nothing. **Azure AD B2C is end-of-sale for new customers** (May 1, 2025); existing B2C tenants are supported until at least May 2030, and B2C P2 was discontinued for all customers on March 15, 2026. Net: new customer-facing identity deployments go to External ID, not B2C.

## What it is

External ID is the modern Entra framework for identities that don't belong to the hosting organization — external business partners, vendors, customers, consumer end-users of apps. Two canonical scenarios:

- **Workforce tenant — inviting external collaborators** (the B2B scenario). Partner employees sign into the home tenant with their own organizational or social account; the inviting tenant manages the invitation, resource access (via [[Conditional Access]] or entitlement management), and lifecycle. See [[B2B Collaboration]] for the feature-level detail. This scenario is what most IT admins know as "inviting a guest user."
- **Customer tenant — customer-facing CIAM** (the B2C scenario). Apps built by the organization authenticate external consumers with self-service sign-up, social identity providers (Google, Facebook, Apple), email + password, or custom attributes. Replaces Azure AD B2C as the forward-looking customer IAM platform.

Both scenarios run on the External ID product; the choice of scenario (workforce guest vs customer IAM) determines which tenant type and admin surface applies.

## Cost model

External ID is billed on **Monthly Active Users (MAU)** — unique external users who authenticate into a linked tenant within a calendar month. Structure (per Microsoft's External ID pricing page and Microsoft Learn pricing doc, last verified 2026-04):

- **First 50,000 MAU free** (Basic tier baseline) — grants a 50K free allowance across all workforce and external tenants linked to the same Azure subscription. Small external populations are effectively free.
- **Above 50,000 MAU:** per-MAU overage rate billed via the linked Azure subscription. Microsoft's published pricing page directs customers to the Azure pricing calculator for current rates rather than listing them inline; verify at quote time.
- **Premium add-ons** (billed separately):
  - **SMS phone authentication** — metered per transaction, priced by originating country (four separate meters). Applies when customer-tenant sign-up / sign-in uses SMS OTP.
  - **MFA, Conditional Access, custom domains, custom branding** — included in Basic tier for external tenants; Conditional Access for workforce-guest scenarios follows the inviting tenant's Entra licensing (P1 / P2).
- **No per-user annual license** — MAU is the only usage-billing axis, fundamentally different from workforce user licensing ([[Microsoft Entra ID P1]] / [[Microsoft Entra ID P2]]).

### What counts as MAU — workforce B2B vs customer CIAM differ

The 50K threshold applies to both scenarios, but **what gets counted differs**:

- **Workforce tenant (B2B guests)** — MAU counts **external guest users** authenticating into the tenant (`UserType=Guest` with external credentials) + internal guests (`UserType=Guest` with internal credentials). It does **not** count `UserType=Member` users — if a customer owns multiple tenants, members authenticating across their own tenants are excluded from MAU billing.
- **External tenant (customer CIAM)** — MAU counts **all users** in the external tenant regardless of UserType: consumers, business guests, admins with directory roles. No Member/Guest distinction applies in this tenant type.

**Net practical effect:** customer-CIAM deployments usually hit the 50K threshold faster than workforce-guest deployments of equivalent user count, because the counting rule is stricter.

### Scenario-specific capability gates

- **Entra ID Governance for External Identities** — only available for **workforce-B2B (business guest)** scenarios. Customer CIAM tenants cannot use ID Governance entitlement-management / access-review workflows on their customer population. Plan accordingly if governance workflows are part of the customer-identity design.
- **Legacy Azure AD External Identities P1 / P2 subscriptions** — existing B2B collaboration subscriptions under the pre-External-ID P1/P2 tier model **remain valid**. Microsoft has committed to no forced migration; upgrade options will be communicated when available.

## Azure AD B2C retirement

- **May 1, 2025:** End of sale for Azure AD B2C to **new customers**. Existing B2C tenants continue to operate.
- **March 15, 2026:** Azure AD B2C P2 discontinued for all customers.
- **May 2030:** Microsoft commits to supporting existing B2C tenants through at least this date. After that, migration to External ID is expected to be required.
- **Net for VARs:** customers asking "should we stand up B2C or External ID for a new customer-facing app?" — the answer is always External ID. B2C is a legacy platform in runoff.

## Not the same as

These five "external/guest/customer" identity terms get conflated constantly. The disambiguation:

| Term | What it is | Tenant type | Status |
|---|---|---|---|
| **Microsoft Entra External ID** (this note) | Umbrella product covering both external-identity scenarios | Workforce *and* external tenants | Current |
| **[[Microsoft Entra ID]]** | Base identity platform for the hosting org's own users + workloads | Workforce tenant | Current |
| **[[B2B Collaboration]]** | Feature under External ID for inviting external collaborators into a workforce tenant | Workforce tenant | Current |
| **External ID for customers** (CIAM) | Marketing framing for the customer-facing scenario, runs in an external tenant | External tenant | Current — the B2C successor |
| **Azure AD B2C** | Legacy customer-IAM product, separate B2C tenant type | B2C tenant | End-of-sale May 2025; supported through May 2030 |
| **[[Microsoft Entra Verified ID]]** | Verifiable credentials (issuance / presentation), not a sign-in product | Either tenant type | Current — different problem domain |

**Rule of thumb:** External ID is the **umbrella**. Workforce-side it surfaces as the B2B Collaboration feature. Customer-side it's the modern app-developer CIAM product. B2C is the legacy thing being replaced. Verified ID is unrelated (it's about VCs, not authentication).

## Where it surfaces

- **Microsoft Entra admin center** → External Identities blade — invitation policies, cross-tenant access settings, B2B collaboration controls (workforce tenant context); user flows, identity providers, custom branding (external tenant context)
- **External tenant admin surface** — separate tenant created at sign-up time for the customer-facing scenario; uses the same admin center but with a different directory selected
- **Microsoft Authentication Library (MSAL)** + **Microsoft Identity Platform** — the SDKs and OAuth 2.0 / OIDC endpoints app developers integrate against
- **Azure portal** — subscription linking and billing
- **Custom-domain DNS** — external tenants can present `auth.contoso.com` rather than the default `*.ciamlogin.com` for branded sign-in

## Prerequisites

- **Azure subscription** linked to the tenant for billing — workforce tenant must be linked to a subscription owned by an account with at least Contributor role; external tenants must be linked to subscriptions owned by a workforce tenant the customer also operates (cross-tenant subscription ownership isn't supported)
- **[[Microsoft Entra ID]] tenant** for the workforce-B2B scenario (any edition; Conditional Access for guests follows the inviting tenant's Microsoft Entra ID P1 / P2 licensing — see [[Microsoft Entra ID P1]] / [[Microsoft Entra ID P2]] for the licensed-feature surface)
- **External tenant created at app-init time** for the customer-CIAM scenario — separate from the workforce tenant, created via the Microsoft Entra admin center
- **Application registration** in the Microsoft Identity Platform if the customer-facing scenario integrates a custom app (mobile, web, SPA)

## VAR positioning

- **Buyer-persona heuristic.** The two scenarios target different buyers — get the discovery question right or you're pitching to the wrong room:
  - **Workforce-B2B (guest invitation)** — buyer is the **IT / identity admin** who already owns Entra ID. Discovery framing: "we have contractors / vendors / partners who need access to our SharePoint sites and Teams." Sells alongside [[Microsoft Entra ID P1]] / [[Entra ID Governance]] for entitlement-management workflows.
  - **Customer-CIAM (External ID for customers)** — buyer is the **app-development team** or **digital-product owner**, often outside IT. Discovery framing: "we're building a customer-facing app that needs sign-up, social login, and branded sign-in pages." Often a developer-tool decision, not an identity-admin decision. Different stakeholder, different sales motion, different objections.
- **B2C migration is the wedge.** Every Microsoft customer running Azure AD B2C as of 2026 is on a runoff timeline (May 2030 hard backstop). The migration conversation is forced — not a hypothetical. VARs with B2C customers should be having the External ID conversation now; B2C P2 already discontinued March 2026 forces upgrade timing for risk-based CA policies on consumer apps.
- **CIAM competitive landscape.** External ID for customers competes in a mature category — partner deals routinely face Auth0/Okta in the same proposal:
  - **Auth0 / Okta Customer Identity Cloud** — category leader; deepest dev-experience and SDK ecosystem; sticky once integrated. Strong default for greenfield apps where the team's already on the Okta workforce platform. Premium pricing.
  - **Ping Identity (PingOne for Customers)** — strong in regulated industries (banking, healthcare); enterprise-scale CIAM with deep MFA/risk customization; less developer-friendly than Auth0.
  - **AWS Cognito** — cheapest CIAM at the entry tier; weaker user-flow customization and admin tooling than External ID; default for AWS-shop apps.
  - **Google Identity Platform / Firebase Authentication** — strong for consumer mobile apps; weaker enterprise governance; common where the app's already on Firebase.
  - **Frontegg / Stytch / Clerk** — newer developer-first CIAM platforms with embedded UI components and modern dev experience; gaining traction in dev-led app-modernization deals.
- **Positioning vs. those competitors.** External ID's advantages: (1) MAU pricing with a 50K free tier — meaningfully cheaper than Auth0 / Okta at small scale; (2) tenant-native integration with Microsoft Entra (the same admin surface app developers' colleagues in IT already use); (3) Conditional Access policy reuse across workforce and customer scenarios; (4) Microsoft compliance and regional-deployment story for regulated industries. Where it loses: (1) developer experience and SDK polish trail Auth0 noticeably; (2) less mature progressive-profile / orchestration features; (3) onboarding learning curve is steeper for non-Microsoft-shop developers. Don't position External ID as a feature-parity rip-and-replace for a tuned Auth0 deployment — lead on price, identity consolidation with the customer's existing Entra footprint, and the Microsoft compliance posture.
- **Workforce-B2B has no real competitor.** The B2B-guest-invitation scenario is essentially unique to Microsoft because it requires deep integration with the Entra workforce tenant's CA, governance, and licensing surfaces. No third party plays in that space — the question is "use B2B Collaboration or build something custom," and custom rarely wins. Position B2B as the default for any Microsoft-shop customer with cross-tenant collaboration needs.
- **Pair with [[Entra ID Governance]] for mature workforce-B2B customers.** Customers running access reviews and entitlement management for employees can extend the same workflows to guest populations — same UI, same policies, new target class. Note: ID Governance for External Identities works for workforce-B2B scenarios *only* — customer-CIAM tenants can't use entitlement-management workflows on their consumer population (a real gap if customer-IAM governance is part of the design).
- **Bridge the buyer gap on combined deals.** Customers building a customer-facing app *and* tightening B2B-guest hygiene at the same time will quote both scenarios. The buyers are different (app dev team vs IT admin); the billing is unified (single Azure subscription, single MAU pool). Help the customer's organization realize that — it's a margin-positive consolidation that competitors structurally can't match.

## Related

- [[Microsoft Entra ID]] — base identity platform; External ID extends it for external-identity scenarios
- [[B2B Collaboration]] — the workforce-guest feature that lives under the External ID umbrella; the admin center and Microsoft Learn still use "B2B Collaboration" at the feature level
- [[Microsoft Entra Verified ID]] — sibling product; different problem domain (verifiable credentials for issuance / presentation, not sign-in authentication)
- [[Conditional Access]] — applies to external identities in both workforce and customer tenants (may require premium add-on for CIAM)

## External links

- [Microsoft Entra External ID product page](https://www.microsoft.com/en-us/security/business/identity-access/microsoft-entra-external-id)
- [External ID pricing (Microsoft Security)](https://www.microsoft.com/en-us/security/pricing/microsoft-entra-external-id)
- [External ID pricing details (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/external-id/external-identities-pricing)
- [External ID for customers documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/external-id/customers/)
- [Azure AD B2C FAQ (retirement)](https://learn.microsoft.com/en-us/azure/active-directory-b2c/faq)
