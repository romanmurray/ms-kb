---
type: product
suite: D365
category: agent
pillars: [Dynamics-365]
deployment-model: [cloud]
tags: [product, d365, agent, ai]
url: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/admin-km-agent
---

# Customer Knowledge Management Agent

> Autonomous agent that turns closed cases, conversations, emails, and notes into knowledge-base articles — drafts, de-duplicates, strips personal data, and optionally auto-publishes. Closes the "we solved it once but no one wrote it down" gap that keeps tier-1 agents asking the same question twice.

## Status
**GA** as part of the Dynamics 365 Customer Service + Contact Center agent lineup. Updating existing knowledge articles with new information reached GA on October 31, 2025 (release plan feature "Update knowledge base using Customer Knowledge Management Agent"). Two production-ready preview sub-features remain on the admin surface as of April 2026: **Automatically update existing articles (preview)** — the fully autonomous minor-update toggle that lets the agent publish updates without human review — and **Custom record types (preview)** — harvesting from non-standard Dataverse entities via a custom Trigger Harvesting button. Runs under the [[Microsoft Agent 365]] governance layer (GA'd 2026-05-01) once that framework is live.

## Lives in
- [[Dynamics 365 Customer Service]] — primary surface (cases, emails, notes)
- [[Dynamics 365 Contact Center]] — conversation harvesting from chat and messaging channels

## Governed by
- [[Microsoft Agent 365]] — unified governance, observability, and cost-control surface for autonomous agents (GA'd 2026-05-01)

## Built on
- [[Copilot Studio]] — agent authoring + policy configuration: compliance-state thresholds, harvest triggers, Trigger Harvesting custom button (preview), Dataverse flow connections to Knowledge Article + Case + Conversation entities and the custom-record-types preview entities
- [[Azure AI Foundry]] — model orchestration for content analysis, summarization, de-duplication (cosine-similarity comparison against existing KB), drafting, PII detection, compliance-state classification
- [[Microsoft Dataverse]] — Case / Conversation / Email / Note source records on the read side; Knowledge Article entity on the write side; up to 5 custom-record-type entities can feed via the preview
- [[Power Automate]] — flows for the Trigger Harvesting custom button + downstream approval routing
- Compliance-state model — articles default to a configurable Draft / Pending / Compliant / Noncompliant state; this is Microsoft's own KB compliance state, not [[Microsoft Purview]] sensitivity-label inheritance — verify integration story if the customer needs Purview-aligned governance on KB articles

## Where it surfaces
- [[Dynamics 365 Customer Service]] workspace — KB-article surface where the agent's drafts and updates land; reps see them in the standard authoring UI
- [[Dynamics 365 Contact Center]] workspace — chat and messaging conversation harvesting source
- Customer Service admin center — agent configuration, harvest-trigger setup, compliance-state thresholds, Trigger Harvesting custom button (preview)
- Knowledge Manager queue — Pending and Draft articles route here for human review unless the auto-publish toggle is on
- External KB portals — the auto-publish-to-external option pushes Compliant articles to customer-facing portals
- [[Copilot Studio]] — policy editor
- [[Microsoft Agent 365]] governance dashboard — observability + cost gates (GA'd 2026-05-01)

## How it runs
- **Real-time creation** — triggered when a service rep resolves a case or closes a conversation. Compares content against existing KB articles, creates a new article only if a gap is detected.
- **Historical creation** — long-running batch process over up to 100,000 existing records at a time. Can't be paused once started; Microsoft recommends running in batches.
- **Custom record types (preview)** — up to 5 non-standard entities can feed the agent via a custom Trigger Harvesting button.
- **Compliance gate** — articles default to a configurable compliance state (Draft / Pending / Compliant / Noncompliant); Noncompliant articles can't be published. Personal data is stripped before drafting, though MS warns not all sensitive content is caught.
- **Auto-publish (optional)** — compliant articles can publish to internal audiences only, or internal + external portals.

## Metering
Runs on **Copilot Credits** — pre-purchased Copilot Credit Commit Units or pay-as-you-go against an Azure subscription. Metered separately from D365 seat licenses; plan for a distinct cost line when agents are in scope. Pay-as-you-go setup is a hard prerequisite per the Microsoft admin docs.

## Not the same as
| Product / surface | What it is |
|---|---|
| **Customer Knowledge Management Agent** (this note) | Turns resolved cases / conversations / emails / notes INTO knowledge articles — content-authoring agent |
| [[Case Management Agent]] | Automates the case lifecycle — creation, triage, routing, resolution; consumes KB articles, doesn't author them |
| [[Customer Intent Agent]] | Detects intent + surfaces themes across conversations — insight/trend layer, not content authoring |
| [[Quality Evaluation Agent]] | Scores closed interactions against supervisor rubrics — quality/QA layer, not knowledge management |
| [[Sales Qualification Agent]] | D365 Sales-side autonomous agent — different surface entirely (lead qualification, not knowledge management) |
| Knowledge management module of [[Dynamics 365 Customer Service]] | The base KB-management surface — manual article authoring, search, ratings; this agent automates the authoring side, doesn't replace the surface |
| [[Microsoft 365 Copilot]] grounding on SharePoint | Copilot answers questions from SharePoint content — different content lifecycle (SharePoint files vs Dataverse KB articles) and different consumption surface (Copilot Chat vs CS workspace) |
| Salesforce Knowledge + Einstein Article Recommendations / ServiceNow Knowledge Management AI / eGain / Kustomer KB / Verint KM / IBM watsonx Assistant + Discovery / Bloomfire / Guru | Third-party competitive alternatives; Salesforce Einstein Article Recommendations is the closest like-for-like for content recommendation, not authoring |

## Talking points (VAR lens)
- Real-time vs Historical creation — real-time triggers on case resolve; historical batches up to 100,000 records and can't be paused mid-run; Microsoft recommends running historical in batches with margin for retries
- Auto-publish (preview) — risky for unattended deployment; surface the compliance-state gate explicitly when customers ask "can it just write articles without us." The answer is yes-but-only-Compliant, but the PII-strip warning ("not all sensitive content is caught") matters for legal review
- Custom record types (preview) — 5-entity ceiling; if the customer harvests from non-standard Dataverse entities, this is the gating constraint. Plan deployment scope around it
- PAYG hard prereq per the admin docs — even Commit-Units customers need PAYG enabled; surface this early in CS / Contact Center deployment readiness
- Copilot Credits separate cost line — Commit Units or PAYG; consumption scales with case volume × content size × de-dup compare cost
- [[Microsoft Agent 365]] governance GA'd 2026-05-01
- Cross-surface (CS + Contact Center) — same agent, exposed through both; size credit consumption by union of case + conversation volume
- Compliance-state model is Microsoft's own (Draft / Pending / Compliant / Noncompliant), not Purview-label inheritance — verify integration if the customer needs Purview-aligned KB governance
- Don't promise zero-human-review — the compliance-state gate exists for legal + customer-facing accuracy reasons; auto-publish-to-external is the highest-risk toggle in the agent
- Competitive landscape: Salesforce Knowledge + Einstein Article Recommendations / ServiceNow Knowledge Management AI / eGain / Kustomer KB / Verint Knowledge Management / IBM watsonx Assistant + Discovery / Bloomfire / Guru. Pitch into CS / Contact Center-anchored accounts; cold pitch into Salesforce-anchored is uphill

## External links
- [Manage Customer Knowledge Management Agent (MS Learn)](https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/admin-km-agent)
- [Autonomous service agents in Dynamics 365 (MS Learn)](https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/autonomous-agents-overview)
- [Set up pay-as-you-go for Copilot agents (MS Learn)](https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/setup-pay-as-you-go)
