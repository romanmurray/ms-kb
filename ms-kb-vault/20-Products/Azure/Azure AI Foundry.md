---
type: product
suite: Azure
category: ai
pillars: [Azure, Copilot]
deployment-model: [cloud]
aliases: [AI Foundry, AI Studio, Azure AI Studio, Microsoft Foundry]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure OpenAI Service]]"
  - "[[Azure AI Search]]"
  - "[[Azure AI Content Safety]]"
  - "[[Microsoft Agent 365]]"
  - "[[Microsoft Entra Agent ID]]"
  - "[[Copilot Studio]]"
  - "[[Microsoft 365 Copilot]]"
  - "[[Microsoft Purview DSPM for AI]]"
  - "[[Microsoft Defender for AI]]"
tags: [product, azure, ai, agents, platform]
url: https://learn.microsoft.com/en-us/azure/ai-foundry/
---

# Azure AI Foundry

> **Microsoft's pro-code platform for building, testing, deploying, and managing AI apps and agents.** The Azure-side counterpart to [[Microsoft 365 Copilot]] (end-user AI) and [[Copilot Studio]] (low-code/citizen-dev agents): **Foundry is where developers build custom enterprise AI.** Includes the **Foundry Models** catalog (1,900+ models from OpenAI, Anthropic, Meta, Mistral, xAI, and more, as of April 2026 — verify current count at quote time), the **Foundry Agent Service** for multi-agent orchestration, **Foundry IQ** for managed RAG/retrieval (announced Ignite 2025), plus tooling for prompt orchestration, evaluations, red-teaming, and responsible-AI safeguards. Renamed from **Azure AI Studio** in May 2025; Microsoft has since consolidated AI surfaces under the broader **Microsoft Foundry** umbrella with **Foundry Tools** (Vision, Speech, Document Intelligence, Content Safety) as the umbrella name for AI services. Agents built in Foundry register automatically in [[Microsoft Agent 365]] for identity and governance.

## What it is

Foundry is the **development and runtime environment** for custom enterprise AI on Azure. Where [[Microsoft 365 Copilot]] is "AI in Microsoft's productivity surfaces" and [[Copilot Studio]] is "agents you can build without code," Foundry is "build your own AI with the full developer toolchain." It consolidates what used to be several disconnected Azure AI properties (AI Studio, Azure ML prompt-flow, standalone Azure OpenAI) under a single portal and SDK.

### Core components

- **Foundry Models catalog** — 1,900+ foundation models across OpenAI (GPT-5 family + successors, o-series reasoning, Sora video, embeddings, audio), Anthropic (Claude family), Meta (Llama), Mistral, xAI (Grok), DeepSeek, and open-source; customers choose per-workload. Catalog count grows quickly — verify current scope at quote time
- **Foundry Agent Service** — managed runtime for multi-agent systems; native A2A (agent-to-agent) protocol, OAuth 2.0, [[Model Context Protocol]] (MCP) support
- **Foundry IQ** (Ignite 2025) — managed RAG / retrieval layer; indexes enterprise data, handles chunking, embedding, re-ranking, and grounded response generation. Replaces the "stitch LangChain + pgvector + re-ranker ourselves" pattern
- **Prompt flow** — visual LLM orchestration, versioning, and debugging
- **Evaluations & red-teaming** — built-in eval harness for hallucination, safety, and task-completion metrics; automated red-teaming for jailbreak / prompt-injection resistance
- **Responsible AI toolkit** — content filters via [[Azure AI Content Safety]], bias detection, provenance tracking
- **Deployment** — serverless APIs, dedicated compute, Provisioned Throughput Units (PTUs) for reserved capacity

### Governance integration (status-tagged)

Foundry's governance story leans on four tenant-native integrations, each at a different GA state as of 2026-04-22. Overclaiming these erodes trust when a customer's IT team goes to verify — know which ship today.

- **[[Microsoft Purview DSPM for AI]] (classic) — GA today.** Foundry registers as an "Enterprise AI app" (via Azure AI subscription connector), which flows Foundry prompts/responses into Purview for discovery, classification, and compliance reporting. This is the correct Foundry governance surface today.
- **[[Microsoft Entra Agent ID]] — GA'd 2026-05-01.** Each Foundry-deployed agent gets its own first-class Entra identity.
- **[[Microsoft Agent 365]] — GA'd 2026-05-01.** The agent governance control plane. Foundry-deployed agents register in Agent 365 for Agent Registry, Conditional Access on agents, observability dashboards, and audit. $15/user/month standalone (or bundled in [[Microsoft 365 E7]]).
- **[[Microsoft Defender for AI]] via Defender for Cloud — mixed.** Azure OpenAI Service threat protection (prompt injection, model abuse detection) is GA. Foundry Agent Service runtime-specific detections beyond AOAI are unverified at Microsoft docs and may be preview or roadmap — confirm current state before positioning with a security-skeptical customer.
- **[[Microsoft Purview Data Loss Prevention|Purview DLP]] — not applicable to Foundry.** Purview DLP's "Microsoft 365 Copilot and Copilot Chat" policy location covers M365 Copilot only. Prompt-level DLP for Foundry runtime flows through **DSPM for AI** (above), not the Copilot DLP surface. (M365 Copilot's own "block SITs in prompts" feature is itself still preview as of April 2026.)

The tenant-native story is real — but the complete picture is "DSPM for AI + Azure OpenAI threat protection today, with identity/governance control-plane attaching at May 1 GA." Don't position the whole stack as shipping.

## Pricing model

**Consumption-based, not seat-licensed.** The Foundry portal and SDKs are free; charges come from the underlying services the customer uses.

- **Model inference** — per-token pricing (input + output) via [[Azure OpenAI Service]] or direct model deployments; rates vary significantly by model and change regularly
- **Foundry Agent Service** — metered per agent-run + underlying model calls + compute
- **Foundry IQ (RAG)** — metered per indexed document, per query, plus [[Azure AI Search]] capacity
- **[[Azure AI Content Safety]]** — per moderation call (image + text)
- **Compute** — VM or serverless-container time for custom endpoints
- **Storage, egress, monitoring** — standard Azure rates via [[Azure Monitor]] and [[Azure Storage]]

**Typical project spend:** TODO — verify against Microsoft's published Azure pricing page before quoting. A defensible sizing estimate needs (a) model choice, (b) prompt + response token volume per day, (c) retrieval surface size (AI Search tier + index size), (d) Content Safety call volume, (e) compute/hosting for custom endpoints. Don't quote ballpark $/month ranges without running the customer's workload through the Azure Pricing Calculator — Foundry projects vary over two orders of magnitude between POC and production scale.

**Commitment discounts.** Provisioned Throughput Units (PTUs) for Azure OpenAI and Azure Savings Plans apply to predictable token volume. Discount percentages are published on the Azure OpenAI pricing page — verify current rates before quoting, as Microsoft adjusts these regularly.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure AI Foundry** (this note) | Pro-code Azure platform for building AI apps / agents | [[Copilot Studio]] | Foundry = **pro-code** (Python/TypeScript SDKs, custom endpoints, CI/CD); Copilot Studio = **low-code** (visual canvas, templates, citizen devs). Output of both can register in Agent 365 once GA. |
| **[[Copilot Studio]]** | Low-code agent builder for business users | Foundry | See above. Copilot Studio agents are typically conversational + M365-grounded; Foundry agents are typically LOB-specific and integrate with non-Microsoft systems. |
| **[[Microsoft 365 Copilot]]** | End-user Copilot embedded in Word / Outlook / Teams | Foundry | M365 Copilot is a **consumer** product (a customer buys it per seat); Foundry is what that customer would use to **build** their own custom Copilot. |
| **[[Azure OpenAI Service]]** | OpenAI models hosted in Azure with enterprise controls | Foundry | Azure OpenAI is one **component** of Foundry — the OpenAI slice of the model catalog. Foundry is the surrounding platform (agents, RAG, evals). Customers can still use Azure OpenAI directly without Foundry. |
| **Azure Machine Learning** | Classical ML platform (training, MLOps, experiments, CV/forecasting) | Foundry | Azure ML and Foundry coexist. Foundry = gen-AI / LLM / agents (new workloads). Azure ML = supervised learning, forecasting, computer vision training, MLOps pipelines (still-shipping). Don't tell an ML-heavy customer to "migrate to Foundry" — the use cases are different. *Azure ML note deferred to a later batch; see ROADMAP Follow-ups.* |
| **[[Microsoft Agent 365]]** (GA'd 2026-05-01) | Governance control plane for agents — identity, access, audit, observability | Foundry Agent Service | **Agent 365 ≠ Foundry Agent Service.** Agent 365 is governance; Foundry Agent Service is runtime. Foundry builds and deploys agents; those agents register in Agent 365 for the Agent Registry, Conditional Access, and audit. Customers routinely conflate "Agent 365 = where I build agents" — it isn't. |
| **[[Azure Bot Service]] / Bot Framework** | Legacy Microsoft conversational-AI platform | Foundry | Bot Service predates both Copilot Studio and Foundry. New builds: Copilot Studio for conversational/low-code, Foundry for multi-agent/pro-code. Existing bots migrate case-by-case. |
| **AI Studio** (old name) | Same product, pre-rebrand | — | Renamed to Azure AI Foundry in May 2025. Aliases preserve the old name for search and customer references. |

**Rule of thumb:** if the customer's use case is "embed AI in our internal LOB app," "build a customer-facing chatbot with our data," or "deploy a multi-agent workflow" → **Foundry**. If it's "bring AI to our Outlook/Excel/Teams" → **M365 Copilot**. If it's "our ops team wants a bot on the SharePoint intranet" → **Copilot Studio**.

## Where it surfaces

- **Azure portal** → AI + Machine Learning → Azure AI Foundry
- **ai.azure.com** — the standalone Foundry portal (dev-facing UI); identity federated with Entra
- **Azure CLI** — `az ai` command family
- **Python, TypeScript, .NET SDKs** — `azure-ai-*` packages
- **VS Code extension** — Azure AI Studio / Foundry plugin (prompt-flow authoring, eval runs)
- **Microsoft 365 admin / Agent 365 console** — Foundry-deployed agents surface in the Agent Registry for governance

## Recommended companions

Foundry is a platform — it lands poorly without its typical companion services:

- [[Azure AI Search]] for retrieval; Foundry IQ is built on top of it but direct AI Search access is also common
- [[Azure AI Content Safety]] for input/output filtering — Foundry exposes it but the customer has to provision
- [[Azure OpenAI Service]] with Provisioned Throughput Units (PTUs) for production-scale token workloads
- [[Microsoft Agent 365]] for agent identity, Conditional Access, and audit once agents reach production
- [[Microsoft Purview DSPM for AI]] for governance over prompts/responses flowing through Foundry-deployed apps
- [[Azure Monitor]] + Application Insights for telemetry on deployed AI apps

## VAR positioning

- **The Azure consumption deal, not a seat deal.** Foundry monetizes as Azure consumption — no seat licensing, no SKU. VAR margin comes from (a) sizing and committing spend (Reserved Capacity, PTUs, Savings Plans), (b) helping the customer optimize (Foundry IQ beats hand-rolled RAG, PTU discounts vs PAYG), and (c) services attached — custom agent builds are services-heavy engagements with high NRC and ongoing MRC.
- **"Copilot, or build our own?" → Foundry conversation.** Customers asking this are Foundry prospects, not Copilot prospects. Position as complementary: "Copilot is for M365 productivity — emails, documents, meetings. Foundry is for your custom LOB app, your customer-facing chatbot, your multi-agent automation. Most enterprises need both." If the use case requires proprietary data models, industry-specific workflows, or non-Microsoft system integration, Foundry.
- **Foundry IQ is the RAG-category wedge.** Announced at Ignite 2025, Foundry IQ is a managed RAG layer that substantially cuts the "we'll stitch it ourselves with LangChain + pgvector + a re-ranker" conversation. For customers currently running homegrown RAG with quality complaints (hallucinations, stale data), lead with a Foundry IQ demo on their data — it's often the shortest path to a proof-of-value.
- **Pair with [[Microsoft Agent 365]] for production deployments.** Agent 365 GA'd 2026-05-01 at $15 /user/month; Foundry-built agents register in it for identity, Conditional Access, and audit. For any enterprise deploying more than a handful of agents, Agent 365 is a near-mandatory attach. Customers often don't discover the requirement until a security review flags ungoverned agents.
- **Governance story vs. "just use the OpenAI API directly."** A common objection: "we'll just hit OpenAI's API, why Azure?" Foundry's answer is tenant-native governance — [[Microsoft Entra ID]] for dev/admin identity (GA), [[Microsoft Purview DSPM for AI]] for prompt/response oversight (GA for Foundry via Enterprise AI app registration), Azure OpenAI threat protection via [[Microsoft Defender for AI]] (GA for AOAI; broader Foundry-specific detections unverified), [[Microsoft Entra Agent ID]] + [[Microsoft Agent 365]] for agent-identity / agent-governance (both GA'd 2026-05-01), Azure regional deployment for data residency, consolidated billing. For regulated industries (financial services, healthcare, government) this set of integrations drives the decision.
- **Competitive landscape — the AI-platform category is crowded:**
    - **AWS Bedrock** — broader third-party model catalog in AWS-shop accounts; weaker agent orchestration than Foundry; Anthropic Claude Opus / Sonnet is a strong differentiator after Amazon's 2024–25 Anthropic investment and the Claude-native enterprise features in Bedrock.
    - **Google Vertex AI** — strong Gemini integration and deep data-platform tie-ins (BigQuery → Vertex → Looker pipelines); weak in Microsoft-shop customer adoption; Vertex Agent Builder competes with Foundry Agent Service.
    - **Databricks Mosaic AI** — wins when the customer's data platform is already Databricks; fine-tuning and custom-model-training edge; lacks Microsoft-tenant governance integration.
    - **Direct OpenAI / Anthropic APIs** — customers sometimes pick these for simplicity and cost-transparency; Foundry wins on enterprise controls, regional deployment, Azure billing, identity integration, and multi-model portability.
    - **Snowflake Cortex** — strong inside Snowflake-native data deals; narrower scope than Foundry but wins where the customer's data gravity is already Snowflake.
- **Positioning vs. those competitors:** Foundry's differentiator is **tenant-native integration** — Entra identity for agents, Purview DLP for prompts, Defender XDR for threat, Agent 365 for governance, all sharing the same admin surfaces. For Microsoft-shop customers that bundle is a significant simplification. **Where Foundry loses:** AWS-heavy or GCP-heavy customers get better multi-cloud coverage elsewhere, and customers with deep Databricks or Snowflake investments face real data-gravity trade-offs.
- **Rebrand note.** Product was **Azure AI Studio** from 2023 through April 2025, renamed to **Azure AI Foundry** in May 2025. Expect customer references to "AI Studio" for another year or two — the `AI Studio` / `Azure AI Studio` aliases preserve search matches. Separately, "Microsoft Foundry" is the corporate umbrella brand that now includes Foundry on Azure plus adjacent properties; in casual customer conversation, "Foundry" usually means this product (Azure AI Foundry).

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure OpenAI Service]] — model-access component of Foundry (the OpenAI slice of the model catalog)
- [[Azure AI Search]] — retrieval layer that Foundry IQ builds on
- [[Azure AI Content Safety]] — input/output moderation surface Foundry uses
- [[Microsoft Agent 365]] — governance control plane where Foundry-deployed agents register
- [[Microsoft Entra Agent ID]] — identity primitive for each agent Foundry deploys
- [[Copilot Studio]] — low-code sibling for citizen-dev agent building
- [[Microsoft 365 Copilot]] — end-user Copilot product; Foundry is what customers use to build their own
- [[Microsoft Purview DSPM for AI]] — governance surface for prompts/responses flowing through Foundry apps
- [[Microsoft Defender for AI]] — sibling product for AI threat detection (prompt injection, model abuse)

## External links

- [Azure AI Foundry documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/ai-foundry/)
- [Azure AI Foundry product page](https://azure.microsoft.com/en-us/products/ai-foundry/)
- [Foundry Agent Service overview (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/ai-foundry/agents/)
- [What's new in Azure AI Foundry (release notes)](https://learn.microsoft.com/en-us/azure/ai-foundry/whats-new)
