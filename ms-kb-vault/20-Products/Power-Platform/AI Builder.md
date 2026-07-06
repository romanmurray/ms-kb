---
type: product
suite: Power-Platform
category: ai
pillars: [Power-Platform]
deployment-model: [cloud]
status: ga
aliases: [AI Builder, Microsoft AI Builder]
related:
  - "[[Power Apps]]"
  - "[[Power Automate]]"
  - "[[Copilot Studio]]"
tags: [product, power-platform, ai]
url: https://learn.microsoft.com/en-us/ai-builder/
---

# AI Builder

> Pre-built and customizable AI models that plug into [[Power Apps]] and [[Power Automate]] flows — document processing, prediction, classification, object detection, sentiment, text generation.

## What it does

Drag-drop AI capability for makers who aren't data scientists. Common model families:

- **Document processing** — invoice/receipt/ID extraction, structured and unstructured forms
- **Prediction** — binary and multiclass outcome models trained on Dataverse tables
- **Category classification** — route tickets, tag records, bucket free-text
- **Sentiment analysis** — positive/negative/neutral on text fields
- **Object detection + image description** — spot things in photos
- **Text generation** — GPT-backed prompts callable from flows (added to all seeded credit tiers in 2024)

## Licensing — two-speed transition in flight

AI Builder runs on a **service-credit** meter. Every model invocation consumes credits; credits are pooled at the tenant level. Microsoft is transitioning AI Builder licensing in two phases, and the right framing depends on which side of each cutoff a customer is on.

### Phase 1 — November 1, 2025 (already in effect)

Per [Microsoft Learn — Overview of licensing for AI Builder](https://learn.microsoft.com/en-us/ai-builder/administer-licensing) (quoted: *"On November 1, 2025, there are major changes to AI Builder licensing"*):

- **AI Builder capacity add-ons can only be purchased as a renewal or true-up by *existing* customers.** New customers can no longer purchase the historical $500/month-per-million-credits add-on.
- **New customers must purchase Copilot Credits** to run AI Builder features — the new currency for AI Builder consumption.
- AI Builder trials are discontinued.
- AI Builder features in apps and flows automatically consume **AI Builder credits first**, then overflow to **Copilot Credits** if any are assigned to the environment.
- In Copilot Studio agent contexts, AI Builder features always consume Copilot Credits (no AI-Builder-credit fallback).

### Phase 2 — November 1, 2026

Per the cached `power-platform/admin/powerapps-flow-licensing-faq.md` (Microsoft Learn): *"The 5,000 AI Builder credits will be removed on November 1, 2026."*

- Seeded **5,000 AI Builder credits per user per month** removed from:
  - [[Power Apps Premium]]
  - [[Power Automate Premium]]
  - Power Automate Process
  - Power Automate Hosted Process
  - D365 user licenses that previously included seeded AI Builder credits
- Post-Phase-2: customers have only two paths — **existing customers** can continue buying AI Builder capacity add-ons via renewal/true-up AND/OR use Copilot Credits; **new customers** rely on Copilot Credits exclusively.

### Standalone capacity add-ons (existing customers only, post-November-1-2025)

Per the Microsoft Learn `power-automate-licensing/add-ons.md` doc: each unit of the AI Builder capacity add-on includes **1 million service credits per month**. Existing-customer renewal / true-up only after Nov 1, 2025.

- **AI Builder capacity add-on** — historical price ~$500/month per 1M credits unit, annual commitment. Verify renewal pricing at quote time; price has moved multiple times since the Copilot-era bundling started.

### What still ships seeded today (until November 1, 2026)

- **Seeded credits in Power Apps Premium and Power Automate Premium** — 5,000 AI Builder service credits per user per month, pooled at the tenant level. Enough for light/moderate use; not enough for production doc-processing at scale.
- **Power Automate Process and Hosted Process** include seeded AI Builder credits scoped to those flows.
- **Dynamics 365 user licenses** include some AI Builder entitlements for app-scoped scenarios (e.g., D365 Customer Service form processing).

### Common VAR mistake to avoid

Don't tell new customers to "migrate to AI Builder credit-pack purchases" — they can't, since November 1, 2025. The right answer for new customers running AI Builder is **Copilot Credits**.

## Positioning vs Copilot Studio + Azure AI

AI Builder overlaps with newer surfaces. When deciding:

- **[[Copilot Studio]]** — better for conversational / agent workloads, generative answers over knowledge, orchestration with tools. Newer customers with agent needs often go here first.
- **Azure AI services** — better for custom model training, production-scale doc intelligence, or when a pro-dev team owns the integration.
- **AI Builder** — best when a citizen developer is already in [[Power Apps]] or [[Power Automate]] and wants to drop an AI step into a flow without leaving the low-code surface.

For existing AI Builder customers the models and credit meter remain supported; Microsoft has not deprecated it.

## Built on

- [[Microsoft Dataverse]] — training data, model metadata, and prediction outputs live in Dataverse

## Integrates with

- [[Power Apps]] — drop a prebuilt or custom AI model into a canvas or model-driven app without leaving the low-code surface; predictions surface as form fields, gallery filters, or button actions
- [[Power Automate]] — call AI Builder actions from cloud or desktop flows (document processing on incoming attachments, sentiment routing, prediction-driven branching)
- [[Copilot Studio]] — overlap surface for newer agent / generative workloads; AI Builder models can be invoked from agent actions and consume **Copilot Credits** in agent contexts (no AI-Builder-credit fallback)

## Talking points

- **Two-speed transition is the headline.** Phase 1 (November 1, 2025, already in effect): new customers can no longer purchase AI Builder capacity add-ons — only existing customers can renew or true-up. Phase 2 (November 1, 2026): the seeded 5,000 AI Builder credits per user per month go away from [[Power Apps Premium]], [[Power Automate Premium]], Power Automate Process, Power Automate Hosted Process, and Dynamics 365 user licenses that carry them.
- **Copilot Credits is the new currency.** Every new-customer quote with AI Builder workloads needs Copilot Credits sized for that consumption — sentiment, doc processing, prediction, text generation all draw from the credit pool.
- **Consumption order matters.** AI Builder features in apps and flows consume AI Builder credits first, then overflow to Copilot Credits. In Copilot Studio agent contexts, AI Builder features always consume Copilot Credits (no AI-Builder-credit fallback).
- **Don't tell new customers to "migrate to AI Builder credit-pack purchases."** They can't, since November 1, 2025. The right answer for new customers running AI Builder is Copilot Credits, sized to expected document / prediction / generation volume.
- **AI Builder is not deprecated.** Microsoft still ships the models and supports the credit meter; the strategic shift is metering currency, not product retirement. Existing customers should plan for both paths (renewable add-ons + Copilot Credits) and budget the post-November-2026 seeded-credit gap.
- **Decision tree at quote time.** AI Builder fits when a citizen developer is already in [[Power Apps]] or [[Power Automate]] and wants to drop an AI step into a flow. [[Copilot Studio]] fits agent / conversational / generative-answer workloads. Azure AI services fit custom-trained models and production-scale document intelligence owned by a pro-dev team.
- **Document processing is the highest-volume real-world use case.** Invoice / receipt / ID / structured-form extraction. Anchor sizing conversations on monthly page or document volume rather than user count — the credit math is consumption-driven, not seat-driven.

## External links

- [AI Builder docs](https://learn.microsoft.com/en-us/ai-builder/)
- [AI Builder pricing + credit consumption](https://learn.microsoft.com/en-us/ai-builder/administer-licensing)
