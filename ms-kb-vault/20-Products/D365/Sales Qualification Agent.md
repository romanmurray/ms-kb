---
type: product
suite: D365
category: agent
related:
  - "[[Dynamics 365 Sales]]"
  - "[[Sales in Microsoft 365 Copilot]]"
pillars: [Dynamics-365]
deployment-model: [cloud]
tags: [product, d365, agent, ai]
url: https://learn.microsoft.com/en-us/dynamics365/sales/sales-qualification-agent
aliases:
  - Sales Development Agent
---

# Sales Qualification Agent

> Autonomous agent for lead qualification — researches prospect context, evaluates fit against your target customer profile, generates personalized outreach, and (in engage mode) sends emails, follows up, and hands off promising leads to sellers. Runs in the background against an assigned lead list; doesn't sit inside the CRM UI.

## Status
**GA** under the name **Sales Qualification Agent** in Dynamics 365 Sales (overview doc dated April 23, 2026; no preview banner). Originally demoed at Ignite 2025 as "Sales Development Agent" — that earlier name persists as an alias in this vault for back-compat. Runs under the [[Microsoft Agent 365]] governance layer (GA'd 2026-05-01) once that framework is live.

## Modes
- **Research-only** — agent works assigned leads, researches prospect background and recent company news, evaluates fit against your target customer profile, drafts an initial outreach email. Sellers send the email and decide which leads to pursue.
- **Research and engage** — adds autonomous engagement: the agent sends outreach, detects positive intent in replies, sends follow-ups and clarifying questions, evaluates BANT fit (Budget, Authority, Need, Timeline), and either hands off to a seller or disqualifies. Supervisors are notified about disqualified leads in both modes.

## Lives in
- [[Dynamics 365 Sales]]

## Governed by
- [[Microsoft Agent 365]] — unified governance, observability, and cost-control surface for autonomous agents (GA'd 2026-05-01)

## Built on
- [[Copilot Studio]] — agent authoring + policy configuration: target customer profile, BANT thresholds, mode selection, trigger configuration on Lead arrival, Dataverse flow connections to Lead / Account / Contact / Activity tables
- [[Azure AI Foundry]] — model orchestration for prospect research, lead-fit reasoning against the target customer profile, BANT scoring on email replies, outreach drafting and personalization
- [[Microsoft Dataverse]] — data plane: Lead / Account / Contact / Activity / sequence + campaign records; the seller-handoff activity that lands a qualified lead on a human seller's queue
- Bing + LinkedIn (research) — prospect-context enrichment on company news, role moves, headcount signals; LinkedIn surfaces only when the customer holds a LinkedIn Sales Navigator entitlement
- [[Exchange Online]] — outreach send + reply detection in engage mode; the agent runs as a service principal, not as the seller's mailbox
- [[Researcher Agent]] (GA) — the deep-prospect-research grounding surface in M365 Copilot when a seller asks the agent for an enriched briefing in Outlook or Teams

## Metering
Runs on **Copilot Credits** — pre-purchased Copilot Credit Commit Units or pay-as-you-go against an Azure subscription. Metered separately from D365 Sales seat licenses.

## Where it surfaces
- Sales Hub web — qualified-lead queue and seller-handoff activity feed
- [[Microsoft Outlook]] — drafted outreach previews; reply detection happens server-side in engage mode
- [[Microsoft Teams]] — supervisor notifications on disqualified leads
- Sales Qualification Agent admin surface — target customer profile authoring, BANT thresholds, mode selection (research-only vs research-and-engage)
- [[Copilot Studio]] — policy editor, prompt-grounding configuration, custom-action wiring
- [[Microsoft Agent 365]] governance dashboard — observability + cost gates (GA'd 2026-05-01)
- [[Power Automate]] — custom flows for handoff-activity routing and approver gates

## Not the same as
| Product / surface | What it is |
|---|---|
| **Sales Qualification Agent** (this note) | Autonomous lead-qualification agent — research, BANT scoring, optional outreach + handoff |
| [[Sales in Microsoft 365 Copilot]] | Copilot layer for the human seller in Outlook/Teams; sits *downstream* of this agent, not upstream |
| [[Dynamics 365 Sales]] | The CRM these qualified leads feed into; agent doesn't replace Sales |
| Sales Development Agent (legacy name) | Original Ignite 2025 demo name — same product, renamed to Sales Qualification Agent; alias retained for back-compat |
| Salesforce Einstein SDR / Outreach.io / Salesloft / 6sense / Apollo.io / Lavender / Regie.ai | Third-party sales-engagement and AI-outreach platforms — direct competitive alternatives if the customer isn't on D365 Sales |
| LinkedIn Sales Navigator | Standalone LinkedIn-first prospecting tool; complementary, not a replacement (the agent uses LinkedIn signals when the entitlement is present) |

## Talking points (VAR lens)
- Two modes drive distinct quoting decisions — research-only is the lower-commitment entry point; research-and-engage is where most of the seller-time savings land but also where the most legal + compliance review attaches (autonomous outbound email)
- Runs on Copilot Credits — Commit Units or PAYG against an Azure subscription — separate cost line from D365 Sales seats; size with the customer's expected lead volume × per-evaluation credit consumption
- Pitch as seller-time-multiplier feeding qualified leads upstream of the human seller, not as headcount displacement (the latter pitch surfaces fast pushback in regulated + commission-anchored sales orgs)
- Sales Development → Sales Qualification rename per Microsoft's Wave 2 release plan; alias persists in the vault for back-compat with Ignite 2025 demo references
- [[Microsoft Agent 365]] governance is GA'd 2026-05-01 — until then the agent runs without the unified observability + cost-cap surface; flag in deals where governance is a procurement gate
- LinkedIn Sales Navigator is complementary, not bundled — the agent uses LinkedIn signals when the entitlement is present; verify Sales Navigator pricing at quote time
- Don't position as a reply-handling agent — Microsoft scopes it to qualification + initial outreach + early-reply BANT scoring; complex objection handling stays with the human seller
- Competitive landscape: Salesforce Einstein SDR (the closest like-for-like) / Outreach.io / Salesloft (sales-engagement category leaders) / 6sense / Apollo.io (intent-data adjacents) / Lavender / Regie.ai (AI-outreach-drafting specialists). Don't pitch into Salesforce-anchored accounts cold — wait for a CRM-consolidation conversation

## Related
- [[Dynamics 365 Sales]] — the CRM this agent feeds qualified leads into
- [[Sales in Microsoft 365 Copilot]] — Copilot layer for human sellers in Outlook/Teams; Sales Qualification Agent sits upstream of the human seller

## External links
- [Sales Qualification Agent overview (MS Learn)](https://learn.microsoft.com/en-us/dynamics365/sales/sales-qualification-agent)
- [Start Sales Qualification Agent (MS Learn)](https://learn.microsoft.com/en-us/dynamics365/sales/start-sales-qualification-agent)
- [Sales Qualification Agent FAQ (MS Learn)](https://learn.microsoft.com/en-us/dynamics365/sales/sales-qualification-agent-faq)
- [Copilot Studio agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/)
