---
type: product
suite: Security
category: sse-swg
pillars: [Security]
deployment-model: [cloud]
in-skus: [Entra-Suite, M365-E7]
aliases: [Microsoft Entra Internet Access, Internet Access]
part-of:
  - "[[Microsoft Entra Suite]]"
related:
  - "[[Entra Private Access]]"
  - "[[Microsoft Entra Suite]]"
  - "[[Microsoft Entra ID]]"
  - "[[Conditional Access]]"
  - "[[Microsoft Defender for Cloud Apps]]"
  - "[[Microsoft Entra ID P2]]"
included-in:
  - "[[Entra Suite]]"
prerequisites:
  - "[[Microsoft Entra ID]]"
tags: [product, security, sse, swg, identity, internet-access]
url: https://www.microsoft.com/en-us/security/business/identity-access/microsoft-entra-internet-access
---

# Entra Internet Access

> **Identity-centric Secure Web Gateway (SWG) for internet and SaaS traffic.** Enforces [[Conditional Access]] policies at the network layer for employee traffic to the internet and SaaS apps — TLS inspection, web filtering, app control, plus AI-gateway controls: Prompt Injection Protection (GA), Shadow AI discovery (GA), and Secure Web AI Gateway for [[Microsoft Copilot Studio]] agents covering [[Model Context Protocol]] connector traffic (preview). Paired with [[Entra Private Access]] under Microsoft's "Global Secure Access" SSE umbrella. GA July 2024.

## What it is

Entra Internet Access is the SWG half of Microsoft's Security Service Edge (SSE) stack — a cloud-native proxy that brokers employee traffic to the internet and SaaS apps, with Conditional Access as the decision point for what each user/device can reach and under what conditions. It's what a Zscaler ZIA or Netskope deployment replaces, except the identity context comes directly from [[Microsoft Entra ID]] rather than a separately-synced directory.

### Core capabilities

- **Conditional Access for network traffic** — same policy engine used for app sign-ins, now gating outbound internet reach
- **TLS inspection + web filtering** — URL categorization, malicious-content blocking, DLP for web uploads
- **SaaS app control** — sanctioned-app enforcement; integrates with [[Microsoft Defender for Cloud Apps]] for Shadow IT discovery
- **Universal Tenant Restrictions** — prevents signing in to unmanaged tenants from managed devices
- **AI / agent gateway** — Prompt Injection Protection (network-level real-time blocking of jailbreak / injection attacks against enterprise GenAI apps; **GA**), Shadow AI discovery (visibility into unsanctioned AI apps, SaaS MCP servers, and AI-model-provider endpoints with Defender for Cloud Apps risk scoring; **GA**), Secure Web AI Gateway for Copilot Studio agents (forwards Copilot Studio agent traffic — HTTP nodes, custom connectors, MCP server connectors — through GSA for content filtering, threat intel, and DLP; **preview**)
- **Client:** Global Secure Access Windows / macOS / iOS / Android client, or branch-level via remote network connections

## Cost model

- **Standalone:** **$5 /user/month** (annual commitment) — list price
- **Bundled:** included in [[Entra Suite]] at $12 /user/month (with [[Entra Private Access]], [[Entra ID Governance]], [[Microsoft Entra Verified ID|Verified ID]], and [[Microsoft Entra ID P2]] use rights). Attach if the customer wants any **two** of the four Suite components — bundle is cheaper than separate SKUs at that point.
- **Microsoft Entra ID base required** (any tier including [[Microsoft Entra ID P1|P1]]). No [[Microsoft Entra ID P2|P2]] required for basic SWG — P2 unlocks risk-based CA against internet traffic.

## Not the same as

| | What it is | When to use |
|---|---|---|
| **Entra Internet Access** (this note) | SWG — cloud proxy for internet / SaaS traffic with CA policies | Replace legacy web-filter appliances; enforce identity-aware internet egress |
| **[[Entra Private Access]]** | ZTNA — per-app private reach replacing VPN | Replace VPN concentrators; publish private apps without a VPN client |
| **[[Microsoft Defender for Cloud Apps]]** | CASB — SaaS app discovery + sanctioned-app controls + data protection | Understand Shadow IT + govern SaaS data; complements Internet Access rather than replacing it |
| **"Global Secure Access"** | Umbrella name for Internet Access + Private Access together | Microsoft's overall SSE brand; these two products *are* Global Secure Access |

**Rule of thumb:** Internet Access covers **outbound traffic to the internet / SaaS**; Private Access covers **inbound reach to private apps**. Defender for Cloud Apps sits alongside as the CASB layer (content inspection at the SaaS side).

## Where it surfaces

- **Microsoft Entra admin center** → Global Secure Access blade (policies, traffic profiles, monitoring)
- **Global Secure Access client** — endpoint agent on Windows / macOS / iOS / Android
- **Branch / remote-network connectivity** — IPsec tunnels from branch routers to Microsoft's network edge
- **Conditional Access** — the same CA rules now target Internet Access traffic profiles as a resource

## Prerequisites

- [[Microsoft Entra ID]] tenant (any edition — P1 minimum for the vast majority of features; P2 unlocks risk-based CA)
- Global Secure Access client deployed to managed devices (or branch remote-network tunnel)
- Domain-joined or Entra-joined devices for full Conditional Access signal quality

## VAR positioning

- **The "no more web proxies" pitch.** Customers on Cisco / Zscaler / Broadcom web-filtering appliances or cloud SWGs are the target. If they're already running Entra ID as their IdP, Entra Internet Access lets them consolidate the identity layer and the network-egress layer in one policy surface — same CA rules, new target class. Eliminates directory drift between IdP and SWG.
- **Entra Suite math:** standalone Internet Access is $5/user. Adding Private Access → $10/user. Adding ID Governance → $17/user. Entra Suite bundles all four at **$12/user/month** — so if the customer wants any **two** of the four, Suite is the better buy. Model the attach profile before quoting.
- **Microsoft SSE is less mature than Zscaler / Netskope** for very-large-enterprise scenarios (deep CASB, very wide URL-category DBs, mature TLS-inspection ops). Don't position against a mature Zscaler deployment on feature parity — lead on **identity integration + price + single policy plane**. Microsoft is the default SSE for an Entra-centric shop; it's a harder sell as a rip-and-replace for a Zscaler shop with years of tuned policies.
- **AI gateway is a new differentiator.** Prompt Injection Protection (GA) and Shadow AI discovery (GA) are deployable today; the Secure Web AI Gateway for Copilot Studio agents — the surface that forwards MCP-connector traffic through GSA — is preview. Pair with [[Microsoft Entra Agent ID]] / [[Microsoft Agent 365]] talk tracks for customers doing Copilot / Agent 365 evaluations.
- **Competitive landscape:** Zscaler Internet Access ($10-15/user/month typical list) is the category incumbent with the deepest controls. Netskope is CASB-strong ($8-12/user). Cloudflare Gateway ($7+/user) is the disruptor. Palo Alto Prisma Access competes on integrated SSE + SD-WAN. Microsoft is the price leader at $5 standalone / bundled in Suite, with identity integration as the moat.

## Related

- [[Entra Private Access]] — ZTNA half of Global Secure Access; sibling product, nearly always co-sold
- [[Microsoft Entra Suite]] — the $12 bundle where Internet Access lives with the other three Suite components
- [[Microsoft Entra ID]] — identity platform supplying the user / device / risk signal for CA decisions
- [[Conditional Access]] — the policy surface that gates Internet Access traffic profiles
- [[Microsoft Defender for Cloud Apps]] — CASB complement for SaaS-side content controls
- [[Microsoft Entra ID P2]] — enables risk-based CA policies against Internet Access traffic

## External links

- [Microsoft Entra Internet Access product page](https://www.microsoft.com/en-us/security/business/identity-access/microsoft-entra-internet-access)
- [Global Secure Access overview (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/global-secure-access/overview-what-is-global-secure-access)
- [Microsoft Entra pricing](https://www.microsoft.com/en-us/security/business/microsoft-entra-pricing)
