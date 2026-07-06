---
type: product
suite: Azure
category: ai
pillars: [Azure]
deployment-model: [cloud]
aliases: [Content Safety, Azure Content Safety]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure OpenAI Service]]"
  - "[[Azure AI Foundry]]"
  - "[[Microsoft Defender for AI]]"
  - "[[Microsoft Purview DSPM for AI]]"
tags: [product, azure, ai, safety, moderation]
url: https://learn.microsoft.com/en-us/azure/ai-services/content-safety/
---

# Azure AI Content Safety

> **Input/output moderation and safety filtering for AI workloads.** Detects harmful categories (hate, violence, sexual, self-harm), prompt-injection attempts (Prompt Shields), groundedness violations, copyright/protected-material leakage, and custom-category policy violations. Runs by default on every [[Azure OpenAI Service]] call (GA today). Surfaced as a responsible-AI filter in [[Azure AI Foundry]]. Available as a standalone REST/SDK API for non-AOAI AI workloads (custom models, third-party LLMs, image-gen pipelines).

## What it is

Content Safety is **about filtering** — detecting and blocking harmful or policy-violating content at input or output time. It is **distinct from** [[Microsoft Defender for AI]], which is about **threat detection** (monitoring for jailbreak campaigns, model-extraction attacks, abuse patterns). Customers routinely conflate them; the rule of thumb is "Content Safety = per-request filtering; Defender for AI = tenant-wide threat monitoring."

### Core capabilities

- **Text moderation** (GA) — four categories (hate, violence, sexual, self-harm) with severity scoring; multi-language support
- **Image moderation** (GA) — same four categories for images; used for user-generated content and image-gen output filtering
- **Prompt Shields** (GA) — detects prompt injection and jailbreak attempts against LLM inputs; handles both user-crafted and document-embedded injection patterns
- **Groundedness detection** (preview) — flags LLM responses that are unsupported by the supplied context (critical for RAG; reduces hallucination risk)
- **Protected Material detection** (GA) — identifies known copyrighted text or code in LLM outputs (useful when customers need to manage IP exposure)
- **Task adherence API** (preview) — detects when tool use by AI agents is misaligned, unintended, or premature in the context of a user interaction
- **Custom categories** (preview) — customer-defined policy categories via few-shot / trained classifiers; both standard and rapid (emerging-pattern) variants
- **Blocklists** — exact-match + regex block rules for organization-specific terms

### Default vs. standalone deployment

- **Default on AOAI** — every [[Azure OpenAI Service]] call runs through Content Safety input and output filters automatically. This is bundled — no separate provisioning or billing. Sensitivity thresholds can be tuned in the AOAI resource; opting out requires Microsoft approval (regulated-industry use cases)
- **Standalone API** — for filtering non-AOAI workloads (custom-hosted Llama, third-party LLMs, image-gen pipelines). Per-call pricing, separate resource

## Pricing model

**Per-call consumption** when used standalone; **bundled free** when running as AOAI's default filter.

- **Standalone API** — per 1K text records or per 1K images; Prompt Shields, groundedness, and Protected Material priced separately
- **Default on AOAI** — no separate charge; filter cost is absorbed in AOAI pricing

**Typical project spend:** TODO — verify against Microsoft's Content Safety pricing page. Standalone moderation at typical SaaS scale (hundreds of thousands of calls/month) usually runs low-hundreds of dollars; high-volume consumer-scale moderation reaches thousands monthly.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure AI Content Safety** (this note) | Per-request input/output filtering for AI workloads | [[Microsoft Defender for AI]] | **Content Safety = filter; Defender for AI = threat detection.** Content Safety blocks a single harmful request in real time. Defender for AI detects patterns across many requests (jailbreak campaigns, abuse monitoring). They complement each other. |
| **[[Microsoft Defender for AI]]** | Threat protection for AI workloads | Content Safety | See above. Defender for AI is GA today for AOAI via Defender for Cloud. |
| **OpenAI Moderation API** | OpenAI's own content moderation endpoint | Content Safety | Direct competitor. Content Safety has broader coverage (Prompt Shields, groundedness, Protected Material) and integrates with the broader Azure AI stack. Cost-competitive. |
| **AOAI's default filter** | The managed Content Safety filter on every AOAI call | Standalone Content Safety | They're the same product, different deployment surface. The default filter runs on AOAI calls automatically; the standalone API is for filtering non-AOAI workloads. |
| **[[Microsoft Purview Data Loss Prevention|Purview DLP]]** | Sensitive-data prevention for M365 Copilot prompts | Content Safety | Very different surfaces. DLP catches SSN/credit-card/PII patterns entering M365 Copilot prompts (GA partial, preview partial). Content Safety catches hate/violence/jailbreak patterns in AOAI/Foundry workloads. Both are "AI safety" but cover different risks. |

**Rule of thumb:** if the question is "block this request because it's harmful/unsafe" → Content Safety. If it's "detect ongoing attacks against our AI deployment" → Defender for AI. If it's "don't let customer PII into M365 Copilot prompts" → Purview DLP.

## Where it surfaces

- **Azure portal** → Content Safety resource (when used standalone)
- **Content Safety Studio** (`contentsafety.cognitive.azure.com`) — interactive playground for testing policies, tuning thresholds, building custom-category classifiers
- **AOAI resource config** — default filter thresholds tuned here when on AOAI
- **Foundry portal** (`ai.azure.com`) — Responsible AI dashboard surfaces Content Safety signals on Foundry workloads
- **REST API + SDKs** — Python, .NET, JavaScript

## Recommended companions

- [[Azure OpenAI Service]] — Content Safety runs as the default filter on every AOAI call (GA today)
- [[Azure AI Foundry]] — Foundry's Responsible AI dashboard surfaces Content Safety metrics; agents built in Foundry can enforce custom categories
- [[Microsoft Defender for AI]] — pair with Content Safety for defense-in-depth (filtering + threat detection)
- [[Microsoft Purview DSPM for AI]] — **GA today** — DSPM for AI can ingest Content Safety signals for compliance reporting across AOAI / Foundry deployments

## VAR positioning

- **"It's on by default — why pay extra?"** is the first customer question. For pure-AOAI workloads, customers don't pay extra; Content Safety runs automatically. The paid motion is (a) standalone API for non-AOAI workloads, (b) Prompt Shields / groundedness / Protected Material for AOAI customers who want beyond-default filtering, (c) custom-category classifiers for customer-specific policy (e.g., "block discussion of our unreleased product names").
- **Prompt Shields is the jailbreak-protection conversation.** Customers evaluating AI deployments against security teams often get asked "how do you stop users from jailbreaking the model?" Prompt Shields is the Microsoft answer — detects both direct (user-crafted) and indirect (document-embedded) prompt injection. GA today. Concrete differentiator vs. rolling your own filter.
- **Groundedness detection is the hallucination-reduction conversation.** For RAG customers with quality complaints ("the chatbot makes things up even with our documents"), groundedness detection flags unsupported outputs. Works in conjunction with AI Search / Foundry IQ grounding. Currently in preview — set expectations accordingly with security-skeptical customers.
- **Regulated industries need Protected Material detection.** Financial services and legal customers often worry about LLMs regurgitating copyrighted training data. Protected Material detection flags known-copyrighted text in outputs. Not a complete IP-safety solution, but a material defensible layer.
- **Competitive landscape:**
    - **OpenAI Moderation API** — the direct equivalent. Content Safety wins on broader coverage (Prompt Shields, groundedness, Protected Material) and Azure-stack integration.
    - **AWS Bedrock Guardrails** — Bedrock's equivalent; similar feature set; wins in AWS-shop deployments.
    - **Hive Moderation / Perspective API / Checkstep** — specialized third-party moderation providers; strong in consumer-trust-and-safety use cases; typically weaker on LLM-specific threats like prompt injection.
    - **Custom Llama Guard deployments** — for customers running open models and wanting customized safety layers.
- **Positioning:** Content Safety's differentiator is **default-on-AOAI and native Foundry integration**. For Azure-shop customers, no stitching required. Where it loses: customers committed to non-Azure LLMs get comparable coverage from the platform-native alternatives.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure OpenAI Service]] — runs Content Safety by default on every call
- [[Azure AI Foundry]] — Responsible AI dashboard surfaces Content Safety metrics
- [[Microsoft Defender for AI]] — complementary threat detection (GA today for AOAI)
- [[Microsoft Purview DSPM for AI]] — governance layer that can ingest Content Safety signals (GA today)

## External links

- [Azure AI Content Safety documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/)
- [Azure AI Content Safety pricing](https://azure.microsoft.com/en-us/pricing/details/cognitive-services/content-safety/)
- [Prompt Shields overview](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Groundedness detection](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/groundedness)
