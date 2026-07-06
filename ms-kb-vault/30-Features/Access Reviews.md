---
type: feature
category: identity
in-skus: [Entra-ID-P2, Entra-Suite]
aliases: [Entra Access Reviews, Access Review]
provided-by:
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Entra ID Governance]]"
included-in:
  - "[[Microsoft Entra ID P2]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Enterprise Mobility + Security E5]]"
  - "[[Microsoft Entra Suite]]"
related-features:
  - "[[Privileged Identity Management]]"
  - "[[Conditional Access]]"
tags: [feature, identity, governance]
url: https://learn.microsoft.com/en-us/entra/id-governance/access-reviews-overview
---

# Access Reviews

> Periodic attestation that users still need the group memberships, application assignments, and role assignments they currently hold. Reviewers (the user's manager, the group owner, or the user themselves) get a recurring checklist — "confirm this user still needs this access, or it auto-expires." The core identity-governance capability for maintaining least privilege over time, and a common SOX / ISO 27001 / SOC 2 audit-evidence artifact.

## Provided by

- [[Microsoft Entra ID]] — the Access Reviews capability ships with Microsoft Entra ID P2 at the platform level.
- [[Microsoft Entra ID Governance]] — the broader IGA SKU extends Access Reviews into expanded-scope reviews (guest access packages, cross-tenant), adds access certifications with audit trail, and integrates with lifecycle workflows. P2's Access Reviews ≠ the full Governance capability.

## Related features

- [[Privileged Identity Management]] — PIM (also P2) uses recurring Access Reviews for eligible admin-role assignments; the two features ship together in P2 and are often deployed in the same rollout.
- [[Conditional Access]] — reviews govern *who is allowed over time*; Conditional Access governs *what they can do right now*. Sibling pair for identity-risk posture on the Entra P2 tier.

## Included in licenses

Tier-gated to [[Microsoft Entra ID P2]] and higher — not available in P1 or Free. Full identity-governance scope (lifecycle workflows, entitlement management with auto-expiring access packages, formal access certifications with audit trail) ships separately in Microsoft Entra ID Governance.

- 🎫 [[Microsoft Entra ID P2]] standalone ($9/user/month) — P2's core Access Review scope (group memberships, app assignments, role assignments)
- 🎫 [[Microsoft 365 E5]] / [[Microsoft 365 E7]] (include P2)
- 🎫 [[Enterprise Mobility + Security E5]] (includes P2)
- 🎫 [[Microsoft Entra Suite]] ($12/user/month) — P2 use rights plus Microsoft Entra ID Governance for the full IGA capability set

⚠ **VAR framing — P2 Access Reviews ≠ full IGA.** The Access Reviews capability in Entra ID P2 covers the "what was GA in P2 historically" scope: group-membership reviews, app-assignment reviews, role-assignment reviews, user self-attestation. The **full governance scope** — joiner/mover/leaver lifecycle workflows, entitlement-management access packages with approval flows, cross-tenant governance, formal access certifications with regulator-ready audit trail — ships in Microsoft Entra ID Governance as a separate higher-tier SKU ($7/user/month standalone, bundled in [[Microsoft Entra Suite]]). Customers running regulated-industry audit programs (SOX, HIPAA, ISO 27001 at scale) need ID Governance, not P2 alone. Quote P2 for the "clean up stale permissions and run yearly attestation" motion; quote ID Governance for the "RFP names SailPoint / Saviynt" motion.

## External links

- [Access reviews overview (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/id-governance/access-reviews-overview)
- [Microsoft Entra ID Governance product page](https://www.microsoft.com/en-us/security/business/identity-access/microsoft-entra-id-governance)
