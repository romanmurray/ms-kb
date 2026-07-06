---
type: product
suite: Copilot
category: ai-agent
pillars: [Copilot]
deployment-model: [cloud]
in-skus: [M365-Copilot]
aliases: [Researcher]
part-of:
  - "[[Microsoft 365 Copilot]]"
related:
  - "[[Analyst Agent]]"
  - "[[Microsoft Agent 365]]"
  - "[[Microsoft Graph Connectors]]"
tags: [product, copilot, agent, reasoning, research]
url: https://learn.microsoft.com/en-us/microsoft-365/copilot/researcher-agent
---

# Researcher Agent

> **Reasoning agent inside [[Microsoft 365 Copilot]]** that tackles complex, multi-step research tasks — combining a deep-reasoning model with M365 Copilot's orchestration and connector-reachable external data. GA June 2025. **Included in Microsoft 365 Copilot ($30/user/month)** — not sold separately — with a shared 25-query/month cap across Researcher + Analyst.

## What it is

- **Multi-step research agent** — handles questions that require several passes of searching, reading, cross-referencing, and synthesizing, rather than single-turn answers
- **Deep-research model** — Microsoft routes Researcher to a reasoning-optimized model. The model picker (top-right of the Researcher agent UI) lets users select model and mode; default is auto. **Anthropic Claude is available as a Researcher model** when the tenant has [[Anthropic Claude|Anthropic enabled as a subprocessor]].
- **Computer Use extension (Nov 2025)** — opt-in capability that lets Researcher securely interact with public, gated, and interactive web content via a virtual computer. Admin-controlled (per-user/group), with site allow/block lists and a separate Work-data toggle. Available alongside the standard Researcher experience, not a replacement.
- **Connector-aware** — reaches into external systems via [[Microsoft Graph Connectors]] and third-party data sources. Supported out-of-box: Salesforce, ServiceNow, Confluence, Jira, and more.
- **Tenant-grounded** — with Enterprise Data Protection, uses the user's M365 tenant data (email, files, Teams messages, SharePoint sites) plus the open web plus connected external systems
- **Outputs:** long-form research memos, comparative analyses, briefings, with inline citations so you can audit where each claim came from. Typical response time: under 5 minutes for simple queries; 10–45 minutes for highly complex ones.

## Cost model

- **Included in [[Microsoft 365 Copilot]]** — any M365 Copilot license gets Researcher automatically
- **Usage cap:** 25 combined queries per user per month across Researcher + Analyst
- **No separate SKU** — cannot be licensed without the underlying M365 Copilot $30 SKU

## How it differs from regular Copilot

| | Regular M365 Copilot | Researcher Agent |
|---|---|---|
| Answer style | Single-pass response | Multi-step deep research, iterative search + synthesis |
| Scope | Tenant + open web | Tenant + open web + connected third-party systems (Salesforce, ServiceNow, etc.) |
| Output depth | Paragraphs | Long-form briefings with citations |
| Response time | Seconds | Minutes (multi-step reasoning takes time) |
| Quota model | Unlimited (fair-use) | 25 queries / user / month (shared with Analyst) |
| Best for | Drafts, summaries, Q&A | Competitive analyses, market briefs, due-diligence prep |

## Where it surfaces

- **Microsoft 365 Copilot app** — Researcher is pre-pinned as a dedicated agent (users can't unpin or hide it)
- Web interface + iOS / Android mobile clients (Microsoft 365 Copilot mobile app)

## Use cases

- **Competitive analysis:** "Compare our pricing strategy vs our top 3 competitors, using recent public filings + Salesforce pipeline data"
- **Due diligence prep:** "Give me a briefing on Company X — their financials, recent news, any deals in our CRM"
- **Policy research:** "Summarize how the new EU AI Act will affect our product roadmap, pulling from our policy documents in SharePoint and Confluence"
- **Market briefs:** multi-source synthesis that would take an analyst half a day

## Prerequisites

Researcher is **included in** [[Microsoft 365 Copilot]] — it isn't separately licensable, so M365 Copilot is the parent SKU, not a prerequisite (see `part-of` frontmatter). On top of that the operational requirements are:

- Connectors to external systems must be licensed and configured to unlock the full "Researcher sees your third-party data" story — otherwise Researcher is limited to tenant + web
- Supported region

## VAR positioning

- **The single strongest M365 Copilot demo.** More than any Word/Excel embedding, Researcher is what sells Copilot to executives. Give a skeptical VP of Sales a deep-research question on a competitor and Researcher returns a real briefing in 3-5 minutes — that's a memorable demo moment.
- **Connectors are the force multiplier.** Out-of-box Researcher is limited to tenant + web. Add [[Microsoft Graph Connectors]] for Salesforce / ServiceNow / Confluence / Jira and the pitch transforms from "good AI search" to "your org's institutional memory, searchable." Always scope connector licensing into the Copilot conversation.
- **Watch the 25-query cap** — analysts and strategy roles will burn it fast. Not a blocker; position as "deep-research quota, not your everyday chat." Everyday Copilot Chat stays uncapped.
- **Enterprise Data Protection + citations are the sell to legal/compliance.** Unlike consumer deep-research tools (Perplexity, ChatGPT Deep Research), Researcher honors tenant EDP and grounds outputs in citable sources — the two objections that kill consumer-tool adoption in enterprise environments.
- **Governance:** [[Microsoft Agent 365]] governs which users can use Researcher and the external systems it reaches. [[Microsoft Purview DSPM for AI]] logs prompts and connector reads. Security-sensitive customers will ask about data residency for the connected systems — have the answer ready per connector.

## Related

- **[[Analyst Agent]]** — sibling reasoning agent focused on data analysis (Python execution, statistical work). Shares the 25-query/month cap.
- **[[Microsoft Agent 365]]** — tenant-level agent governance. Researcher activity rolls up here.
- **[[Microsoft Graph Connectors]]** — the bridge that lets Researcher reach Salesforce / ServiceNow / Confluence / Jira.

(Researcher's parent product is [[Microsoft 365 Copilot]] — see the `part-of` and `prerequisites` frontmatter fields. Kept out of this section to avoid triple-edge in the graph.)

## External links

- [Researcher Agent docs (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoft-365/copilot/researcher-agent)
- [Researcher with Computer Use admin configuration](https://learn.microsoft.com/en-us/microsoft-365/copilot/researcher-agent-computer-use)
- [Get started with Researcher (Microsoft Support)](https://support.microsoft.com/en-us/topic/get-started-with-researcher-in-microsoft-365-copilot-e63ab760-f3de-4c47-ae87-dad601b0e9c4)
- [Introducing Researcher and Analyst (Microsoft 365 Blog, March 2025)](https://www.microsoft.com/en-us/microsoft-365/blog/2025/03/25/introducing-researcher-and-analyst-in-microsoft-365-copilot/)
- [Researcher and Analyst GA (Microsoft 365 Blog, June 2025)](https://www.microsoft.com/en-us/microsoft-365/blog/2025/06/02/researcher-and-analyst-are-now-generally-available-in-microsoft-365-copilot/)
