---
type: product
suite: Security
category: identity
pillars: [EMS, Security]
deployment-model: [cloud]
in-skus: [Defender-Suite, EMS-E3, EMS-E5, Entra-ID-P1, Entra-ID-P2, M365-A3, M365-A5, M365-Business-Premium, M365-E3, M365-E5, M365-E7, M365-F1, M365-F3]
aliases: [Entra ID, AAD, Azure AD, Azure Active Directory]
part-of:
  - "[[Microsoft Security]]"
provides:
  - "[[Single Sign-On]]"
  - "[[Multi-Factor Authentication]]"
  - "[[Conditional Access]]"
  - "[[Identity Protection]]"
  - "[[Privileged Identity Management]]"
  - "[[Access Reviews]]"
  - "[[Self-Service Password Reset]]"
  - "[[B2B Collaboration]]"
  - "[[Application Proxy]]"
included-in:
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 E3]]"
  - "[[Enterprise Mobility + Security E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Enterprise Mobility + Security E5]]"
  - "[[Microsoft Entra ID P1]]"
  - "[[Microsoft Entra ID P2]]"
  - "[[Microsoft Entra Suite]]"
related:
  - "[[Microsoft Intune]]"
  - "[[Microsoft Defender for Cloud Apps]]"
  - "[[Microsoft Defender for Identity]]"
  - "[[Microsoft Purview]]"
  - "[[Active Directory]]"
tags: [product, security, identity]
url: https://learn.microsoft.com/en-us/entra/identity/
---

# Microsoft Entra ID

> Microsoft's cloud identity service — formerly Azure Active Directory, rebranded April 2023. Single sign-on, MFA, conditional access, and identity protection for M365, Azure, D365, Power Platform, and 50,000+ third-party SaaS apps. **Not the same as** [[Active Directory]] — see the disambiguation table below.

## What it is

The identity backbone for the entire Microsoft cloud — M365, Azure, D365, Power Platform — plus 50,000+ third-party SaaS apps via SAML / OIDC. Sold in tiers: **Free → P1 → P2 → Entra Suite (add-on)**. Most M365 commercial SKUs include a tier of Entra ID; pricing tracks through Entra ID standalone SKUs and the Entra Suite umbrella for premium scenarios.

## Tier capability matrix

The single most-asked customer question is "what do I get at each tier?" Microsoft's pricing page splits Free / P1 / P2; the Entra Suite is a separately-licensed add-on bundle layered on top of P2.

| Capability | Free | P1 | P2 | Entra Suite (add-on) |
|---|---|---|---|---|
| **SSO to SaaS apps** | 10 apps/user | unlimited | unlimited | unlimited |
| **Self-service password change / reset** | change only (cloud users) | reset + write-back to AD | full | full |
| **MFA** | basic, all-or-nothing | per-user + via [[Conditional Access]] | per-user + via CA | per-user + via CA |
| **[[Conditional Access]]** | — | ✓ | ✓ | ✓ |
| **Application Proxy** | — | ✓ | ✓ | superseded by [[Entra Private Access]] |
| **Dynamic groups / advanced group management** | — | ✓ | ✓ | ✓ |
| **Hybrid Identity (Entra Connect / Connect Health)** | sync only | ✓ + Connect Health | ✓ | ✓ |
| **[[Identity Protection]]** (sign-in / user risk) | — | — | ✓ | ✓ |
| **[[Privileged Identity Management]] (PIM)** | — | — | ✓ | ✓ |
| **[[Access Reviews]]** (basic) | — | — | ✓ | full ID Governance |
| **Entitlement Management (basic)** | — | — | ✓ | full ID Governance |
| **[[Entra ID Governance]] (full)** | — | — | — | ✓ |
| **[[Entra Internet Access]] (SWG / SSE)** | — | — | — | ✓ |
| **[[Entra Private Access]] (ZTNA, App Proxy successor)** | — | — | — | ✓ |
| **[[Microsoft Entra Verified ID]]** | core issuance/verify | core | core | ✓ |

The Entra Suite supersets P2 — buying Entra Suite covers all base + governance + network-side identity capabilities for one user.

## Conditional Access vs Identity Protection

This is the **P1 vs P2 distinction customers regularly miss**. Both are policy engines that gate authentication, but they sit at different layers:

- **[[Conditional Access]] (P1)** — the policy engine. "If user X is in group Y signing in to app Z from device with state W, then require MFA / require compliant device / block." Static signal evaluation; the cornerstone of a Zero Trust posture.
- **[[Identity Protection]] (P2)** — the **risk signal source**. Behavioral analytics and machine-learning detections produce **sign-in risk** (this individual login looks suspicious) and **user risk** (this account looks compromised) signals. Identity Protection itself blocks nothing; its outputs are consumed as Conditional Access conditions ("if sign-in risk = High, require MFA + force password reset").

**Net practical answer:** P1 is mandatory baseline for Zero Trust. P2 is the ML-driven risk layer that turns CA from static rules into adaptive policy. Customers who deploy CA without Identity Protection are running half a Zero Trust posture — every PIM customer should also be lighting up P2 risk-based CA policies.

## External identity — three boundary topics, one product family

External-identity terminology is confusing because Microsoft has been renaming and consolidating these for years. The current state (April 2026):

- **[[B2B Collaboration]]** — workforce-tenant feature for inviting external partners / vendors / contractors as guest users. Lives **under the [[Microsoft Entra External ID]] umbrella** but the admin center and Microsoft Learn still use the "B2B Collaboration" feature name.
- **[[Microsoft Entra External ID]] for customers** (CIAM) — modern customer-facing identity platform. Apps integrate via OAuth 2.0 / OIDC; supports self-service sign-up, social IdPs (Google, Facebook, Apple), email + password. **Replaces Azure AD B2C.**
- **Azure AD B2C** — legacy CIAM platform. End of sale to new customers May 1, 2025; B2C P2 discontinued March 15, 2026; existing B2C tenants supported through May 2030. **Net for new deployments: External ID, not B2C.**

See [[Microsoft Entra External ID]] for the MAU pricing model, B2C migration timeline, and CIAM competitive landscape detail. This note covers the workforce side; the customer-IAM side has its own buyer (app dev team, not IT admin).

## Entra family — what's separately licensed

Several Entra-family products that orbit base Entra ID are **separately licensed** (not included in P1 or P2):

- **[[Entra ID Governance]]** — full entitlement management, lifecycle workflows, advanced access reviews, separations-of-duties. Bundled in Entra Suite or sold standalone.
- **[[Microsoft Entra Permissions Management]]** — multi-cloud CIEM (formerly CloudKnox); Azure + AWS + GCP entitlements. Standalone product, included in Entra Suite.
- **[[Microsoft Entra Verified ID]]** — verifiable credentials issuance / presentation. Core issuance/verification is included in any Entra ID; premium scenarios (face-check, custom credentials) are paid.
- **[[Entra Internet Access]] / [[Entra Private Access]]** — Microsoft's SSE / ZTNA stack. Included in Entra Suite; not in P1 or P2.
- **[[Microsoft Entra Suite]]** — the bundle SKU that aggregates all of the above into one per-user license.
- **[[Microsoft Entra Agent ID]]** — identity for AI agents (**GA'd May 1, 2026**); the underlying identity model for [[Microsoft Agent 365]] (**GA'd May 1, 2026**).

## Part of

- ⬆ Suite: [[Microsoft Security]]

## Provides these features

- [[Single Sign-On]] (SSO)
- [[Multi-Factor Authentication]] (MFA)
- [[Conditional Access]] (P1)
- [[Identity Protection]] (P2 — risk-based policies)
- [[Privileged Identity Management]] (PIM, P2)
- [[Access Reviews]] (P2)
- [[Self-Service Password Reset]]
- [[B2B Collaboration]]
- [[Application Proxy]] (P1; being superseded by Entra Private Access for new deployments — Entra Suite license)

## Included in licenses

- 🎫 **Free** — included with any Microsoft cloud service signup; baseline SSO + basic MFA + B2B
- 🎫 **P1** — [[Microsoft 365 Business Premium]], [[Microsoft 365 E3]], [[Enterprise Mobility + Security E3]]
- 🎫 **P2** — [[Microsoft 365 E5]], [[Microsoft 365 E7]], [[Enterprise Mobility + Security E5]]
- 🎫 [[Microsoft Entra ID P1]] / [[Microsoft Entra ID P2]] standalone
- 🎫 Premium beyond P2 — [[Microsoft Entra Suite]]

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Entra ID** (this note) | Cloud identity platform; OAuth 2.0 / OIDC / SAML; Conditional Access | [[Active Directory]] | **The single most common customer confusion.** Entra is **cloud**, Microsoft-hosted, token-based, applies **Conditional Access**. AD is **on-prem**, runs on domain controllers, **Kerberos/NTLM**, applies **Group Policy**. The April 2023 Azure AD → Entra ID rebrand was specifically meant to end this confusion. Most enterprises run **both** (AD on-prem + Entra in cloud, synced via [[Hybrid Identity with Entra Connect\|Entra Connect]]). |
| **[[Active Directory]] (AD DS)** | On-prem Kerberos/NTLM directory in Windows Server | Entra ID | See above row. The AD note has the full "Not the same as" table covering AD DS / AD CS / AD FS / AD LDS / AD RMS. |
| **Entra Domain Services (Entra DS)** | Microsoft-managed AD-style directory in Azure | Entra ID | A **managed AD** flavor for legacy apps that need Kerberos / LDAP / GPO but whose owner doesn't want to run DCs. Different product, different licensing — rarely the right answer for general hybrid identity. [[Hybrid Identity with Entra Connect\|Entra Connect]] is the default. |
| **[[Microsoft Entra External ID]]** | External-identity umbrella (workforce B2B + customer CIAM) | Entra ID | Extends Entra ID for guest and customer-facing scenarios. MAU-billed, not per-user-licensed. Has its own dedicated note — see for the B2C migration path. |
| **Azure AD / AAD** | Old name for Entra ID | Entra ID | **Rebranded April 2023.** Not a current product name. Don't carry forward in customer-facing materials. |
| **[[Microsoft Defender for Identity]]** | ITDR sensor for AD / AD CS / AD FS behavioral threats | Identity Protection | Different surface. MDI watches **on-prem AD** authentication traffic for behavioral attacks (Kerberoasting, DCSync). [[Identity Protection]] watches **cloud Entra** sign-ins for risk signals. Most enterprises run both; they cover complementary surfaces. |
| **[[Microsoft Entra Permissions Management]]** | Multi-cloud CIEM (Azure + AWS + GCP entitlements) | Entra ID | Different problem domain — this is about resource-permission entitlements across clouds, not user authentication. Formerly CloudKnox. |

**Rule of thumb:** if it's cloud, token-based, applies Conditional Access, or is "tenant"-scoped, it's **Entra**. If it's on-prem, Kerberos-based, reads Group Policy, or joins a "domain," it's **AD**.

## Integrates with

- Everything Microsoft. Specifically:
  - [[Microsoft Intune]] (Conditional Access compliance signal source)
  - [[Microsoft Defender for Cloud Apps]] (cloud app visibility + control)
  - [[Microsoft Defender for Identity]] (on-prem identity behavioral threats; complements Identity Protection)
  - [[Microsoft Purview]] (compliance / DLP / sensitivity labels — Entra identity is the auth backbone)
  - [[Active Directory]] via [[Hybrid Identity with Entra Connect]]

## VAR positioning

- **"AAD" is dead naming.** Call it Entra ID. Tenants and Graph APIs still expose "directory" terms internally, but customer-facing materials, slide decks, and quotes should all use Entra ID. Partners still saying "Azure AD" in 2026 sound dated.
- **Conditional Access (P1) is the cornerstone of Zero Trust.** Every Zero Trust conversation starts here. Customers without P1 don't have a Zero Trust posture, full stop — they have static MFA at best.
- **PIM (P2) is a quick win.** Most customers don't have PIM turned on, even after buying P2 or E5. Standing-access elimination for Global Admin / Security Admin / Billing Admin is the highest-leverage 2-day services engagement.
- **Identity Protection is the half customers leave on the table.** P2 includes it but most customers haven't deployed risk-based CA policies. Static CA + risk-based CA together is the actual Zero Trust posture; static-only is incomplete.
- **Entra Suite is a real consolidation play, not a renaming.** ID Governance + Internet Access + Private Access + Verified ID + Permissions Management together replace a stack of point products (CyberArk for PIM extensions, Zscaler / Netskope for SSE, Okta workforce for federation). Where Microsoft's pieces are mature enough, the consolidation math wins; where they're not (Internet Access threat catalog vs Zscaler's), it's a "good enough plus identity-native" position rather than feature parity.
- **Entra Agent ID + Agent 365.** AI-agent identity is the new 2026 procurement axis. Agent ID provides per-agent identity (so Conditional Access can apply to agent sessions); Agent 365 layers governance + lifecycle on top. Both GA'd May 1, 2026; verify integration shipping scope at quote time per `feedback_integration_ga_status_tagging`.

## Talking points

- "AAD" is the old name — call it Entra ID
- Conditional Access (P1) is the cornerstone of any Zero Trust conversation
- PIM (P2) is a quick win — most customers don't have it turned on
- Identity Protection (P2) is the risk-based CA layer; static CA without risk signals is half a Zero Trust posture
- B2C is in runoff — new customer-facing apps go to External ID
- Entra Agent ID is what powers Agent 365's per-agent identity model

## External links

- [Entra documentation](https://learn.microsoft.com/en-us/entra/)
- [Entra pricing](https://www.microsoft.com/en-us/security/business/microsoft-entra-pricing)
- [Compare Entra ID editions](https://www.microsoft.com/en-us/security/business/microsoft-entra-id-pricing)
