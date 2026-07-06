---
type: feature
category: ai
aliases: [MCP, Model Context Protocol]
provided-by:
  - "[[Copilot Studio]]"
  - "[[Microsoft 365 Copilot]]"
  - "[[Microsoft Agent 365]]"
  - "[[Microsoft Entra Agent ID]]"
  - "[[Azure AI Foundry]]"
  - "[[Microsoft Graph Connectors]]"
  - "[[Entra Internet Access]]"
  - "[[Work IQ]]"
related-features:
  - "[[Work IQ]]"
  - "[[Microsoft Graph Connectors]]"
  - "[[Microsoft Graph]]"
tags: [feature, ai, mcp, protocol, agents, integration]
url: https://modelcontextprotocol.io/
---

# Model Context Protocol

> Open standard from Anthropic (Nov 2024) for connecting AI agents to tools, data, and other agents. Microsoft has implemented MCP as the integration substrate across the Copilot/Agent stack — Copilot Studio (bidirectional), [[Work IQ]] MCP servers, [[Microsoft Agent 365]] as control plane, [[Microsoft Entra Agent ID]] for auth, [[Azure AI Foundry]] Agent Service for runtime, plus [[Entra Internet Access]] as the inverse angle (gateway controls *against* MCP traffic). Different surfaces ship at different GA states — verify per surface, don't conflate "MCP standard is GA" with "Microsoft's implementation in [surface] is GA."

## Microsoft surfaces (status-tagged)

- **[[Copilot Studio]] — bidirectional MCP, GA May 2025.** Onboarding wizard registers external MCP servers (so authored agents can call third-party tools); agents authored in Copilot Studio can be exposed *as* MCP servers to external clients (other agent frameworks, desktop MCP clients, Claude Code, GitHub Copilot CLI). The most mature MCP surface in the Microsoft stack.
- **[[Work IQ]] MCP servers — preview April 2026.** Catalog of M365-grounded MCP servers (Mail, Calendar, Teams, SharePoint, OneDrive, Word, User, Copilot, Dataverse) consumed by agents in Copilot Studio, Foundry, or external clients via a registered Entra enterprise app. License gate: [[Microsoft 365 Copilot]] per user. Admin allow/block in M365 admin center is regionally limited; GA-pending [date unannounced].
- **MCP Apps in Copilot chat — available March 2026.** HTML-based interactive UI surfaces (tables, forms, dashboards, charts) rendered inline in Copilot chat via MCP tool responses. **Parallel rendering path: OpenAI Apps SDK** — same user-facing surface via a different protocol. Both coexist; not competitors. Gating follows M365 Copilot licensing.
- **[[Microsoft Agent 365]] — GA'd 2026-05-01.** Tenant-scoped MCP control plane. Agents registered in Agent 365 (whether built in Copilot Studio, Foundry, or external) flow through the same identity/access/audit fabric regardless of MCP server origin.
- **[[Microsoft Entra Agent ID]] — GA'd 2026-05-01.** OAuth 2.0 / MCP / A2A as standard auth protocols for agent identities. Agent ID is what gives MCP-connected agents a first-class identity in Entra, so Conditional Access and Identity Protection apply.
- **[[Azure AI Foundry]] Agent Service — runtime GA; Defender detections preview.** Native A2A + OAuth 2.0 + MCP support in Foundry Agent Service. Don't conflate service-GA with [[Microsoft Defender for AI|Defender for AI]] detection-GA — Foundry-specific runtime detections beyond Azure OpenAI are preview as of April 2026.
- **[[Microsoft Graph Connectors]] — federated connectors preview (Frontier + Targeted release).** Live MCP-based fetch with no indexing, read-only, OAuth 2.0. Different from the GA synced-connector pattern, which writes into the Graph index (no MCP). Federated is the MCP path.
- **[[Entra Internet Access]] — MCP endpoint controls, 2026 AI-gateway features.** Inverse angle from the rest of this list: enforcing *against* MCP traffic (prompt-injection blocking, unsanctioned-agent discovery, MCP endpoint allow/block). Pairs with [[Microsoft Entra Agent ID]] / [[Microsoft Agent 365]] for the "govern AND gate" agent story.

## Related features

- [[Work IQ]] — Microsoft's most prominent MCP-server catalog; the M365-grounding story for agents
- [[Microsoft Graph Connectors]] — MCP-based federated connector flavor (Frontier preview)
- [[Microsoft Graph]] — the API substrate Work IQ MCP servers read from for M365 data

## VAR framing

- **MCP is the integration story for agent ecosystems.** The category-defining question of 2025–2026 — "how do agents find and use tools at scale?" — converged on MCP across Anthropic, OpenAI, Microsoft, and most agent frameworks (LangChain, CrewAI). For Microsoft-shop customers, the MCP story is "you don't have to pick one agent platform; agents authored anywhere can talk to your M365 data through the same governed surface."
- **Two paths into Copilot chat — MCP Apps and OpenAI Apps SDK.** Don't position these as competitors. Buyers may see partner-built apps land via either protocol; both are inline-HTML-UI rendering paths into the same Copilot chat surface. The question for partners is which protocol's tooling is easier to build against, not which Microsoft "picked."
- **Lead with surface-level GA, not protocol-level GA.** "MCP is supported" is overclaim if Work IQ is preview, Agent ID is preview, and Foundry detections are preview. Lead with Copilot Studio (GA May 2025, the strongest landing point) and frame the rest as the 2026 maturation curve.

## External links

- [Model Context Protocol spec (Anthropic)](https://modelcontextprotocol.io/)
- [Copilot Studio MCP docs](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp)
- [Work IQ MCP overview](https://learn.microsoft.com/en-us/microsoft-agent-365/tooling-servers-overview)
- [Foundry Agent Service overview](https://learn.microsoft.com/en-us/azure/ai-foundry/agents/)
