---
type: product
suite: D365
category: agent
pillars: [Dynamics-365]
deployment-model: [cloud]
tags: [product, d365, agent, ai]
url: https://learn.microsoft.com/en-us/dynamics365/customer-service/
---

# Case Management Agent

> Autonomous agent for service operations — creates cases from inbound email, chat, and voice channels; populates case fields from message content; triages and routes by topic/priority; suggests resolutions from the knowledge base. Reduces the manual-data-entry tax on human agents.

## Status
**GA** as part of the Dynamics 365 Customer Service agent lineup — Microsoft scopes the agent to Customer Service only (per the autonomous-services-agents overview). Two preview sub-features remain on the admin surface as of April 2026: **Simulation runs** (test case-resolution against sample records before production rollout — consumes Copilot/AI credits) and **Shadow mode** (run the agent silently alongside live operations to compare outputs without affecting customers). Runs under the [[Microsoft Agent 365]] governance layer (GA'd 2026-05-01) once that framework is live.

## Lives in
- [[Dynamics 365 Customer Service]] — Microsoft explicitly states Case Management Agent is available in Customer Service only (not Contact Center)

## Governed by
- [[Microsoft Agent 365]] — unified governance, observability, and cost-control surface for autonomous agents (GA'd 2026-05-01)

## Built on
- [[Copilot Studio]] — agent authoring + policy configuration: case-creation rules, topic + priority thresholds, KB-suggestion confidence floor, Dataverse flow connections to Case + Knowledge Article tables
- [[Azure AI Foundry]] — model orchestration for content extraction (parse inbound message → populate case fields), topic + priority classification, KB-article retrieval and summarization
- [[Microsoft Dataverse]] — data plane: Case / Account / Contact / Activity / Knowledge Article tables; the Customer Service workspace surfaces the agent's writes through standard case views
- Microsoft Omnichannel for Customer Service — channel input plane (email, chat, voice transcripts) feeding the agent
- [[Power Automate]] — custom flows for routing extensions and escalation gates

## Metering
Runs on **Copilot Credits** — pre-purchased Copilot Credit Commit Units or pay-as-you-go against an Azure subscription. Metered separately from D365 seat licenses; plan for a distinct cost line when agents are in scope.

## Where it surfaces
- [[Dynamics 365 Customer Service]] workspace — agent's case creations and field population appear in the standard agent UI; preview sub-features (Simulation runs, Shadow mode) live in the admin surface
- Customer Service admin center — agent configuration, simulation runs, shadow-mode toggles, KB-suggestion confidence floor
- Inbound email mailbox — case-creation source via [[Exchange Online]] mailbox sync
- Chat and messaging channels — case-creation source via Omnichannel
- Voice channels — case-creation source via Customer Service voice (legacy 2020-era voice; Microsoft scopes Case Management Agent to Customer Service only, so the [[Dynamics 365 Contact Center]] voice replatform isn't a surface here)
- [[Copilot Studio]] — policy editor, prompt-grounding, custom-action wiring
- [[Microsoft Agent 365]] governance dashboard — observability + cost gates (GA'd 2026-05-01)

## Not the same as
| Product / surface | What it is |
|---|---|
| **Case Management Agent** (this note) | Automates the case lifecycle — creation, field population, triage + routing, resolution suggestions |
| [[Customer Intent Agent]] | Detects intent + surfaces themes across conversations — insight/trend layer, not lifecycle automation |
| [[Customer Knowledge Management Agent]] | Turns closed cases INTO knowledge articles; Case Management consumes those articles for resolution suggestions |
| [[Quality Evaluation Agent]] | Scores closed interactions against supervisor rubrics — quality/QA layer, downstream of resolution |
| [[Sales Qualification Agent]] | D365 Sales-side autonomous agent — different surface entirely (lead qualification, not case management) |
| [[Dynamics 365 Customer Service]] | The product this agent runs inside; agent is one capability among many in CS |
| [[Dynamics 365 Contact Center]] | Microsoft scopes Case Management Agent to Customer Service only — Contact Center surfaces Customer Intent + Customer Knowledge Management + Quality Evaluation Agents instead |
| Salesforce Service Cloud Einstein Case Classification / ServiceNow Now Assist for CSM / Zendesk AI agents / Kustomer KIQ / Genesys AI / Freshdesk Freddy | Third-party competitive alternatives if the customer isn't on D365 Customer Service |

## Talking points (VAR lens)
- Customer Service only — Microsoft explicitly scopes this agent to CS, not Contact Center. If the customer leads with Contact Center quoting, expect Customer Intent + Customer Knowledge Management + Quality Evaluation Agents instead
- Two preview sub-features: **Simulation runs** (test against sample records pre-rollout) and **Shadow mode** (run silently alongside live operations to compare outputs without customer impact). Both consume Copilot Credits — preview consumption can surprise on the first month's bill
- Copilot Credits separate from D365 seat license — Commit Units or PAYG; size by expected case volume × per-case credit consumption (most-missed line item on Customer Service Premium quotes)
- [[Microsoft Agent 365]] governance GA'd 2026-05-01 — until then no unified observability + cost-cap surface for autonomous-agent fleets
- Don't pitch as agent-replacement — Microsoft positions it as reducing the manual data-entry tax on tier-1, not as replacing tier-1 (the latter pitch surfaces fast pushback in unionized + regulated CS environments)
- KB-suggestion confidence floor is configurable; default may be tighter than the customer expects — surface this in solution design
- Competitive landscape: Salesforce Service Cloud Einstein (Case Classification + Service Cloud Voice automation — closest like-for-like) / ServiceNow Now Assist for CSM / Zendesk AI agents / Kustomer KIQ / Genesys AI (CCaaS-side analog) / Freshdesk Freddy. Pitch into D365-CS-anchored accounts; cold pitch into Salesforce Service Cloud accounts is uphill

## External links
- [D365 Customer Service agents](https://learn.microsoft.com/en-us/dynamics365/customer-service/overview)
- [Copilot Studio agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/)
