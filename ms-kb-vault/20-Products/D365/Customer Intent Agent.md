---
type: product
suite: D365
category: agent
pillars: [Dynamics-365]
deployment-model: [cloud]
tags: [product, d365, agent, ai]
url: https://learn.microsoft.com/en-us/dynamics365/customer-service/
---

# Customer Intent Agent

> Autonomous agent that analyzes service conversations (cases, chats, call transcripts) to detect customer intent, surface emerging themes, and flag priority signals. Feeds insight back to service leads and routing rules so the next similar case gets handled faster.

## Status
**GA** as part of Dynamics 365 Customer Service agent lineup. Runs under the [[Microsoft Agent 365]] governance layer (GA'd 2026-05-01) once that framework is live.

## Lives in
- [[Dynamics 365 Customer Service]]
- [[Dynamics 365 Contact Center]] (same agent, exposed through the contact-center surface)

## Governed by
- [[Microsoft Agent 365]] — unified governance, observability, and cost-control surface for autonomous agents (GA'd 2026-05-01)

## Built on
- [[Copilot Studio]] — agent authoring + policy configuration: intent-classification confidence thresholds, theme-discovery cadence, Dataverse flow connections to Conversation + Case + Theme entities
- [[Azure AI Foundry]] — model orchestration for per-utterance intent classification, named-entity recognition for theme extraction, embedding-based clustering for emerging-pattern detection
- [[Microsoft Dataverse]] — Conversation / Case / Activity tables on the read side; Theme / Insight tables on the write side; results feed Customer Service Insights and Contact Center Analytics dashboards

## Metering
Runs on **Copilot Credits** — pre-purchased Copilot Credit Commit Units or pay-as-you-go against an Azure subscription. Metered separately from D365 seat licenses.

## Where it surfaces
- [[Dynamics 365 Customer Service]] workspace — Customer Service Insights dashboard surfaces themes and intent signals
- [[Dynamics 365 Contact Center]] workspace — Contact Center Analytics surfaces conversation-level intent and theme aggregation
- Unified Routing engine — agent's intent signal can drive routing decisions in both CS and Contact Center
- [[Power BI]] Customer Service Analytics + Contact Center Analytics workspaces
- [[Copilot Studio]] — policy editor for confidence thresholds and discovery cadence
- [[Microsoft Agent 365]] governance dashboard — observability + cost gates (GA'd 2026-05-01)

## Not the same as
| Product / surface | What it is |
|---|---|
| **Customer Intent Agent** (this note) | Detects intent + surfaces themes across service conversations — an insight/trend layer feeding routing rules and analytics |
| [[Case Management Agent]] | Automates the case lifecycle — creation, triage, routing, resolution suggestions; lifecycle automation, not insight discovery |
| [[Customer Knowledge Management Agent]] | Turns closed interactions INTO knowledge articles — downstream content authoring, not real-time intent detection |
| [[Quality Evaluation Agent]] | Scores closed interactions against supervisor rubrics — quality/QA layer, not theme discovery |
| [[Sales Qualification Agent]] | D365 Sales-side autonomous agent — different surface entirely (lead qualification, not service intent) |
| Customer Service Insights / Contact Center Analytics dashboards | The reporting surfaces this agent feeds — the agent is the signal source, the dashboards are the consumption layer |
| Salesforce Einstein Case Classification + Insights / ServiceNow Now Assist Insights / Genesys AI / NICE Enlighten / Cresta / Observe.AI | Third-party competitive alternatives for intent + theme discovery on third-party CCaaS / CRM stacks |
| Speech-analytics tools (CallMiner / Verint Speech Analytics / NICE Nexidia) | Legacy speech-analytics category that this agent partially competes with on the conversation side |

## Talking points (VAR lens)
- Cross-surface (CS + Contact Center) — same agent, same Copilot Credits pool, exposed through both surfaces; size credit consumption by the union of CS conversation volume + CC conversation volume
- Insight/trend layer, not customer-facing — agent's outputs land in dashboards and routing rules, not directly in agent-on-the-line workflows; pitch differently than Case Management or CKM
- Copilot Credits separate cost line — Commit Units or PAYG; theme-discovery cadence is the major consumption knob (continuous discovery is more expensive than batch)
- [[Microsoft Agent 365]] governance GA'd 2026-05-01
- Routing-rules feedback loop is the highest-ROI use case — customers often miss this. Plan a working session to map intent signals into Unified Routing decisions during deployment
- Theme-discovery output drives operational decisions (staffing, KB-priority, training) — bundle into Customer Service Premium quotes where the customer's analytics maturity is high; lower-leverage where reporting is still emergent
- Don't promise predictive routing — agent surfaces patterns, but routing-rule changes still require admin authorship; scope deployment hours accordingly
- Competitive landscape: Salesforce Einstein Case Classification + Insights (closest like-for-like for CRM-anchored customers) / ServiceNow Now Assist Insights / Genesys AI (CCaaS-side analog) / NICE Enlighten / Cresta / Observe.AI / CallMiner / Verint Speech Analytics. Pitch into CS-anchored accounts; uphill against Salesforce-anchored or Genesys-anchored

## External links
- [D365 Customer Service agents](https://learn.microsoft.com/en-us/dynamics365/customer-service/overview)
- [Copilot Studio agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/)
