---
type: feature
category: ai
aliases: [Work IQ MCP, Microsoft 365 Work IQ]
provided-by:
  - "[[Microsoft 365 Copilot]]"
included-in:
  - "[[Microsoft 365 Copilot]]"
related:
  - "[[Microsoft Agent 365]]"
related-features:
  - "[[Microsoft Graph Connectors]]"
  - "[[Microsoft Graph]]"
tags: [feature, ai, copilot, agent-365, mcp, preview]
url: https://learn.microsoft.com/en-us/microsoft-agent-365/tooling-servers-overview
---

# Work IQ

> Copilot's intelligence/grounding layer — the "brain" that applies real-time, shared organizational context to Microsoft 365 Copilot responses and to the agents that extend Copilot. **Three architectural layers**: **Data** (unifies signals from files, emails, meetings, chats, and business systems), **Memory** (persistent understanding of how people and teams work across tasks and sessions), and **Inference** (models, skills, and [[Model Context Protocol|MCP]] tools for reasoning and action). **Two delivery paths, one license gate.** (1) **Direct to Copilot** — the Work IQ layer is baked into Microsoft 365 Copilot itself (the Work toggle in Copilot Chat, plus personalization across Word, Excel, PowerPoint, Outlook, and Teams); users get it automatically with their Copilot license, no additional wiring, no MCP plumbing, no dependency on Agent 365. (2) **Agent extension via MCP servers** — Work IQ is exposed as a catalog of MCP servers (Work IQ Copilot, Mail, Calendar, Teams, SharePoint, OneDrive, Word, User, plus Dataverse/Dynamics 365) that agents built in Microsoft Copilot Studio or Microsoft Foundry consume, governed by the [[Microsoft Agent 365]] control plane and observable through Microsoft Defender Advanced Hunting. External clients like Claude Code and GitHub Copilot CLI can also consume Work IQ MCP servers via a registered Entra enterprise app. **Status: public preview**; announced at Ignite 2025.

## Provided by

- [[Microsoft 365 Copilot]] — the sole provider and the sole license gate. Work IQ is built into Microsoft 365 Copilot itself for the direct-to-Copilot grounding path, and the Copilot license is also what gates Work IQ MCP server access for the agent-extension path. Microsoft Learn is explicit: "You must have a Microsoft 365 Copilot license to use Work IQ MCP servers." Agent 365 is the control plane that manages MCP servers when agents are extended with Work IQ tooling — that's one consumption pattern for Work IQ, not a delivery dependency for Work IQ itself. Details of the Agent 365 path live in the VAR framing below.

## Related features

- [[Microsoft Graph Connectors]] — upstream content source. Work IQ's Data layer consumes the Microsoft Graph index, including third-party content ingested via Copilot connectors, so the connector pipeline is how non-Microsoft data gets into Work IQ's context.
- [[Microsoft Graph]] — the API substrate Work IQ reads from for files, emails, meetings, chats, people, and business systems; Work IQ's Data layer is built on Graph signals.

## Included in licenses

Work IQ has a **single licensing gate: a [[Microsoft 365 Copilot]] license per user**. No add-on, no separate Work IQ SKU. Both delivery paths run off the same entitlement: if a user has Copilot, Work IQ grounds their Copilot experience directly, and they can use agents extended with Work IQ MCP servers (subject to admin approval in the Microsoft 365 admin center → Agents and Tools).

- 🎫 [[Microsoft 365 Copilot]] — required for Work IQ MCP server access in Copilot Studio, Microsoft Foundry, Agent 365 SDK/CLI, and external clients (GitHub Copilot CLI, Claude Code)

⚠ **Preview status.** Work IQ is labeled preview in Microsoft Learn as of April 2026, subject to supplemental preview terms, not meant for production use. Functionality may be restricted, and admin ability to allow/block MCP servers in the Microsoft 365 admin center isn't available in all regions yet. Per the vault's GA-status tagging convention — **preview today; GA-pending [date unannounced]**. Flag for re-check on GA transition.

⚠ **VAR framing — Work IQ is the reason Agent 365 matters.** Agent 365 on its own is a governance control plane for third-party and custom agents; Work IQ is what gives those agents a reason to exist on M365 data. The combination is the Copilot-Studio-plus-Agent-365 pitch: low-code / pro-code agents that understand your organization's mail, calendar, Teams chats, SharePoint content, and CRM data through Microsoft-built and Microsoft-certified MCP servers, with M365 admin center governance and Microsoft Defender observability on every tool call. **Don't frame Work IQ as a Search replacement** — it's Copilot-specific, not a new search product. Microsoft Search remains the user-facing search experience; Work IQ is the grounding layer Copilot reaches through to deliver context-aware responses. Both read from the same Graph + connector pipeline upstream. **Dev angle worth flagging for VARs with engineering customers:** the Work IQ MCP servers are callable from Claude Code and GitHub Copilot CLI via a registered Entra enterprise app — coding agents gain M365 work context without needing to run in Copilot Studio, which is the cleanest way to demo the "Copilot license unlocks MCP servers everywhere" value prop.

## External links

- [Work IQ MCP overview (Microsoft Agent 365)](https://learn.microsoft.com/en-us/microsoft-agent-365/tooling-servers-overview)
- [Work IQ MCP overview (Copilot Studio)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/use-work-iq)
- [Work IQ MCP server reference (Mail, Calendar, Teams, SharePoint, OneDrive, Word, User, Copilot, Dataverse)](https://learn.microsoft.com/en-us/microsoft-agent-365/mcp-server-reference/searchtools)
- [Ignite 2025: Copilot and agents built to power the Frontier Firm](https://www.microsoft.com/en-us/microsoft-365/blog/2025/11/18/microsoft-ignite-2025-copilot-and-agents-built-to-power-the-frontier-firm/)
