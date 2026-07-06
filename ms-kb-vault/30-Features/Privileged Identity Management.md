---
type: feature
category: identity
in-skus: [Entra-ID-P2, Entra-Suite, M365-E5, M365-E7]
aliases: [PIM, Entra PIM]
provided-by:
  - "[[Microsoft Entra ID]]"
included-in:
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Enterprise Mobility + Security E5]]"
  - "[[Microsoft Entra Suite]]"
related-features:
  - "[[Identity Protection]]"
  - "[[Access Reviews]]"
  - "[[Privileged Access Management]]"
tags: [feature, identity, security]
url: https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-configure
---

# Privileged Identity Management

> **Just-in-time, time-bound, approval-gated elevation for [[Microsoft Entra ID|Entra ID]] roles, [[Azure]] resource roles, and Entra-eligible groups.** Standing privilege becomes *eligible* — admins activate the role for a fixed duration, optionally with MFA, justification, ticket reference, and approval. Closes the *zero-standing-privilege* gap that customers care most about post-breach. Requires [[Microsoft Entra ID]] P2.

## What it does

PIM separates the *eligibility* of a role from its *active assignment*. A user can be **eligible** for Global Administrator without holding it; activating the role triggers a workflow that the customer configures:

- **Time-bound activation** — role is held for N hours (default 8, configurable down to 30 minutes), then auto-deactivates
- **MFA on activation** — optional, recommended for high-privilege roles
- **Approval gating** — required for sensitive roles; named approvers receive a request and approve / deny
- **Justification required** — free-text field captured in audit log
- **Ticket reference required** — ServiceNow / Jira / etc. ticket ID captured in audit log for traceable change control
- **Notifications** — admin / approver / requester notifications on activation events

### Scopes PIM covers

- **Entra ID directory roles** — Global Administrator, User Administrator, Application Administrator, etc. The headline use case
- **Azure resource roles** — RBAC-scoped at subscription / resource group / resource (Owner, Contributor, etc.). Same workflow applied to Azure resources
- **Privileged Access Groups** — Entra security groups with role-assignable status; activation triggers group membership for the activation window

### Access reviews + PIM analytics

- **Access Reviews integration** — periodic reviewer attestation that role eligibility is still warranted; auto-removes lapsed eligibility
- **PIM insights / analytics** — dashboards on eligibility patterns, activation frequency, just-in-time vs persistent assignments

## PIM vs M365 PAM vs Identity Protection

The three privileged-access primitives customers regularly conflate:

| | Scope | License | What activates |
|---|---|---|---|
| **Privileged Identity Management** (this note — Entra PIM) | Entra ID directory roles + Azure resource roles + Entra groups | Entra ID P2 | Role-level activation (entire role permissions for N hours) |
| **[[Privileged Access Management]]** (Microsoft 365 PAM) | Specific *tasks* in Exchange Online + Microsoft 365 admin operations | M365 E5 / O365 E5 / Purview Suite | Task-level approval (one operation, one approval) |
| **[[Identity Protection]]** | Sign-in + user risk detection | Entra ID P2 | Different problem — risk detection, not privilege elevation |

Rule: **PIM = role-level Entra/Azure elevation; M365 PAM = task-level Exchange/M365 elevation; Identity Protection = risk detection feeding Conditional Access.** All three matter; they aren't substitutes.

## Talking points

- **The fastest E5 / Entra Suite quick-win** — turning on PIM for Global Administrator + Privileged Role Administrator is a 1-day configuration that materially reduces standing-privilege risk
- **Requires Entra ID P2** — common path is M365 E5, EMS E5, or [[Microsoft Entra Suite]] (which bundles P2 use rights)
- **Pairs with [[Access Reviews]]** — PIM eligibility without periodic review drifts; Access Reviews auto-cleans
- **Audit log is the compliance artifact** — every activation creates a tamper-evident record; required reading for SOX / PCI / HIPAA / FedRAMP audit prep
- **Don't confuse with [[Privileged Access Management]] (M365 PAM)** — different scope, different license path, different problem

## Provided by

- [[Microsoft Entra ID]] P2

## Related features

- [[Identity Protection]] — risk detection (different primitive)
- [[Access Reviews]] — periodic eligibility attestation; pairs with PIM
- [[Privileged Access Management]] — M365 PAM, different scope (Exchange / M365 task-level)

## Included in licenses

- 🎫 [[Microsoft 365 E5]] (via Entra ID P2)
- 🎫 [[Microsoft 365 E7]]
- 🎫 [[Enterprise Mobility + Security E5]]
- 🎫 [[Microsoft Entra Suite]] (via bundled P2 use rights)

## External links

- [PIM overview (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-configure)
- [Plan a PIM deployment (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-deployment-plan)
