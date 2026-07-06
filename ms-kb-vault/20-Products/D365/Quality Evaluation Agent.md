---
type: product
suite: D365
category: agent
pillars: [Dynamics-365]
deployment-model: [cloud]
tags: [product, d365, agent, ai]
url: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/manage-quality-evaluation-agent
---

# Quality Evaluation Agent

> Autonomous agent that scores cases and conversations against supervisor-defined evaluation frameworks. Supervisors author the criteria (questions, answer choices, scoring out of 100, thresholds); the agent runs the assessments at scale and returns summaries with improvement recommendations. The QA-sampling tax goes from "listen to 2% of calls by hand" to "score 100% against a repeatable rubric."

## Status
**GA** with a split timeline by record type as of April 2026:
- **Cases** (Customer Service only) — GA October 24, 2025
- **Conversations** (Contact Center only) — GA February 6, 2026
- **Emails** (Customer Service only) — public preview

Bulk evaluation across multiple closed conversations reaches GA April 30, 2026. Runs under the [[Microsoft Agent 365]] governance layer (GA'd 2026-05-01) once that framework is live.

## Lives in
- [[Dynamics 365 Customer Service]] — case and email evaluation surface
- [[Dynamics 365 Contact Center]] — conversation evaluation surface (chat, messaging, voice)

## Governed by
- [[Microsoft Agent 365]] — unified governance, observability, and cost-control surface for autonomous agents (GA'd 2026-05-01)

## Built on
- [[Copilot Studio]] — agent authoring + policy configuration: evaluation criteria forms, threshold definitions, role assignments, evaluation-plan schedules, Dataverse flow connections to source-record entities
- [[Azure AI Foundry]] — model orchestration for interaction scoring against criteria, recommendation generation per criterion, summary generation per evaluation
- [[Microsoft Dataverse]] — Case / Conversation / Email source records on the read side; Evaluation Criteria / Evaluation Plan / Evaluation Result entities on the write side
- Cross-region data movement infrastructure — service-call routing outside the tenant region when local capacity is unavailable; consent-gated at agent setup

## Where it surfaces
- [[Dynamics 365 Customer Service]] workspace — case + email evaluation surface; supervisors author criteria here
- [[Dynamics 365 Contact Center]] workspace — conversation evaluation surface (chat, messaging, voice transcripts)
- Customer Service / Contact Center admin center — Evaluation Criteria authoring, Evaluation Plan scheduling, role assignment, threshold-scoring setup
- Bulk evaluation surface — multi-conversation evaluation runs (cases GA October 24 2025; conversations GA February 6 2026; bulk evaluation across multiple closed conversations GA April 30 2026 per Wave 2 release plan — verify at quote time per the cache gap on release-plan content)
- [[Copilot Studio]] — policy editor for criteria forms and recommendation thresholds
- [[Microsoft Agent 365]] governance dashboard — observability + cost gates (GA'd 2026-05-01)

## How it runs
- **Evaluation criteria** — supervisors author forms with questions, answer choices, scoring metrics, and detailed instructions. Each criterion and question scores out of 100.
- **Evaluation plans** — schedule which interactions get evaluated, under which criteria, and on what cadence. Supports rules-based selection.
- **Execution modes** — automated per evaluation plan, on-demand single evaluation, or bulk evaluation (cases, and conversations as of April 30, 2026).
- **Threshold scoring** — supervisors set a threshold value to split "good" vs. "poor" quality. Once scoring is enabled it can't be turned off.
- **Role model** — three roles: Quality Administrator (configure + create + evaluate), Quality Manager (create + evaluate), Quality Evaluator (evaluate).
- **Cross-region data movement** — an opt-in consent required at setup; MS may route service calls outside the tenant region when local capacity is unavailable.

## Metering
Runs on **Copilot Credits** — pre-purchased Copilot Credit Commit Units or pay-as-you-go against an Azure subscription. Metered separately from D365 seat licenses; plan for a distinct cost line when agents are in scope. Pay-as-you-go setup is a hard prerequisite per the Microsoft admin docs.

## Employment-decision boundary
Microsoft states explicitly that QEA is intended to improve team performance and customer satisfaction — it is **not** intended to make decisions that affect an employee's employment, compensation, seniority, or other rights. Customers are responsible for compliance with monitoring-and-recording laws in their jurisdiction, user consent, and representative notification. Don't position this agent in deals as a performance-review automation tool.

## Not the same as
| Product / surface | What it is |
|---|---|
| **Quality Evaluation Agent** (this note) | Scores closed interactions against supervisor rubrics — quality/QA layer with summaries + improvement recommendations |
| [[Customer Knowledge Management Agent]] | Turns closed interactions INTO knowledge articles — content authoring, not evaluation |
| [[Case Management Agent]] | Automates the case lifecycle — creation, triage, routing, resolution; not quality evaluation |
| [[Customer Intent Agent]] | Detects intent + surfaces themes across conversations — trend-discovery layer, not evaluation against rubrics |
| [[Sales Qualification Agent]] | D365 Sales-side autonomous agent — different surface entirely (lead qualification, not service quality) |
| Speech-analytics tools (NICE Nexidia / CallMiner / Verint Speech Analytics) | Legacy speech-analytics category — partially overlapping but historically transcription-focused; QEA scores against structured rubrics with model-driven recommendations |
| Performance review systems (Workday / SuccessFactors / BambooHR) | HR-side employee evaluation — explicitly NOT what QEA does; Microsoft's employment-decision boundary statement applies |
| NICE Quality Central / Verint Quality Management / Cresta / Observe.AI / Genesys Quality / Five9 Performance Dashboard / Genesys WEM | Direct competitive alternatives in the contact-center QA category |

## Talking points (VAR lens)
- Two surfaces (CS for cases / emails; Contact Center for conversations) — same agent, same Copilot Credits pool; size credit consumption by union of case volume + email volume + conversation volume
- Split GA timeline: cases GA Oct 24 2025 / conversations GA Feb 6 2026 / bulk evaluation GA April 30 2026 / emails still public preview as of April 2026 — verify against the Wave 2 release plan at quote time per the cache-gap on release-plan content
- Threshold scoring is one-way — once enabled it can't be turned off; surface this in deployment design ("are we ready to commit to this rubric")
- Three-role model (Quality Administrator / Quality Manager / Quality Evaluator) — admin-only authoring, manager-evaluator separation; map to the customer's existing CS / Contact Center role hierarchy in deployment kickoff
- Cross-region data movement consent — tenant region may not hold full capacity; agent consent-gates this at setup. Sovereign-cloud + EU-data-residency customers will block on this gate; surface it early
- Employment-decision boundary explicit — QEA is NOT a performance-review automation tool; Microsoft scopes it to team performance and customer satisfaction. Don't position it in deals where the buyer's framing is "automate the supervisor 1:1"; legal review will block. Customer responsibility for monitoring laws (CA / IL / EU one-party-consent vs two-party-consent rules) and rep notification
- PAYG hard prereq per the admin docs — even Commit-Units customers need PAYG enabled
- Copilot Credits separate cost line — Commit Units or PAYG
- [[Microsoft Agent 365]] governance GA'd 2026-05-01
- Bulk evaluation as the deployment-services wedge — customer needs help authoring criteria forms for the first round; bundle Quality Evaluation Agent setup as a 1-2 week services engagement
- Competitive landscape: NICE Quality Central (the category leader, the customer's existing baseline in NICE-anchored accounts) / Verint Quality Management / CallMiner / Observe.AI / Cresta / Genesys Quality / Five9 Performance Dashboard / Genesys WEM. Pitch into CS / Contact Center-anchored accounts; uphill against NICE / Verint-anchored accounts unless QA is overdue for a rebuild

## External links
- [Manage Quality Evaluation Agent (MS Learn)](https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/manage-quality-evaluation-agent)
- [Autonomous service agents in Dynamics 365 (MS Learn)](https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/autonomous-agents-overview)
- [Set up pay-as-you-go for Copilot agents (MS Learn)](https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/setup-pay-as-you-go)
