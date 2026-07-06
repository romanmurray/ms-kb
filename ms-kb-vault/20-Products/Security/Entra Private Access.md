---
type: product
suite: Security
category: ztna
pillars: [Security]
deployment-model: [cloud]
in-skus: [Entra-Suite, M365-E7]
aliases: [Microsoft Entra Private Access, Private Access]
part-of:
  - "[[Microsoft Entra Suite]]"
related:
  - "[[Entra Internet Access]]"
  - "[[Microsoft Entra Suite]]"
  - "[[Microsoft Entra ID]]"
  - "[[Conditional Access]]"
  - "[[Application Proxy]]"
included-in:
  - "[[Entra Suite]]"
prerequisites:
  - "[[Microsoft Entra ID]]"
tags: [product, security, ztna, identity, private-access, vpn-replacement]
url: https://www.microsoft.com/en-us/security/business/identity-access/microsoft-entra-private-access
---

# Entra Private Access

> **Zero Trust Network Access (ZTNA) — identity-aware per-app private reach that replaces legacy VPN.** Publishes on-prem or private-cloud apps to managed users with [[Conditional Access]] as the gate — no VPN concentrator, no broad network reach, no tunnel everyone hops onto. Paired with [[Entra Internet Access]] under the "Global Secure Access" SSE umbrella. GA July 2024. **The single most-deployed Entra Suite use case in 2026.**

## What it is

Entra Private Access is the ZTNA half of Microsoft's SSE stack. Rather than a VPN client dropping a device onto a flat private network, Private Access publishes individual applications (or groups of apps) as Conditional-Access-gated resources. The user's device, location, risk posture, and identity feed the CA decision; only authorized apps become reachable, and only for the user / session / device that passes policy. Traffic terminates at a lightweight connector running in the private environment — not a full VPN tunnel into the LAN.

### Core capabilities

- **Per-app publishing** — each app (or app group) is its own access target, gated by CA
- **Private network connectors** — lightweight agents in the customer's private environment (on-prem, Azure / AWS / GCP VNETs) reach apps on behalf of authorized users
- **Protocol support** — TCP, UDP, and (since 2025) QUIC for modern apps
- **Conditional Access everywhere** — same policy engine for app sign-ins, now gating private-app reach
- **[[Application Proxy]] evolution path** — Private Access is Microsoft's recommended successor to the legacy Entra App Proxy for publishing web apps
- **Client:** Global Secure Access Windows / macOS / iOS / Android client

## Cost model

- **Standalone:** **$5 /user/month** (annual commitment) — list price
- **Bundled:** included in [[Entra Suite]] at $12 /user/month (with [[Entra Internet Access]], [[Entra ID Governance]], [[Microsoft Entra Verified ID|Verified ID]], and [[Microsoft Entra ID P2]] use rights). Any customer attaching Private + Internet = buy Suite; any customer attaching Private + ID Governance = buy Suite. Break-even is two components.
- **Microsoft Entra ID base required** (any tier; P2 unlocks risk-based CA for private-app access).

## Not the same as

| | What it is | When to use |
|---|---|---|
| **Entra Private Access** (this note) | ZTNA — per-app, CA-gated, identity-centric private reach | Replace legacy VPN; publish private apps with zero broad network reach |
| **[[Entra Internet Access]]** | SWG — cloud proxy for internet / SaaS egress with CA | Replace web-filter appliances; gate outbound internet traffic |
| **Azure VPN Gateway** | Traditional site-to-site / point-to-site VPN | Legacy VPN scenarios; broad network reach by design (opposite posture to ZTNA) |
| **Azure Bastion** | Bastion host for RDP / SSH to Azure VMs | Admin access to Azure VMs, not general-purpose app access |
| **[[Application Proxy]]** (legacy) | Publishes web apps via Entra ID pre-auth | Legacy web-app-only scenario; Private Access is the modern replacement |

**Rule of thumb:** ZTNA (Private Access) = **least privilege, per-app, CA-gated, no VPN**. Azure VPN = **broad network reach, VPN-shaped**. These are opposite postures — don't position them as interchangeable.

## Where it surfaces

- **Microsoft Entra admin center** → Global Secure Access → Private Access (apps, connectors, policies)
- **Global Secure Access client** on managed devices
- **Private network connectors** in the customer's private environment — on-prem data centers, Azure / AWS / GCP VNETs
- **Conditional Access** — same policy surface; private apps appear as target resources

## Prerequisites

- [[Microsoft Entra ID]] tenant (any edition — P1 minimum for most scenarios; P2 for risk-based CA)
- Private network connector host(s) deployed in the private environment
- Global Secure Access client on user devices (or MDM-pushed)

## VAR positioning

- **The single highest-attach Entra Suite deal shape: VPN replacement.** Customers on Cisco AnyConnect, Palo Alto GlobalProtect, F5 BIG-IP VPN, etc., are prime targets. ZTNA is a governance + security story (least privilege, CA-gated, no broad network reach) AND an operational story (no VPN concentrators, no split-tunnel fights, CA-driven instead of ACL-driven). This is the repeatable 2026 Entra Suite motion.
- **Entra Suite math:** Private Access standalone $5; Internet Access standalone $5; Suite at $12 with both + ID Governance + Verified ID + P2 rights. Any customer doing Private + Internet lands in Suite territory; any customer doing Private + ID Governance lands in Suite territory. Break-even is two components.
- **Feature parity vs Zscaler Private Access:** ZPA (typical $6-10 /user/month list) is the ZTNA category incumbent with the most connector types, the broadest protocol support, and the deepest ops tooling. Palo Alto Prisma Access and Cloudflare Access are the other main alternatives. Microsoft's pitch is **identity integration + price + single CA plane**, not "wider feature set than ZPA." For pure-ZTNA shops where Zscaler is the incumbent, Private Access is a harder sell; for Entra-centric shops modernizing VPN, it's the default.
- **[[Application Proxy]] customers should migrate.** App Proxy is the legacy pre-auth publisher for internal web apps — Microsoft's guidance is to move to Private Access for new deployments. Use renewals as the migration inflection.
- **Pair with [[Entra Internet Access]] for full SSE.** Most customers evaluating Private Access are in parallel thinking about replacing their web proxy. Lead with the full Global Secure Access story, land the Entra Suite bundle.

## Related

- [[Entra Internet Access]] — SWG sibling; co-sold as Global Secure Access
- [[Microsoft Entra Suite]] — $12 bundle parent
- [[Microsoft Entra ID]] — identity platform supplying CA decisions
- [[Conditional Access]] — policy surface gating private-app reach
- [[Application Proxy]] — legacy predecessor for web-app publishing; Private Access is the modern path

## External links

- [Microsoft Entra Private Access product page](https://www.microsoft.com/en-us/security/business/identity-access/microsoft-entra-private-access)
- [Global Secure Access: What is Private Access (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/global-secure-access/concept-private-access)
- [Microsoft Entra pricing](https://www.microsoft.com/en-us/security/business/microsoft-entra-pricing)
