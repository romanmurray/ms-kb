---
type: product
suite: Azure
category: ai
pillars: [Azure]
deployment-model: [cloud]
aliases: [Azure OpenAI, AOAI]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure AI Foundry]]"
  - "[[Azure AI Search]]"
  - "[[Azure AI Content Safety]]"
  - "[[Microsoft Defender for AI]]"
  - "[[Microsoft Purview DSPM for AI]]"
  - "[[Microsoft 365 Copilot]]"
  - "[[Microsoft Agent 365]]"
tags: [product, azure, ai, openai]
url: https://learn.microsoft.com/en-us/azure/ai-services/openai/
---

# Azure OpenAI Service

> **OpenAI models hosted in Azure with enterprise controls.** Frontier text/multimodal models (GPT-5 family with regular successor releases), reasoning models (o-series and codex variants), image generation, video generation (Sora family), audio (Whisper, gpt-4o-audio), and embedding models — all with Azure regional deployment, [[Microsoft Entra ID]]-native auth, VNet integration, private endpoints, and Azure billing / SLAs. Component of [[Azure AI Foundry]]'s broader Foundry Models catalog, but usable standalone when the customer only needs OpenAI models. Microsoft now offers a Foundry resource upgrade path that preserves the existing Azure OpenAI endpoint, API keys, and state. Default moderation via [[Azure AI Content Safety]] runs on every call (GA today). Threat protection via [[Microsoft Defender for AI]] / Defender for Cloud (GA today for AOAI workloads).

## What it is

AOAI is a managed service that fronts OpenAI's models with enterprise controls that OpenAI's direct API doesn't offer: Entra-based identity (no separate API keys in prod), VNet-contained endpoints, customer-controlled data residency, regional pinning, Managed Identity access, [[Azure Monitor]] telemetry, and consolidated Azure billing. For most Microsoft-shop customers asking "why not just use OpenAI's API?" AOAI's answer is governance + residency + billing consolidation, not capability differences (the models are the same).

### Model families

OpenAI's release cadence on Azure is fast — GPT-5 successor versions, codex variants, and Sora updates ship on a near-monthly basis. Treat any specific model ID below as a snapshot; verify current frontier model names and version dates against the [Azure OpenAI model list](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-models/concepts/models-sold-directly-by-azure?pivots=azure-openai) before quoting.

- **GPT-5 family and successors** — current frontier text + multimodal; multiple in-flight tracks (chat, codex, computer-use). As of April 2026, GPT-5.5 was the most recently released frontier model; GPT-5.4 / 5.3 / 5.2 / 5.1 / 5 series remain in production
- **o-series reasoning models** — chain-of-thought reasoning for math, code, analysis. Codex-tuned variants ship under the same family
- **Embedding models** — `text-embedding-3-small` / `large`; for [[Azure AI Search]] vector indexes
- **Image generation** — current generation includes DALL-E 3 and GPT-Image-1
- **Video generation** — Sora family (Sora-2 added Q1 2026)
- **Audio** — Whisper (STT), gpt-4o-audio (bi-directional audio)
- **Computer-use models** — experimental models trained for the Responses API computer-use tool

### Deployment options

- **Standard (PAYG)** — regional, metered per token, pooled capacity
- **Provisioned Throughput Units (PTUs)** — reserved capacity with monthly / annual / 3-year commitment terms; predictable latency + rate limits
- **Global / Data Zone deployments** — traffic routes to the most available region; Data Zone keeps within a geographic boundary for residency
- **Fine-tuning** — supervised, DPO, RFT; available on select models

### Enterprise controls that direct-OpenAI API doesn't offer

- **Entra ID / Managed Identity auth** — no API keys required in production
- **Private endpoints + VNet integration** — inference traffic stays within customer network
- **Customer-Managed Keys (CMK)** — encryption of stored prompts/completions with customer's Key Vault keys
- **Regional deployment** — data processed in a specific Azure region for residency requirements
- **Your Data feature** — native RAG grounding against [[Azure AI Search]] / [[Azure Storage]] / Cosmos, without building the RAG loop yourself
- **Default Content Safety** — [[Azure AI Content Safety]] moderation runs automatically on inputs and outputs (GA today); can be tuned or disabled with approval
- **Abuse monitoring + human review opt-out** — enterprise customers can opt out of abuse-monitoring review after Microsoft approval (regulated-industry requirement)

## Pricing model

**Per-token consumption** for text/multimodal models (input + output, cached input priced lower), **per-image** for image-gen, **per-minute** for audio. Rates vary by model and change regularly; embedding models are cheapest, reasoning models most expensive.

- **Standard deployment** — PAYG, no commitment
- **Provisioned Throughput Units (PTUs)** — reserved capacity bought in monthly / annual / 3-year terms. Substantial discount on predictable volume; specific % varies by model — verify current rates on Microsoft's Azure OpenAI pricing page
- **Azure Savings Plans** — additional commitment-based discount layer on top of PAYG
- **Fine-tuning** — training cost (per token) + hosting cost (per hour) while the fine-tuned model is deployed

**Typical project spend:** TODO — verify against Microsoft's Azure OpenAI pricing page for the specific model + region. A defensible quote requires (a) prompt + completion token volume per day, (b) model choice, (c) region, (d) whether the customer needs PTUs for SLA, (e) fine-tuning (if any). POC workloads routinely under $500/month; production chatbots/assistants commonly $2K–$50K/month; high-volume applications (customer-service fleets, agent swarms) reach six+ figures monthly.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure OpenAI Service** (this note) | OpenAI models delivered via Azure with enterprise controls | OpenAI direct API (`api.openai.com`) | Same models, different surface. Azure = Entra auth, VNet, residency, Azure billing. OpenAI API = faster access to new models (Azure lags by days-to-weeks), simpler signup, no Azure account required. |
| **OpenAI direct API** | OpenAI's own consumer/enterprise API | AOAI | Above. For Microsoft-shop customers with residency or procurement constraints: AOAI. For dev POCs and customers without Azure: direct API. |
| **[[Azure AI Foundry]]** | Pro-code platform for building AI apps + agents | AOAI | Foundry is the surrounding platform; AOAI is one component (the OpenAI slice of Foundry's model catalog). Customers can use AOAI directly without Foundry; new customers should usually land on Foundry for the agent + RAG + eval tooling. |
| **Anthropic / Meta / Mistral / xAI in Azure** | Other model providers in Foundry's catalog | AOAI | AOAI is OpenAI-model-only. For Claude, Llama, Mistral, Grok, etc., customers use Foundry's broader catalog (which routes to per-model endpoints, not AOAI). |
| **Azure Machine Learning** | Classical ML (training, MLOps, experiments) | AOAI | Different workload. AML doesn't host OpenAI models; AOAI doesn't train classical models. Coexist cleanly. |
| **[[Azure AI Content Safety]]** | Input/output moderation API | AOAI's default Content Safety | AOAI bundles a managed Content Safety filter on every call by default (GA today). The standalone Content Safety API is for moderating non-AOAI workloads (custom models, third-party APIs). |

**Rule of thumb:** if the customer's use case is "use OpenAI models with enterprise controls" → AOAI. If the use case is "build an AI app with RAG, agents, and evals using any model" → Foundry (which uses AOAI underneath for OpenAI models). If the use case is "train our own model on our data" → Azure ML.

## Where it surfaces

- **Azure portal** → Azure OpenAI resource blade
- **ai.azure.com** — Foundry portal exposes AOAI deployments and playgrounds
- **Python / .NET / JavaScript SDKs** — `openai` package configured with Azure endpoint; `azure-ai-openai` variants
- **REST API** — OpenAI-compatible endpoint hosted at the customer's Azure region
- **Azure CLI** — `az cognitiveservices account` for AOAI provisioning; `az ml` for Foundry-managed flows
- **Key Vault + Managed Identity** — recommended auth path; eliminates API keys in code

## Recommended companions

- [[Azure AI Content Safety]] — bundled by default (GA today); can be tuned for stricter filters or disabled with Microsoft approval
- [[Azure AI Search]] — retrieval layer for AOAI's "Your Data" RAG feature; required for most grounded-chatbot scenarios
- [[Microsoft Defender for AI]] via [[Microsoft Defender for Cloud]] — threat protection (prompt injection, model abuse) for AOAI workloads; **GA today for AOAI specifically**
- [[Microsoft Purview DSPM for AI]] (classic) — **GA today** — governance over AOAI prompts/responses via Enterprise AI app registration with Azure AI subscription connector
- [[Microsoft Entra ID]] + Managed Identity — strongly recommended over API-key auth for production
- [[Azure Monitor]] + Application Insights — telemetry on token usage, latency, errors

## VAR positioning

- **"Why Azure for OpenAI?" is the deal question.** Customers ask this every time. The defensible answer is **not** capability — the models are identical. The answer is governance + residency + billing consolidation: Entra-native auth, VNet endpoints, regional deployment, Azure billing against existing commits. For regulated industries (healthcare, financial services, government), residency often is the decision by itself.
- **PTUs are the consumption-deal mechanic.** For predictable production workloads (>$10K/month in token spend), PTU commits beat PAYG by a meaningful margin. VAR motion: help the customer forecast steady-state token volume, commit to 1-year PTUs, get optimization consulting on prompt length / caching / model-tier-right-sizing attached as services.
- **"Your Data" + AI Search is a short-path-to-POV.** For customers wanting "ChatGPT on our data," AOAI's Your Data feature + Azure AI Search + an Entra-based identity wrapper cuts the hand-stitched RAG timeline meaningfully. Foundry's Foundry IQ extends this further — if the customer needs multi-source retrieval + evaluation harness, move them to Foundry. If they just need "one knowledge base, one chatbot," Your Data is faster.
- **Defender for AI for AOAI specifically — GA today.** When a security-skeptical customer raises "how do you detect prompt injection / jailbreaks / model abuse against our AOAI deployment?" — Defender for Cloud's AI threat protection covers AOAI today. This is a concrete Microsoft answer, not a roadmap promise. It's genuinely a differentiator vs. direct-OpenAI-API (which has no equivalent Microsoft-tenant-integrated threat detection).
- **Competitive landscape:**
    - **OpenAI direct API** — the closest alternative. Wins on speed to new model access and simpler signup; loses on Microsoft-shop governance integration.
    - **AWS Bedrock** — AWS-native equivalent; broader third-party model catalog including Anthropic Claude as a first-class citizen; weaker in Microsoft-shop customers.
    - **Google Vertex AI (Gemini)** — strong Gemini integration; tight BigQuery + data-platform tie-ins; narrower in Microsoft-shop adoption.
    - **Anthropic direct API** — for customers committed to Claude; AOAI doesn't serve Claude (Claude is in Foundry's broader catalog, not AOAI).
    - **Databricks Mosaic / custom-hosted open models** — for customers running Llama / Mistral / open-source on Databricks or custom infra.
- **Positioning vs. direct OpenAI:** lead with three concrete differences — (1) Entra + Managed Identity auth (no API keys in prod), (2) VNet + private endpoints (traffic doesn't leave the customer's network), (3) regional residency (pin inference to a specific Azure region). Customers skeptical of Azure-lag on new-model availability: acknowledge honestly, and position PTUs + existing commits as offsetting rationale.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure AI Foundry]] — broader platform; AOAI is one component
- [[Azure AI Search]] — retrieval / grounding layer for AOAI's Your Data feature
- [[Azure AI Content Safety]] — default moderation, bundled on every AOAI call
- [[Microsoft Defender for AI]] — threat protection for AOAI (GA today via Defender for Cloud)
- [[Microsoft Purview DSPM for AI]] — prompt/response governance for AOAI (GA today via Enterprise AI app registration)
- [[Microsoft 365 Copilot]] — built on AOAI models (customers don't deploy AOAI to consume Copilot; Microsoft runs that)
- [[Microsoft Agent 365]] — agent governance control plane (GA'd 2026-05-01); AOAI-powered agents register

## External links

- [Azure OpenAI Service documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Azure OpenAI Service pricing](https://azure.microsoft.com/en-us/pricing/details/cognitive-services/openai-service/)
- [What's new in Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-services/openai/whats-new)
- [Azure OpenAI model list (by region)](https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/models)
