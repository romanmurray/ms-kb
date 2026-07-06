---
type: product
suite: Security
category: iga
pillars: [Security]
deployment-model: [cloud]
in-skus: [Entra-Suite, M365-E7]
aliases: [Microsoft Entra ID Governance, ID Governance, Entra IDG]
part-of:
  - "[[Microsoft Entra Suite]]"
related:
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Entra ID P2]]"
  - "[[Privileged Identity Management]]"
  - "[[Microsoft Entra Suite]]"
  - "[[Microsoft Entra Agent ID]]"
  - "[[Microsoft Agent 365]]"
included-in:
  - "[[Entra Suite]]"
prerequisites:
  - "[[Microsoft Entra ID P1]]"
tags: [product, security, iga, identity-governance, lifecycle]
url: https://www.microsoft.com/en-us/security/business/identity-access/microsoft-entra-id-governance
---

# Entra ID Governance

> **Identity Governance & Administration (IGA) built on Microsoft Entra.** Lifecycle workflows, entitlement management, access reviews, and access certifications for employees, contractors, guests — and AI agents (preview as of April 2026). The SailPoint / Saviynt replacement for Entra-centric shops. GA; priced **$7 /user/month** standalone or bundled in [[Entra Suite]].

## What it is

Entra ID Governance extends the identity lifecycle and governance capabilities of Microsoft Entra ID beyond what's available in Entra ID P1 / P2 alone. Where Entra ID P2 gives you the identity and access-control primitives ([[Conditional Access]], [[Privileged Identity Management|PIM]], [[Identity Protection]]), ID Governance layers the **governance workflow plane**: who gets access to what, when, for how long, under what approvals, and with what recurring review and attestation.

### Core capabilities

- **Lifecycle workflows** — joiner / mover / leaver automation driven by HR-system integration, triggered by attribute changes
- **Entitlement management** — access packages bundling apps + groups + SharePoint sites, granted via approval workflow with auto-expiration
- **Access reviews** — recurring manager / owner / self-attestation for group membership, app assignments, role assignments
- **Access certifications** — formalized periodic certification with full audit trail for compliance (SOX, ISO 27001, SOC 2)
- **Separation of duties** — detect and block conflicting role assignments during entitlement requests
- **Agent-identity governance (preview as of April 2026)** — governance patterns (access reviews, lifecycle) extended to [[Microsoft Entra Agent ID]] populations, using the same UI used for human identities

## Cost model

- **Standalone:** **$7 /user/month** (annual commitment) — list price, one of the most expensive Entra standalone add-ons
- **Bundled:** included in [[Entra Suite]] at $12 /user/month (with [[Entra Internet Access]], [[Entra Private Access]], [[Identity Protection]], and [[Microsoft Entra Verified ID|Verified ID]]). [[Microsoft Entra ID P1]] or [[Microsoft Entra ID P2]] is required separately as a prerequisite — Suite does NOT include P1/P2 use rights.
- **Prerequisites:** [[Microsoft Entra ID P1]] minimum (every governed user needs a P1 or P2 base license). ID Governance does NOT replace P1 / P2 — it's always an add-on on top.

## Not the same as

| | What it is | Where it fits |
|---|---|---|
| **Entra ID Governance** (this note) | IGA — lifecycle, entitlements, access reviews, certifications | Governance plane: *who should have access, for how long, under what approvals* |
| **[[Microsoft Entra ID P2]]** | Identity platform with risk-based CA, PIM, Identity Protection | Access-control plane: *what is allowed right now based on risk / identity* |
| **[[Privileged Identity Management]]** (PIM) | Just-in-time elevation for admin roles (part of P2) | Admin-elevation subset; not a full IGA |
| **[[Microsoft Entra ID P1]]** | Base Entra with CA, MFA, SSO, App Proxy | Foundation SKU — required before any governance can happen |

**Rule of thumb:** P2 controls **live access decisions** (risk, sessions, PIM elevation); ID Governance controls the **lifecycle and approval processes** that decide who has access in the first place. Mature orgs want both.

## Where it surfaces

- **Microsoft Entra admin center** → Identity Governance blade (access packages, access reviews, lifecycle workflows, role assignments)
- **My Access portal** — end-user self-service for requesting access packages, responding to reviews
- **Workflows integration** — HR systems (Workday, SAP SuccessFactors, ADP) via built-in or custom connectors
- **Microsoft Graph API** — programmatic access for custom IGA integrations

## Prerequisites

- [[Microsoft Entra ID P1]] or [[Microsoft Entra ID P2]] base for every governed user
- HR-system integration (Workday / SAP / ADP) for auto-triggered lifecycle workflows — optional but materially increases value
- Role owners and application owners designated for entitlement management and access reviews

## VAR positioning

- **The SailPoint / Saviynt replacement pitch.** Customers running SailPoint IdentityNow / Identity Security Cloud / IIQ or Saviynt typically pay $10-25 /user/month all-in once professional services are amortized. ID Governance at $7 standalone (or bundled in Entra Suite) is **materially cheaper** and avoids the SailPoint-style multi-quarter implementation if the customer's app estate is primarily Entra-integrated. **Proof point:** Microsoft itself migrated off SailPoint IIQ to Entra ID Governance, saving >$1.5M/year.
- **Where third-party IGA still wins:** customers with heavy SAP, Oracle E-Business, mainframe, or other non-Entra-integrated apps. SailPoint / Saviynt have broader connector libraries. Entra ID Governance is strongest when M365 + Azure + SaaS-via-Entra are the primary estate.
- **Entra Suite math:** ID Governance standalone at $7 is already the single most expensive Entra standalone add-on. Any customer also wanting [[Entra Private Access]] or [[Entra Internet Access]] lands in [[Entra Suite]] territory ($12) — bundle math wins by the second component.
- **Agent-identity governance (preview as of April 2026) is a differentiator.** As customers deploy [[Microsoft Entra Agent ID]] and [[Microsoft Agent 365]], the question "how do we do access reviews for agents?" becomes urgent. Entra ID Governance is the first IGA product with native agent-identity coverage — SailPoint / Saviynt roadmaps are trailing. Position as "the IGA that already understands agents" for Copilot / Agent 365 customers.
- **Compliance framing:** SOX, HIPAA, ISO 27001, SOC 2 all have access-review and least-privilege requirements. ID Governance's access certification + audit trail is the direct answer. For regulated-industry customers the compliance story carries the deal.
- **Competitive landscape:** SailPoint is the category leader with the broadest capabilities and highest price. Saviynt competes on similar ground at mid-range pricing. Okta Identity Governance ($5-15 /user) competes directly for Entra-adjacent customers. CyberArk Workforce Identity Governance is niche. Entra ID Governance competes on **price + Entra-integration + agent-awareness**.

## Related

- [[Microsoft Entra ID]] — base identity platform
- [[Microsoft Entra ID P2]] — sibling add-on providing runtime access-control primitives (PIM, Identity Protection, risk-based CA); ID Governance governs *who gets access*, P2 governs *what they can do when*
- [[Privileged Identity Management]] — part of P2; ID Governance extends governance patterns beyond admin elevation
- [[Microsoft Entra Suite]] — parent bundle
- [[Microsoft Entra Agent ID]] — agent identities are now a governance target for ID Governance (preview as of April 2026)
- [[Microsoft Agent 365]] — agent governance layer that consumes ID Governance signals

## External links

- [Microsoft Entra ID Governance product page](https://www.microsoft.com/en-us/security/business/identity-access/microsoft-entra-id-governance)
- [Entra ID Governance documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/id-governance/identity-governance-overview)
- [Microsoft Entra pricing](https://www.microsoft.com/en-us/security/business/microsoft-entra-pricing)
- [Microsoft internal migration case study (Microsoft Customer Stories)](https://www.microsoft.com/en/customers/story/1805346232767723893-microsoft-microsoft-entra-id-governance-other-en-united-states)
