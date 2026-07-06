---
type: product
suite: Security
category: ciem
pillars: [Security]
deployment-model: [cloud]
aliases: [Permissions Management, Entra Permissions Management, CIEM, CloudKnox]
related:
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Microsoft Defender for Cloud Apps]]"
vendor: Microsoft
status: ga
part-of:
  - "[[Microsoft Entra ID]]"
tags: [product, security, entra, ciem, multicloud]
url: https://learn.microsoft.com/en-us/entra/permissions-management/
---

# Microsoft Entra Permissions Management

> **Multi-cloud Cloud Infrastructure Entitlement Management (CIEM).** Discovers, right-sizes, and continuously monitors permissions across Microsoft Azure, Amazon Web Services, and Google Cloud — not just Microsoft tenants. Acquired from CloudKnox Security in 2021; now branded as part of the Microsoft Entra family. Standalone SKU (separate from [[Microsoft Entra ID]] P1/P2).

## What it is

CIEM is a category that emerged because cloud IAM (especially AWS) ships with default permissions that are massively over-provisioned. Permissions Management answers: *"Across all my clouds, who has what permissions, which permissions are actually being used, and which can I safely remove without breaking workloads?"*

**Capabilities:**

- **Cross-cloud discovery** — connects to Azure subscriptions, AWS accounts (organizations + member accounts), GCP projects via API; enumerates all identity-permission pairs (users, groups, service principals, IAM roles).
- **Permissions Creep Index (PCI)** — proprietary score showing the gap between assigned permissions and used permissions. High PCI = lots of unused permissions = high blast radius if the identity is compromised.
- **Right-sizing recommendations** — suggests minimum-viable role bindings based on observed activity (e.g., "this AWS IAM role used only `s3:GetObject` for 90 days; replace 'PowerUser' policy with a scoped policy").
- **Anomaly detection** — alerts on identities accessing previously-unused services, escalating privileges, or behaving outside historical patterns.
- **Just-in-time (JIT) access** — request-and-approve workflow for elevating permissions temporarily, similar to [[Privileged Identity Management]] but for cloud-resource permissions across multiple clouds.

## Part of

- ⬆ Family: Microsoft Entra (the identity portfolio — see [[Microsoft Entra ID]] for the directory product)
- 🎫 Standalone SKU; not bundled in [[Microsoft Entra ID]] P1 / P2 / Suite as of April 2026

## Included in licenses

<!-- Populated by enrich.py from reverse links. Standalone SKU; not bundled in any base SKU as of April 2026. -->

## Talking points (VAR lens)

- **Multi-cloud is the wedge.** Customers running Azure-only often dismiss CIEM ("we have Conditional Access + PIM"). The pitch lands when they're also running AWS or GCP and have no single pane for permissions across clouds. AWS in particular is where PCI scores are typically highest — AWS managed policies (like `PowerUserAccess`) are massively over-permissioned by default.
- **Distinct from Entra ID Governance.** Entra ID Governance is *identity* lifecycle (provisioning, access reviews, entitlement management for Entra-managed identities). Permissions Management is *cloud resource* permissions — IAM roles, resource policies, service-principal bindings inside AWS/Azure/GCP. Different surface; different value prop.
- **Distinct from Defender for Cloud.** Defender for Cloud has overlap (CSPM identity-misconfiguration findings) but isn't a CIEM product. Permissions Management is purpose-built for the over-permissioning + right-sizing motion.
- **CloudKnox heritage matters.** Mature, multi-cloud-from-day-one product (CloudKnox launched 2018). UI and workflows are not Microsoft-portal-native in the way Entra ID is — different feel from the rest of the Entra portfolio.

## Integrates with

- [[Microsoft Entra ID]] — uses Entra identities for Microsoft Permissions Management portal access (RBAC for the CIEM tool itself)
- [[Microsoft Defender for Cloud]] — Permissions Management findings can flow into Defender for Cloud as recommendations
- [[Microsoft Defender for Cloud Apps]] — anomaly signals correlate with MDA cloud-app activity for behavioral context

## External links

- [Microsoft Entra Permissions Management documentation](https://learn.microsoft.com/en-us/entra/permissions-management/)
- [Permissions Management overview](https://www.microsoft.com/en-us/security/business/identity-access/microsoft-entra-permissions-management)
