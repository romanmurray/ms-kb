---
type: product
suite: Security
category: identity
status: ga
pillars: [Security]
deployment-model: [cloud]
in-skus: [Agent-365, M365-E7]
aliases: [Entra Agent ID, Agent ID]
part-of:
  - "[[Microsoft Agent 365]]"
related:
  - "[[Microsoft Agent 365]]"
  - "[[Microsoft Entra ID]]"
  - "[[Entra ID Governance]]"
  - "[[Microsoft Entra Suite]]"
  - "[[Conditional Access]]"
  - "[[Identity Protection]]"
prerequisites:
  - "[[Microsoft 365 Copilot]]"
  - "[[Microsoft Entra ID]]"
tags: [product, security, identity, agent, ai]
url: https://www.microsoft.com/security/business/identity-access/microsoft-entra-agent-id
---

# Microsoft Entra Agent ID

> **Identity system for AI agents.** Gives every AI agent (autonomous or user-delegated) its own first-class identity in the Entra tenant — the same way Entra ID gives every human user an identity. Once an agent has an identity, all existing [[Microsoft Entra ID]] controls ([[Conditional Access]], [[Identity Protection]], [[Entra ID Governance|governance]], audit logs) apply to it. **GA'd May 1, 2026** alongside [[Microsoft Agent 365]].

## What it is

Microsoft Entra Agent ID is an identity and security framework that extends Microsoft Entra capabilities to AI agents. The core problem it solves: as organizations deploy assistive, autonomous, and user-like agents, those agents need identities too — so their access can be authenticated, authorized, governed, audited, and controlled with the same tools (Conditional Access, Identity Protection, lifecycle workflows) already used for humans and workloads.

Without Entra Agent ID, agents typically run under a single shared service-principal identity (or under the calling user's identity via OBO) — both patterns are hard to govern at scale and create compliance gaps as the agent population grows.

### Agent identity platform

- **Agent identities** — specialized identity constructs built for AI agents (not user accounts, not service principals)
- **Agent identity blueprints** — templates for creating individual agent identities with parent-child relationships, so thousands of agents can inherit consistent security policies from a small number of blueprints
- **Standard protocols** — OAuth 2.0, [[Model Context Protocol]] (MCP), A2A (agent-to-agent) communication
- **Discovery** — inventory of every agent identity in the tenant, including which human it acts on behalf of (OBO chain) and what blueprint it was created from

### Security and governance for agents

Every existing [[Microsoft Entra ID]] control extends to agent identities:

- **[[Conditional Access]] for agents** — same adaptive policies that gate human sign-ins
- **[[Identity Protection]] for agents** — real-time risk detection for agent behavior
- **[[Entra ID Governance]] for agents** — access reviews, entitlement management, lifecycle workflows applied to agents
- **Secure Web and AI Gateway for agents** — network-level controls on what agents can reach
- **Sign-in and audit logs for agents** — full audit trail for compliance

## Cost model

- **GA'd May 1, 2026** alongside [[Microsoft Agent 365]] — no separate pricing
- **Bundled component of [[Microsoft Agent 365]]**, not separately licensable. Per Microsoft Agent 365 overview (Microsoft Learn): "Microsoft Entra Agent ID is part of Microsoft Agent 365." Agent 365 licenses **per user** ($15/u/mo standalone or via [[Microsoft 365 E7]]), and **all OBO agents are covered under the licensed user's Agent 365/E7 license — agents don't require their own license** (per the Agent 365 Learn FAQ). Autonomous agents with their own identities (the "agentic users" described in developer docs) ride on the same per-user envelope when they act on behalf of a licensed user; multi-tenant or cross-org autonomous agents are governed via agent identity blueprints in the directory the agent acts in.

## Not the same as

This is one of the three "Entra ID-ish names" that constantly get confused:

| Product | What it identifies | Who it's for | Relationship |
|---|---|---|---|
| **[[Microsoft Entra ID]]** | **Humans + workloads** (users, groups, service principals, managed identities for Azure resources) | Every employee, guest, app | The base identity platform |
| **Microsoft Entra Agent ID** (this note) | **AI agents** (autonomous + user-delegated) | Every AI agent deployed in the tenant | An extension of Entra ID for a new identity class |
| **[[Microsoft Agent 365]]** | N/A — **governs** agent lifecycle, security, observability | IT / security / ops teams managing the agent fleet | The control plane / governance layer over Entra Agent ID |

**Rule of thumb:**
- Entra **ID** = human and app identity (mature, GA, everywhere)
- Entra **Agent ID** = identity *for agents* (GA'd May 1, 2026; auth/authz primitives)
- **Agent 365** = the management layer ON TOP of Entra Agent ID (observability, usage, governance)

## Where it surfaces

- **Microsoft 365 admin center** — Frontier opt-in, agent identity discovery
- **Microsoft Entra admin center** — agent identities appear alongside users/groups, with Conditional Access and Identity Protection policies that reference agent identity as a target
- **Microsoft Agent 365 portal** — the governance and observability UI that reads from Entra Agent ID
- **Developer tooling** — Microsoft Graph API, OAuth 2.0 endpoints, MCP for agent-to-agent auth, A2A for agent-to-agent communication

## Prerequisites

- **[[Microsoft 365 Copilot]]** license ($30/user/month) for the tenant
- **Frontier program enrollment** via M365 admin center (Copilot → Settings → User access → Copilot Frontier, enabled by a Billing Administrator)
- [[Microsoft Entra ID]] tenant (any edition — but Agent ID lifecycle features layer on [[Microsoft Entra ID P1]] / [[Microsoft Entra ID P2|P2]] for Conditional Access and Identity Protection coverage)
- Agent ID-aware client: AI applications and agent frameworks must support OAuth 2.0 / MCP / A2A to participate in the identity platform

## VAR positioning

- **The pitch is "agents are identities too."** Customers deploying Copilot + Agent 365 quickly hit governance questions: which agents exist, what can they reach, who authorized them, how do we audit their actions. Entra Agent ID gives agents first-class identity presence so existing identity controls work as-is. The objection "we can't govern AI agents" disappears once agents are visible in Entra alongside users.
- **Avoid "this is Entra ID rebranded" confusion.** It's an extension, not a rename. Customers will ask "why do I need a separate Agent ID — don't agents run as my users already?" Answer: OBO (agent acts on behalf of a user) works for simple cases; autonomous agents, multi-user agents, and cross-org agents need their own identities. The unmanaged-identity gap is real — it's how rogue agents escape governance today.
- **Pair Entra Agent ID with [[Microsoft Agent 365]].** The two are complementary and tightly coupled: Agent ID provides auth/authz primitives, Agent 365 provides the management and observability layer. Quoting one without the other leaves a gap. Frame them as a package.
- **Pair with [[Entra ID Governance]] for mature customers.** Customers who already use access reviews and entitlement management for humans will extend those same practices to agent populations — same UI, same workflows, new target class. Entra ID Governance + Entra Agent ID is the mature-customer story; less-mature customers can start with Agent 365 and add governance later.
- **Bundled with Agent 365, not separately licensable.** Quote as part of the Agent 365 SKU rather than as a standalone — because it isn't one. Customers don't license Agent ID directly; they license [[Microsoft Agent 365]] (or the [[Microsoft 365 E7]] bundle) and Agent ID rides along.
- **Competitive landscape — AI agent identity is now a contested category, not greenfield.** As of May 2026 every major identity vendor has shipped a GA product:
  - **Okta for AI Agents** — GA April 30, 2026 (EA before then). Agent discovery, credential vaulting, lifecycle — positioned as treating agents as non-human identities in Universal Directory.
  - **CyberArk Secure AI Agents Solution** — GA November 2025 (the earliest of the bunch). Privilege controls and zero-standing-privileges for agent identities. Now part of Palo Alto Networks (acquisition closed Feb 2026); "Cortex AgentiX" line expected late 2026.
  - **Ping Identity "Identity for AI"** — GA March 31, 2026. Three components (Agent IAM Core, Agent Gateway, Agent Detection) with runtime authZ and MCP support.
- **Positioning vs those competitors:** Microsoft is **not** the first-mover — CyberArk shipped six months earlier; Ping and Okta both shipped before Entra Agent ID's May 1, 2026 GA. Microsoft's differentiator is tenant-native integration: agent identities appear alongside users in the same Entra admin center, with the same Conditional Access / Identity Protection / ID Governance policies already in place for humans. For Entra-shop customers the pitch is "zero new consoles, zero new policy languages — just extend what you already run." For customers on Okta/Ping as their human IDP, Entra Agent ID is harder to sell standalone — it pulls best when bundled with [[Microsoft Agent 365]] on the governance/observability side, not as a replacement for their existing IDP's agent-identity feature.

## Related

- [[Microsoft Agent 365]] — the parent product Entra Agent ID is part of (governance + observability layer over Agent ID)
- [[Microsoft Entra ID]] — the base identity platform that Agent ID extends
- [[Entra ID Governance]] — access reviews / entitlement management / lifecycle workflows, applied to agent identities
- [[Microsoft Entra Suite]] — enterprise Entra bundle (but Agent ID is not currently part of Entra Suite — it's part of Agent 365)
- [[Conditional Access]] — policy surface that now applies to agent identities
- [[Identity Protection]] — risk detection surface for agents

## External links

- [Microsoft Entra Agent ID overview (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/agent-id/what-is-microsoft-entra-agent-id)
- [Microsoft Entra Agent ID product page](https://www.microsoft.com/security/business/identity-access/microsoft-entra-agent-id)
- [Governing Agent Identities (Entra ID Governance, Preview)](https://learn.microsoft.com/en-us/entra/id-governance/agent-id-governance-overview)
- [Secure agentic AI (Microsoft Security Blog, March 2026)](https://www.microsoft.com/en-us/security/blog/2026/03/09/secure-agentic-ai-for-your-frontier-transformation/)
- [Frontier program (Microsoft Adoption)](https://adoption.microsoft.com/copilot/frontier-program/)
