---
type: feature
category: security
in-skus: [O365-E5, Purview-Suite]
aliases: [M365 PAM, Microsoft 365 PAM, Purview PAM, Office 365 PAM]
provided-by:
  - "[[Microsoft Purview]]"
included-in:
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Office 365 E5]]"
  - "[[Microsoft Purview Suite]]"
related-features:
  - "[[Privileged Identity Management]]"
  - "[[Customer Lockbox]]"
tags: [feature, security, compliance, purview]
url: https://learn.microsoft.com/en-us/purview/privileged-access-management
---

# Privileged Access Management

> **Just-in-time, approval-gated elevation for *specific privileged tasks* in Exchange Online and Microsoft 365 admin operations.** Zero standing privilege scoped at the *task* level, with mandatory approval workflow and full audit. Distinct from Entra [[Privileged Identity Management|PIM]] — PIM elevates *roles*, M365 PAM elevates *tasks*. Both matter; they're complementary, not redundant.

## What it does

M365 PAM operates on a different abstraction than Entra PIM. Where PIM activates an entire role (Global Administrator → all Global Admin permissions for N hours), M365 PAM gates **individual privileged tasks** — a specific cmdlet, a specific operation, scoped at the task level — with a per-request approval workflow.

The flow:

1. **Admin requests** to run a privileged task (e.g. an Exchange Online mailbox-export command)
2. **Approval workflow** — a designated approver receives the request, with the cmdlet + parameters + justification visible
3. **Approver decides** — approve or deny; approved requests grant time-limited just-in-time access for *that specific task*, not the full role
4. **Task executes**, audit log captures the full chain (requester / approver / cmdlet / parameters / outcome)
5. **Access auto-expires** at the task duration boundary, no standing privilege left behind

The scope is intentionally narrower than PIM. Exchange Online has historically been a privileged-task hotspot (mailbox impersonation, content searches, journal-rule modifications) where role-level elevation grants too much; M365 PAM is the answer for that scope.

### Where it applies

- **Exchange Online** admin tasks — the primary scope (mailbox impersonation, eDiscovery, journaling, transport rules, audit log retention)
- **Microsoft 365 admin operations** — selected tenant-level tasks
- Not all M365 admin tasks are PAM-gateable; the gateable list is published in Microsoft Learn

## M365 PAM vs Entra PIM vs Identity Protection

The three privileged-access / risk-control primitives customers regularly conflate — and the M365-PAM-vs-PIM distinction is the most-asked customer question:

| | Scope | License | What activates |
|---|---|---|---|
| **Privileged Access Management** (this note — M365 PAM) | Specific *tasks* in Exchange Online + M365 admin operations | M365 E5 / O365 E5 / Purview Suite | Task-level approval (one operation, one approval) |
| **[[Privileged Identity Management]]** (Entra PIM) | Entra ID directory roles + Azure resource roles + Entra groups | Entra ID P2 | Role-level activation (entire role permissions for N hours) |
| **[[Identity Protection]]** | Sign-in + user risk detection | Entra ID P2 | Different problem — risk detection feeding Conditional Access |

Rule: **M365 PAM = task-level Exchange/M365 elevation; Entra PIM = role-level Entra/Azure elevation; Identity Protection = risk detection.** Customers needing both task-level and role-level elevation buy both — they're complementary.

### Different acronyms with the same letters

The "PAM" acronym is also used in two adjacent senses customers sometimes mean:

- **Microsoft 365 PAM** (this note) — Microsoft's first-party product for M365 task-level elevation
- **CyberArk PAM / BeyondTrust PAM / Delinea PAM / Thycotic PAM** — third-party Privileged Access Management platforms with broader scope (vault, session recording, password rotation, secret management). These are *not* what M365 PAM is. Customers running these for general-PAM duty often *also* run M365 PAM for the Exchange/M365 task scope; they aren't substitutes
- **Privileged Access Workstation (PAW)** — a hardened admin workstation pattern, distinct from PAM entirely

## Talking points

- **Distinct from Entra PIM** — task-level vs role-level. Both matter; quote both for customers serious about privileged-access hygiene
- **Exchange Online is the primary scope** — mailbox impersonation, eDiscovery, content searches, journal rules. The historical privilege-hotspot in M365
- **Available in [[Office 365 E5]] too** — not just M365 E5. Don't miss the O365-E5-only customer path
- **Compliance artifact** — every approval flow generates a tamper-evident audit log; reads cleanly into SOX / PCI / HIPAA / FedRAMP audit prep
- **Approver pool design** — separate the requester from the approver. Same-user approvals defeat the workflow; assign a privileged-access management group with separate identities
- **Not a CyberArk replacement** — for vault / session recording / general-purpose PAM, use CyberArk / BeyondTrust / Delinea. M365 PAM is the M365-task-scoped piece. Stack the two for full coverage

## Provided by

- [[Microsoft Purview]]

## Related features

- [[Privileged Identity Management]] — Entra PIM, role-level elevation; complementary primitive
- [[Customer Lockbox]] — adjacent: access control when Microsoft engineers request access to your tenant

## Included in licenses

E5-tier feature (base E5 SKUs or the Compliance add-on):

- 🎫 [[Microsoft 365 E5]] (primary path)
- 🎫 [[Microsoft 365 E7]]
- 🎫 [[Office 365 E5]]
- 🎫 [[Microsoft Purview Suite]] add-on — attaches to M365 E3 or compatible base to unlock PAM on that tenant

## External links

- [Privileged Access Management overview (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/privileged-access-management)
- [Configure PAM (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/privileged-access-management-configuration)
