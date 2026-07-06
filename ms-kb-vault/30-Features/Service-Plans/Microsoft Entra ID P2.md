---
type: feature
category: service-plan
in-skus: [Defender-Suite, EMS-E5, Entra-Suite, M365-A5]
aliases: [Entra ID P2, AAD P2, Azure AD P2, Entra P2]
provided-by:
  - "[[Microsoft Entra ID]]"
included-in:
  - "[[Enterprise Mobility + Security E5]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
related-features:
  - "[[Microsoft Entra ID P1]]"
  - "[[Identity Protection]]"
  - "[[Privileged Identity Management]]"
  - "[[Access Reviews]]"
tags: [feature, service-plan]
---

# Microsoft Entra ID P2

> The Premium 2 tier of [[Microsoft Entra ID]]: [[Microsoft Entra ID P1|P1]] + **[[Identity Protection]] (risk-based Conditional Access), [[Privileged Identity Management]] (PIM), and Access Reviews**. The privileged-access and risk-response tier.

**Price:** $9.00 /user/month (annual commitment) for the standalone SKU. [[Microsoft Entra ID P1|P1]] is $6.00 — the $3 delta buys risk-based CA, PIM, and Access Reviews.

## What it does

Microsoft Entra ID P2 is the upper Premium tier — everything in P1 plus identity-protection, privileged-access-management, and governance review capabilities.

### Key additions over P1

- **[[Identity Protection]]** — machine-learning-driven user-risk and sign-in-risk detections (anomalous sign-in, leaked credentials, impossible travel, malware-linked IP, password spray detection), integrated with Conditional Access
- **Risk-based Conditional Access** — policies that trigger on user or sign-in risk (e.g., "if sign-in risk = high, require password change + MFA")
- **[[Privileged Identity Management]] (PIM)** — just-in-time role activation, approval workflows, and time-bound assignments for Entra and Azure roles (and PIM for Groups)
- **[[Access Reviews]]** — periodic attestation that users still need their role/group memberships
- **Entitlement Management** (previously-GA capabilities) — self-service access packages with approval workflows (note: the *full* Entitlement Management capability set requires [[Entra ID Governance]], a separate higher-tier SKU)
- **My Access portal** for end-user access requests
- **PIM Conditional Access Controls** — require MFA or authentication context at role activation
- **Full security reports** in Identity Protection (Risky Users, Risky Sign-ins, Risk Detections — P1 sees these with "limited information" only)

## Talking points

- **P2 is "identity at scale" — customers below ~100 users rarely need it day one.** The P2 delta over P1 is largely privileged-access-management and risk-based response, which only pays off when there's a meaningful number of admin roles to manage with PIM and enough sign-in volume to train the risk models. Small shops can run safely on P1 + strong Conditional Access.
- **"Access Reviews" and "Entitlement Management" in P2 are not the full governance suite.** Microsoft now sells [[Entra ID Governance]] separately, which includes Lifecycle Workflows, cross-tenant synchronization, expanded EM approval patterns, and ML-assisted access certifications. P2 covers "the parts that were generally available in P2 historically" — if a customer's RFP names Lifecycle Workflows, they need the Governance SKU, not P2 alone.
- **P2 is required for risk-based Conditional Access.** If a customer's security policy says "block sign-in when risk is high," that's P2, not P1. P1 can do device-based, location-based, app-based Conditional Access — but not the risk-based variant.
- **PIM requires P2 for every user who could be eligible, approver, or reviewer** — not just those who hold eligible roles. Count the full governance loop when sizing. Microsoft's published Contoso example: 42 PIM-managed admins (out of 50 total) + 5 approvers + 6 reviewers = 53 licenses. The 8 admins not managed through PIM don't need P2 for that role.
- **P2 also ships inside the Defender Suite FLW / Defender + Purview Suite FLW add-ons for frontline workers** and inside [[Microsoft Defender Suite]] (formerly M365 E5 Security) — worth knowing for customers who started with Business Premium and added Defender rather than upgrading to E5 outright.

## Provided by

- [[Microsoft Entra ID]]

## Related features

- [[Microsoft Entra ID P1]] — peer tier (P2 is a superset)
- [[Identity Protection]] — risk signal source, P2-gated
- [[Privileged Identity Management]] — just-in-time role elevation, P2-gated
- [[Access Reviews]] — periodic eligibility attestation, P2-gated

## Included in licenses

- 🎫 [[Enterprise Mobility + Security E5]]
- 🎫 [[Microsoft 365 E5]]
- 🎫 [[Microsoft 365 E7]] — inherits via E5

## External links

- [Microsoft Entra licensing](https://learn.microsoft.com/en-us/entra/fundamentals/licensing)
- [Microsoft Entra plans and pricing](https://www.microsoft.com/security/business/microsoft-entra-pricing)
- [Identity Protection documentation](https://learn.microsoft.com/en-us/entra/id-protection/overview-identity-protection)
- [Privileged Identity Management documentation](https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-configure)
