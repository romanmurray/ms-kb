---
type: product
suite: Copilot
category: ai
pillars: [Copilot]
deployment-model: [cloud]
aliases: [M365 Copilot, Copilot for M365, Copilot]
part-of:
  - "[[Microsoft Graph]]"
  - "[[Work IQ]]"
  - "[[Microsoft Search]]"
provides:
  - "[[Microsoft Word]]"
  - "[[Microsoft Excel]]"
  - "[[Microsoft PowerPoint]]"
  - "[[Microsoft Outlook]]"
  - "[[Microsoft OneNote]]"
  - "[[Microsoft Teams]]"
  - "[[Researcher Agent]]"
  - "[[Analyst Agent]]"
  - "[[Copilot Cowork]]"
related:
  - "[[Microsoft Purview DSPM for AI]]"
  - "[[Microsoft Agent 365]]"
tags: [product, copilot, ai]
url: https://www.microsoft.com/en-us/microsoft-365/copilot
---

# Microsoft 365 Copilot

> The full Copilot experience — the $30/user/month add-on that embeds an AI assistant inside Word, Excel, PowerPoint, Outlook, OneNote, and Teams, and unlocks tenant-grounded chat, deep-reasoning agents (Researcher, Analyst), Copilot Notebooks, Copilot Search, and seeded agent capacity. The on-ramp is [[Microsoft 365 Copilot Chat]] (included at no additional cost with eligible M365 commercial subscriptions); the $30 license is what turns Copilot from a chat sidebar into an in-app authoring partner grounded in your tenant.

## What it is

A per-user license that adds three things on top of an eligible M365/O365 subscription: (1) Copilot **inside the Office apps** (Word, Excel, PowerPoint, Outlook, OneNote) and Teams meetings/chat — generative drafting, summarization, action items, formula and chart authoring; (2) **work-mode chat** in [[Microsoft 365 Copilot Chat]], grounded in tenant data via [[Microsoft Graph]] (contrast with web-only chat, which is included at no additional cost across eligible M365 SKUs); (3) deep-reasoning and analysis agents — [[Researcher Agent]] and [[Analyst Agent]] — plus Copilot Notebooks, Copilot Search across tenant + connected sources, and seeded agent capacity for agents built in [[Copilot Studio]]. Multi-model since 2025: OpenAI GPT family + Anthropic Claude routable per task ([[Anthropic Claude in Copilot]]).

## Pricing

- **$30/user/month** paid yearly, **or $31.50/user/month** paid monthly (annual commitment in either case)
- Bundled in [[Microsoft 365 E7]] ($99/user/month) at no additional add-on charge
- **Unchanged in the July 2026 update** — Copilot was not in Microsoft's December 4, 2025 packaging announcement nor the February 16, 2026 expansion (which added Frontline, Business, standalones, Government, and Nonprofit but excluded Copilot); the July 1, 2026 base-SKU increase (E3 → $39, E5 → $60) was prerequisite-only and didn't change the $30 attach

## Prerequisites

- A **qualifying Microsoft 365 / Office 365 subscription** (any commercial M365 / O365 plan that includes the relevant Office apps; the early-2024 minimum-300-seat commitment and E3/E5-only floor have both been removed). Per Microsoft's prerequisite licenses doc: Business Basic / Standard / Premium, M365 E3 / E5 / F1 / F3, Office 365 E1 / E3 / E5 / F3, M365 A3 / A5 (faculty), M365 G3 / G5. "No-Teams" M365 variants also qualify.
- Tenant must be in a supported region.
- Microsoft 365 Copilot Chat is **included at no additional cost** for eligible M365 commercial subscriptions and is the on-ramp users hit first; the paid Copilot license layers in-app embedding, work-mode tenant grounding, and seeded agent capacity on top.

## Provides these features

- Copilot in [[Microsoft Word]], [[Microsoft Excel]], [[Microsoft PowerPoint]], [[Microsoft Outlook]], [[Microsoft OneNote]]
- Copilot in [[Microsoft Teams]] meetings / chat / channels / calling
- Microsoft 365 Copilot Chat in **work mode** — grounded in tenant data via Microsoft Graph (the work-mode toggle requires the paid M365 Copilot license; web-only mode is included at no additional cost with eligible M365 commercial subscriptions)
- [[Researcher Agent]] and [[Analyst Agent]] (deep-reasoning agents)
- Copilot Notebooks for project collaboration
- Copilot Search across tenant + connected sources (Graph Connectors substrate, same index as Microsoft Search)
- Copilot in Loop, Whiteboard, Forms, Stream
- AI image / video / poster / banner generation
- SharePoint Advanced Management and Copilot Analytics surfaces
- Seeded agent capacity for agents built in Copilot Studio (M365 Copilot users don't consume Copilot Credits for employee-facing agent usage up to fair-usage limits)
- [[Copilot Cowork]] (GA June 16, 2026 — requires the Copilot license PLUS Copilot Credits usage billing; not covered by the seeded fair-usage capacity above)

## Where it surfaces

- **Office apps (in-app Copilot):** Word, Excel, PowerPoint, Outlook (classic + new), OneNote — the authoring-partner surface. Requires the paid Copilot license per user.
- **Teams:** meeting recap with chapters / action items / generative answers; chat-history grounding; channel summarization. The chat-history grounding is the differentiator vs Zoom AI Companion / Slack AI.
- **Microsoft 365 Copilot Chat:** web mode at [m365copilot.com](https://m365copilot.com) (included at no additional cost with eligible M365 commercial subscriptions), work mode (tenant-grounded — paid Copilot license required), Microsoft 365 Copilot app (desktop / web / mobile), Edge sidebar, Outlook sidebar.
- **Researcher / Analyst:** in Copilot Chat as agent surfaces. Researcher does multi-step research with web + tenant grounding; Analyst does data-analysis with Excel + connected data. Both available to paid Copilot users (Researcher iOS/Android mobile added Sept 2025).
- **Copilot Notebooks / Copilot Pages:** project-collaboration surface for paid Copilot users.
- **Loop, Whiteboard, Forms, Stream:** Copilot capabilities surfaced in those apps for paid users.
- **Mobile:** Microsoft 365 Copilot mobile app (iOS / Android) carries Chat + Researcher + Analyst.

## Underpinned by

- [[Microsoft Graph]] — tenant data fabric (files, emails, calendar, chats, meetings, people)
- [[Work IQ]] — the next-gen organizational intelligence layer (preview as of April 2026; verify GA status at quote time)
- [[Microsoft Search]] — same index, different surface (see [[Microsoft Search]] for the Search-vs-Copilot-grounding comparison)

## Capability history through 2026

Microsoft no longer markets M365 Copilot capability releases as "Wave 1 / Wave 2 / Wave 3" — that branding has fallen off. Major capability adds since GA, in rough order:

- **November 2023 (GA):** Copilot in Word / Excel / PowerPoint / Outlook / Teams; Business Chat (the original work-grounded chat)
- **2024:** Outlook Copilot expansion; Copilot in OneNote, Loop, Whiteboard, Forms, Stream; Copilot Pages introduced
- **Early 2025:** minimum-300-seat commitment removed (Copilot opens to SMB); Copilot Studio agent surfaces inside Copilot Chat; Anthropic Claude added as a model option (Researcher + Excel agent mode initially)
- **Mid 2025:** Researcher + Analyst as named deep-reasoning agents; Copilot Notebooks; Copilot Search
- **October 2025:** [[Sales in Microsoft 365 Copilot]] / [[Service in Microsoft 365 Copilot]] / [[Finance in Microsoft 365 Copilot]] **bundled into the base $30 Copilot license at no additional cost** — legacy standalone Copilot for Sales ($40) / Service ($50) / Finance ($20) SKUs retired (see `project_copilot_role_bundling_oct_2025` for detail)
- **November 2025:** Microsoft 365 Copilot Chat name supersedes "Business Chat" / "M365 Chat"
- **January 7, 2026:** Anthropic becomes a Microsoft **subprocessor** — Claude operates under Microsoft's Product Terms / DPA / EDP / CCC, same as any Microsoft AI surface; legacy Anthropic-terms toggle deprecated (see [[Anthropic Claude in Copilot]] for the dual-toggle gate detail)
- **April 3, 2026:** "Copilot in M365 apps with Anthropic models" admin setting introduced — separate from the global subprocessor toggle, gates Claude routing inside Word/Excel/PowerPoint/Outlook/Teams Copilot specifically. Default ON for EU/EFTA/UK tenants created after March 25, 2026
- **June 2, 2026:** Microsoft Scout announced — an "always-on personal agent" (private preview in the Frontier program; usage-based pricing, cost guidance not yet published — announced-not-shipping for licensing purposes)
- **June 16, 2026:** [[Copilot Cowork]] GA — long-running agentic work, billed via Copilot Credits on top of the Copilot license
- **2026 (forward-looking):** agents inside Word / Excel / PowerPoint authoring surfaces; per-app capability expansion continues

## Governance

- [[Microsoft Purview DSPM for AI]] for prompt visibility, DLP for Copilot, and AI usage analytics
- [[Microsoft Agent 365]] (GA'd May 1, 2026) for governance over agents users build with Copilot Studio — identity, access, runtime
- Sensitivity Labels coverage and SharePoint permissions hygiene are pre-deployment readiness items, not post-deployment cleanup — Copilot honors existing permissions but inherits any over-sharing already in place

## Not the same as

| | What it is | Confuses with | Distinction |
|---|---|---|---|
| **Microsoft 365 Copilot** (this note) | $30/u/mo paid add-on; Copilot inside Office apps + work-mode tenant-grounded chat + Researcher + Analyst + Notebooks + seeded agent capacity | [[Microsoft 365 Copilot Chat]] | Chat is included at no additional cost with eligible M365 commercial subscriptions and provides web-grounded chat with EDP. **The $30 license is what unlocks** Copilot in Word/Excel/etc., work-mode tenant grounding, Researcher/Analyst, Notebooks, and seeded agent capacity. |
| **[[Microsoft 365 Copilot Chat]]** | Included-at-no-additional-cost web-grounded chat surface with EDP for users on eligible M365 commercial subscriptions | The full $30 Copilot | Chat alone has no in-app embedding, no tenant grounding (web mode only), no Researcher/Analyst, no Notebooks. The on-ramp, not a substitute. |
| **[[Microsoft Copilot]]** (consumer) | Free consumer Copilot at copilot.microsoft.com — not enterprise-data-protected | M365 Copilot Chat | Consumer Copilot has no EDP, no tenant grounding, no commercial agreement. Different product entirely; do not direct enterprise users to copilot.microsoft.com. |
| **[[Microsoft Copilot Pro]]** | Consumer / personal $20/mo subscription (now superseded by [[Microsoft 365 Premium]] for new customers) | M365 Copilot | Consumer SKU; not for commercial deployment, no EDP, separate billing path. |
| **[[Sales in Microsoft 365 Copilot]] / [[Service in Microsoft 365 Copilot]] / [[Finance in Microsoft 365 Copilot]]** | Role-scoped capabilities **inside** the base Copilot license (since Oct 2025) | Standalone "Copilot for Sales" SKUs | These are no longer separately purchased — capabilities are bundled into the $30 license. The legacy $40 / $50 / $20 SKUs are retired for new customers; existing SKU lines on renewals should be consolidated. |
| **[[Copilot Studio]]** | Agent-builder authoring tool for custom agents (PAYG via Copilot Credits or seeded capacity for M365 Copilot users) | M365 Copilot | Studio is the **builder**; M365 Copilot is the **consumer-of-agents** surface. M365 Copilot users get seeded agent capacity; Studio license is what's required to *author* agents. |
| **[[Microsoft Agent 365]]** | Agent governance / identity / runtime layer (GA'd May 1, 2026; $15/u/mo standalone) | M365 Copilot | M365 Copilot is the user-facing AI surface; Agent 365 governs the agents that Copilot Studio (or M365 Copilot users) creates. Different procurement axis. |
| **[[Microsoft Security Copilot]]** | $4/SCU/hour SOC-team AI assistant for Defender / Sentinel / Entra / Intune / Purview workflows | M365 Copilot | Different audience (SOC, not knowledge worker), different pricing model (SCU consumption, not per-user), different grounding (security signal data, not Office Graph). Both can coexist. |

## VAR positioning

- **Adoption is the bottleneck, not the license.** Microsoft has consistently reported single-digit-percent paid Copilot penetration through 2025-2026 (verify the latest figure at quote time — public earnings calls cite ~3-5% range, but the number drifts). Customers don't fail to buy Copilot; they fail to *use* it. Always run a Copilot readiness assessment first ([[Sensitivity Labels]] coverage, SharePoint over-sharing audit, named-pilot scope) — measure adoption against the Copilot Dashboard in Viva Insights.
- **Lead with Copilot Chat, upsell to the $30.** Microsoft 365 Copilot Chat is included at no additional cost with eligible M365 commercial subscriptions — that's the demo surface and the discovery surface. Customers feel the EDP-protected chat value before committing seats; the $30 license is what they need when (a) they want Copilot *inside* Word/Excel/PowerPoint/Outlook/Teams, (b) they want work-mode tenant grounding, or (c) they want Researcher / Analyst / Notebooks. Articulate the upgrade trigger, don't sell the SKU cold.
- **Researcher and Analyst are the deep-reasoning sell.** For knowledge-worker roles where multi-step research or data analysis is daily work (consultants, analysts, RFP writers, financial analysts), Researcher (multi-step web + tenant research) and Analyst (data analysis grounded in Excel + connected data) are the differentiated capabilities vs ChatGPT Enterprise. Both are in the base $30 license.
- **Notebooks and Copilot Search are the project-team sell.** Cross-source enterprise search (Graph Connectors substrate) and project-scoped Copilot Notebooks are the right pitch for project-team scenarios where information lives across SharePoint + ServiceNow + Salesforce + custom systems.
- **Multi-model is now a Copilot differentiator.** Anthropic Claude (Sonnet 4.5, Opus 4.5 as of April 2026) is selectable inside the enterprise compliance boundary at no additional cost. For customers comparing Copilot to ChatGPT Enterprise, **model choice without a separate Anthropic contract** is the differentiator. Caveats per [[Anthropic Claude in Copilot]]: dual-toggle gate in EU/EFTA/UK; unavailable in GCC / GCC High / DoD / sovereign clouds; education tenancy rules unspecified.
- **Agents are an attached procurement axis, not a feature.** [[Copilot Studio]] (build) + [[Microsoft Agent 365]] (govern, GA'd May 1, 2026) are separate procurement conversations from the per-user Copilot license. M365 Copilot users get seeded agent capacity but enterprise-scale custom agents need Studio licensing + Agent 365 governance. [[Microsoft 365 E7]] ($99) bundles all three (Copilot + Agent 365 + Entra Suite) — pivot upmarket where it fits.
- **Pre-sales hygiene matters more than post-sales support.** Sensitivity labels coverage and OneDrive / SharePoint permissions audit BEFORE deployment; post-deployment over-sharing surprises drive abandoned pilots. The readiness work IS the services engagement.
- **The legacy role SKUs are dead but the lines on renewals aren't.** Customers renewing in 2026 may still have Copilot for Sales / Service / Finance line items from pre-October 2025 contracts. Those capabilities are now bundled into the base Copilot license at no additional cost — don't quote the legacy SKUs to new customers; consolidate to base Copilot at renewal.

## Talking points

- $30/user/month add-on; bundled in [[Microsoft 365 E7]] ($99) — no separate Copilot SKU at the E7 tier
- [[Microsoft 365 Copilot Chat]] is the on-ramp at no additional cost with eligible M365 commercial subscriptions; the $30 license is what unlocks in-app Copilot + tenant grounding + Researcher/Analyst/Notebooks
- Adoption is the #1 problem — verify current paid-penetration figure at quote time; readiness assessment (labels + permissions hygiene) is non-optional
- Multi-model: OpenAI GPT family + Anthropic Claude routable per task; Claude operates as a Microsoft subprocessor since January 7, 2026 — same DPA / EDP / CCC as any Microsoft AI surface
- Role-scoped Sales / Service / Finance Copilot capabilities are bundled into base Copilot since October 2025; legacy standalone $40/$50/$20 SKUs retired for new customers
- Agents (Copilot Studio) and agent governance ([[Microsoft Agent 365]] GA'd May 1, 2026) are separate procurement axes — not the same conversation as per-user Copilot

## External links

- [M365 Copilot product page](https://www.microsoft.com/en-us/microsoft-365/copilot)
- [Copilot adoption hub](https://adoption.microsoft.com/en-us/copilot/)
- [Copilot service description](https://learn.microsoft.com/en-us/copilot/microsoft-365/)
- [Copilot prerequisites (Microsoft Learn)](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-licensing)
