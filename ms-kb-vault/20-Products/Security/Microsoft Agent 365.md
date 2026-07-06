---
type: product
suite: Security
category: ai-governance
pillars: [Security]
deployment-model: [cloud]
aliases: [Agent 365, A365]
provides:
  - "[[Microsoft Entra Agent ID]]"
related-features:
  - "[[Agent governance]]"
  - "[[Model Context Protocol]]"
related:
  - "[[Microsoft Defender XDR]]"
  - "[[Microsoft Defender for AI]]"
  - "[[Microsoft Purview DSPM for AI]]"
  - "[[Microsoft 365 Copilot]]"
  - "[[Copilot Studio]]"
  - "[[Azure AI Foundry]]"
  - "[[Microsoft 365 E7]]"
tags: [product, security, ai, agents, governance]
status: ga
url: https://www.microsoft.com/en-us/microsoft-agent-365
---

# Microsoft Agent 365

> Tenant-scoped control plane for AI agents — discover, govern, secure, and observe agents across the enterprise. Agents authored anywhere ([[Copilot Studio]], [[Azure AI Foundry]] Agent Service, partner platforms like Adobe / ServiceNow / Workday / Glean / LangChain / CrewAI) flow through the same identity / access / audit fabric once registered, regardless of which [[Model Context Protocol|MCP]] servers they consume. **GA'd May 1, 2026.** **NOT an agent builder** — see *Not the same as* below for the most common conflation.

## What it actually is

A governance and security layer that extends [[Microsoft Entra ID]], [[Microsoft Purview]], [[Microsoft Defender XDR]], and the M365 admin center to apply to AI agents (Microsoft, third-party, and homegrown). The capability story lives on the [[Agent governance]] feature note; this note covers the product / SKU side — what you buy, what ships in the box, and how it sits relative to neighboring agent products.

## Pricing

- **$15/user/month standalone** as of GA on May 1, 2026 (per Microsoft Ignite 2025 announcement; the public Agent 365 product page directs to "Contact Sales" for confirmation — verify at quote time)
- Bundled in [[Microsoft 365 E7]] (Frontier Suite) at $99/u/mo all-in
- **Licensing mechanic (per Microsoft Learn FAQ):** Agent 365 is licensed **per user**. **All agents acting on behalf of (OBO) a licensed user are covered under that user's Agent 365 or M365 E7 license — agents don't require their own license.** This is the procurement-math correction customers ask about most: don't quote "1 Agent 365 license per agent." The license attaches to the human; agents the human invokes ride on it.

## Provides

- **Agent Registry** — discovery of agents from Microsoft, partners (Adobe, Cognition, Databricks, Glean, ServiceNow, Workday), and custom (Copilot Studio, Azure AI Foundry, LangChain, CrewAI, etc.)
- **Identity** — each agent gets a [[Microsoft Entra Agent ID]] (extension of Entra ID; GA'd May 1, 2026 alongside Agent 365)
- **Access control** — Conditional Access policies applied to agents
- **Observability** — performance, behavior, business impact dashboards via Microsoft Defender XDR Advanced Hunting
- **Threat protection** — agent-targeted phishing/spam/exfil protections via Microsoft Defender for AI
- **Compliance** — Purview integration for data protection and audit via Microsoft Purview DSPM for AI

## Requires

- An [[Microsoft 365 Copilot]]-licensed tenant (or [[Microsoft 365 E7]] / Agent 365 standalone)
- Per-user license assignment via M365 admin center → Billing → Licenses; OBO agents covered under the licensed user's seat (no per-agent-instance assignment)

## Not the same as

|  | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Agent 365** (this note) | Tenant-scoped governance control plane for agents | [[Copilot Studio]] | Agent 365 governs agents; Copilot Studio builds them. The most common customer question is "Agent 365 = where I build agents" — it isn't. Studio (low-code) and Foundry (pro-code) are agent builders; Agent 365 is the registry / identity / audit fabric agents register *into*. |
| **[[Microsoft Entra Agent ID]]** | Per-agent managed identity in Entra | Agent 365 | Entra Agent ID is **one of three planes** Agent 365 spans (identity). Defender for AI is the security plane; Purview DSPM for AI is the data plane. Entra Agent ID is bundled inside Agent 365, not separately licensable. |
| **[[Azure AI Foundry]] Agent Service** | Pro-code runtime for multi-agent systems | Agent 365 | Foundry Agent Service runs agents; Agent 365 governs them. Foundry-deployed agents register in Agent 365 (post-GA) for the Agent Registry, Conditional Access, and audit. |
| **[[Microsoft 365 Copilot]]** | Per-user end-user AI assistant in Word / Outlook / Teams | Agent 365 | M365 Copilot is a per-user productivity SKU; Agent 365 is fleet-scale agent governance. Different buyer (M365 Copilot = info-worker enablement; Agent 365 = security / IT governance). M365 E7 is the bundle that pairs them. |
| **[[Microsoft Defender for AI]]** | Runtime threat protection for AI workloads | Agent 365 | Defender for AI is **the security plane inside** Agent 365's three-plane fabric, also available standalone via Defender for Cloud for Azure OpenAI / Foundry runtime detections. Buyers may purchase Defender for AI without Agent 365 (Azure-side AI workload protection) but Agent 365's governance posture is most complete with Defender for AI underneath. |

## Integrates with

- [[Microsoft Defender XDR]] — observability surface for agent activity (Advanced Hunting on agent tool calls)
- [[Microsoft Defender for AI]] — agent runtime threat protection (Defender XDR + Defender for Cloud)
- [[Microsoft Purview DSPM for AI]] — agent data exposure mapping and audit
- [[Microsoft 365 Copilot]] — pairs with Agent 365 for governed Copilot Studio agents
- [[Copilot Studio]] — agents authored in Studio register in Agent 365 for governance
- [[Azure AI Foundry]] — Foundry-deployed agents register in Agent 365
- [[Microsoft 365 E7]] — Agent 365 ships bundled in E7 (Frontier Suite)

## VAR positioning

- **"The seatbelt for the agent fleet."** As enterprises move from single-Copilot-per-user to fleets of agents (Copilot Studio + Foundry + 3rd-party), governance gaps multiply. Agent 365 is the unified posture across all of them.
- Customers using [[Copilot Studio]], [[Azure AI Foundry]], Glean, ServiceNow agents → governance gap → Agent 365 conversation.
- Pairs with [[Microsoft 365 Copilot]] license for governed Copilot Studio agents.
- Tie to upcoming EU AI Act compliance — fleet-scale agent governance is the conversation enterprises will need to have anyway.
- **Be honest about value.** Industry analyst commentary in early 2026 has called Agent 365 "a work in progress with limited net new functionality" at the announced PUPM — Agent 365 leans heavily on existing Microsoft governance surfaces (Entra, Defender, Purview) wired together rather than introducing fundamentally new capabilities. The buy is for fleet-scale unified application across surfaces; not new individual capabilities.
- Agents created before [[Microsoft Entra Agent ID]] rollout in a tenant cannot be retroactively assigned an ID — they remain unmanaged. Plan for greenfield agent registration as part of any Agent 365 deployment.

## External links

- [Microsoft Agent 365 product page](https://www.microsoft.com/en-us/microsoft-agent-365)
- [Microsoft Agent 365 docs](https://learn.microsoft.com/en-us/microsoft-agent-365/)
- [Agent 365 overview (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoft-agent-365/overview)
- [Work IQ MCP overview (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoft-agent-365/tooling-servers-overview)
