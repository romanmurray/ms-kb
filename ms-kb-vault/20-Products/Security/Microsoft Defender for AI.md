---
type: product
suite: Security
category: threat-protection
status: ga-with-preview-components
pillars: [Security]
deployment-model: [cloud]
in-skus: [Agent-365]
aliases: [Defender for AI, Defender for AI Services, Defender for Cloud AI services, AI threat protection in Defender for Cloud, AI services plan]
part-of:
  - "[[Microsoft Defender for Cloud]]"
related:
  - "[[Microsoft Defender for Cloud]]"
  - "[[Microsoft Defender XDR]]"
  - "[[Microsoft Purview DSPM for AI]]"
  - "[[Azure AI Content Safety]]"
  - "[[Azure OpenAI Service]]"
  - "[[Azure AI Foundry]]"
  - "[[Microsoft Agent 365]]"
  - "[[Microsoft Sentinel]]"
  - "[[Azure Machine Learning]]"
tags: [product, security, ai, threat-protection, defender]
url: https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-threat-protection
---

# Microsoft Defender for AI

> **Threat detection for Azure-hosted AI workloads.** Detects jailbreaks, prompt injection, credential theft, sensitive data leakage, phishing URLs in prompts/responses, wallet abuse, and anomalous access patterns against generative AI apps and agents. Ships as a **plan within [[Microsoft Defender for Cloud]]** (portal label: *Defender for AI Services*). Works with [[Azure AI Content Safety]] Prompt Shields and Microsoft threat intelligence; alerts flow into [[Microsoft Defender XDR]]. **GA today for Azure OpenAI model deployments and the Azure AI Model Inference service; Foundry Agent Service detections and a handful of AOAI detections are still Preview** (docs updated 2026-04-16). Sibling of **[[Microsoft Purview DSPM for AI]]**: Defender for AI covers *threats*, DSPM for AI covers *data exposure*.

## What it is

An Azure-subscription-level plan inside [[Microsoft Defender for Cloud]] that watches generative-AI traffic to Azure-hosted models and agents, runs behavioral + threat-intel detections on prompts and responses, and raises security alerts into the Defender XDR portal. It's the threat-detection counterpart to the preventive [[Azure AI Content Safety]] filter and the data-governance-oriented [[Microsoft Purview DSPM for AI]].

**Three components** of the plan, each toggled independently after the plan is enabled on a subscription:

1. **Suspicious prompt evidence** — includes redacted segments of the user prompt and model response in each alert so the SOC can triage intent. Can be disabled; detection continues but alert evidence is masked.
2. **Data security for AI interactions** — the handoff to [[Microsoft Purview]] for DSPM for AI, DLP, Insider Risk, Audit, eDiscovery, and Communication Compliance. **Requires a separate Purview license** (not included in Defender for AI). **Does not cover Foundry agent prompt data** per current Microsoft docs — Foundry-agent Purview integration is not available and hasn't been roadmapped.
3. **AI model security** — scans models in [[Azure Machine Learning]] registries for embedded malware, unsafe operators/serialization vulnerabilities, exposed secrets. Currently **Preview**.

### Core detection families (GA unless noted)

**For AOAI model deployments and the Azure AI Model Inference service:**

- **Jailbreak attempts** (blocked + detected variants, via Prompt Shields) — GA
- **ASCII-smuggling prompt injection** (hidden/invisible instructions in prompts) — GA
- **Credential theft in model responses** — detects when the model returns what looks like leaked credentials — GA
- **Phishing URL family** — three alerts: malicious URL in model response, user-prompt-sourced, unknown-source — GA
- **Suspicious user-agent** and **suspicious/Tor IP access** — threat-intel-driven — GA
- **Wallet attacks** (denial-of-wallet) — recurring-request and volume-anomaly variants — GA
- **Access anomaly** and **anomalous service principal initial access** — GA
- **Anomalous tool invocation** — AI app calls one of its connected tools in a way that deviates from baseline — GA
- **Suspicious sensitive data mentioned** — anomaly detection for novel sensitive-info-type patterns in responses — **Preview**
- **LLM Reconnaissance** — detects probing-style prompts (extract system instructions, map capabilities) that typically precede injection/jailbreak — **Preview**

**For Microsoft Foundry Agent Service (all Preview, docs updated 2026-04-16):**

Agent-flavored variants of the above — agentic jailbreak (blocked + detected), ASCII smuggling on agents, user-phishing against agents, suspicious IP / anonymized IP / user-agent on agents, malicious URL in agent response, malicious URL in agent **tool output**, agentic wallet-attack volume anomaly, **agent instruction prompt leak**, and agent LLM reconnaissance. Function, not just AOAI-for-agents — the tool-output detections are specific to Foundry's tool-calling runtime. **Status tag: all Preview today. Do not position Foundry-agent threat protection as a shipping Microsoft differentiator without this caveat.**

**For Azure ML models at rest:** *Malicious content detected in uploaded AI model* — Preview.

## Cost model

- **Consumption-priced, billed per token scanned.** No seat license. Not bundled in any M365 or E5 SKU.
- **30-day free trial, capped at 75 billion tokens.** Billing starts when the cap is hit if it happens inside the 30 days, otherwise at day 30.
- **Text tokens only at this phase — image and audio tokens are not scanned.** Deals centered on multi-modal AI workloads should not assume full coverage.
- **Per-token pricing lives on the [Defender for Cloud pricing page](https://azure.microsoft.com/pricing/details/defender-for-cloud/)** — verify current rate before quoting; Microsoft has adjusted it at least once since GA.
- **Defender XDR correlation** is included in the plan — no separate Sentinel/XDR license required just for AI-alert correlation, though [[Microsoft Sentinel]] adds cross-source SIEM if the customer wants to blend AI alerts with non-Azure telemetry.
- **Purview integration (component #2) requires a separate Purview license** — typically [[Microsoft 365 E5]] or [[Microsoft Purview Suite]]. Don't price Defender for AI as if it includes the Purview-side data security features.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Defender for AI** (this note) | **Threat detection** for AI workloads — jailbreak, injection, credential theft, wallet abuse, anomalous access | [[Azure AI Content Safety]] | Content Safety **blocks a single harmful request at runtime**. Defender for AI **detects patterns across many requests** and raises alerts to the SOC. They stack — Content Safety Prompt Shields is in fact the detection engine behind Defender for AI's jailbreak alerts. |
| **[[Microsoft Purview DSPM for AI]]** | Data posture + DLP for AI interactions | Defender for AI | DSPM for AI = *what sensitive data went into which prompt* (governance). Defender for AI = *what attacks are targeting the AI app* (threats). Both feed the SOC; they answer different questions and are licensed completely differently (DSPM for AI = E5/E5 Compliance; Defender for AI = per-token Azure meter). |
| **[[Azure AI Content Safety]]** | Per-request input/output filtering (hate, violence, self-harm, jailbreak, PII patterns, protected material) | Defender for AI | Content Safety is preventive and runs inline. Defender for AI is detective and runs after the fact on captured prompts/responses. The jailbreak alerts literally reuse Content Safety Prompt Shields as the detector, then surface patterns Content Safety can't — volume anomalies, access anomalies, tool-invocation anomalies. |
| **[[Microsoft Defender for Cloud]]** parent | The umbrella CSPM + CWPP product — Servers, Databases, Storage, APIs, Containers, AI services, etc. | Defender for AI | Defender for AI is **one of the plans inside** Defender for Cloud, enabled on a subscription alongside (or independent of) Defender for Servers, Defender CSPM, and the other plans. |
| **[[Microsoft Agent 365]]** | The Entra-side control plane for agent identity, Conditional Access, and observability | Defender for AI | Agent 365 governs agents' **identity + permissions + lifecycle** (Entra Agent ID, Conditional Access on agents, Agent Registry). Defender for AI watches **what attackers do to those agents at runtime**. Agent 365 is seat-licensed ($15/user/month, GA'd 2026-05-01); Defender for AI is per-token. |
| **[[Microsoft Defender XDR]]** | The unified SOC portal | Defender for AI | XDR is the pane-of-glass where Defender for AI alerts show up alongside endpoint, identity, and email alerts. Defender for AI is the *source* of AI alerts; XDR is the *destination*. |
| **Third-party AI security (Lakera, Protect AI, Prompt Security, HiddenLayer, Robust Intelligence)** | AI-security pure-plays | Defender for AI | Deeper cross-model-provider coverage (OpenAI direct, Anthropic, open-source LLMs), but a **separate console and policy language**. Defender for AI wins on **tenant-native integration** for Azure-hosted workloads; loses where the customer runs AI outside Azure. |

**Rule of thumb:** if the question is "did this single request cross a content line" → Content Safety. If it's "what sensitive data leaked into prompts this month" → DSPM for AI. If it's "is someone attacking our AI deployment right now" → Defender for AI.

## Where it surfaces

- **Azure portal → Microsoft Defender for Cloud → Environment settings → [subscription] → Defender plans → AI services** — enable/disable, component toggles
- **Microsoft Defender XDR portal** (`security.microsoft.com`) — alerts, incidents, correlation across AI and non-AI surfaces; this is where the SOC actually works from
- **Azure portal on the protected resource** — alerts also attach to the AOAI resource, Foundry Agent Service resource, or AI Model Inference resource
- **Azure Monitor / Log Analytics** — exportable alert stream for custom reporting
- **[[Microsoft Sentinel]]** — cross-source SIEM correlation when Sentinel is present (optional)

## Prerequisites

Defender for AI is a sub-plan of Defender for Cloud, not a standalone SKU — its parent relationship is captured in `part-of`, not repeated here as a prereq (per vault convention).

- Defender for Cloud enabled on the target Azure subscription (see parent note)
- Owner or Contributor role on the subscription to enable the plan
- Azure commercial cloud — not available in Azure Government, 21Vianet, or connected AWS accounts
- For the data-security component only: a Purview license (typically M365 E5 or E5 Compliance — see Cost model)
- For AI model security scanning: models registered in Azure Machine Learning workspaces/registries

## Recommended companions

Not licensing prerequisites — but Defender for AI is more useful with each of these in place:

- **[[Microsoft Defender XDR]]** — the portal the SOC uses; alerts are substantially less actionable in isolation than correlated with identity/endpoint/email signals
- **[[Azure AI Content Safety]]** — pair for defense-in-depth: Content Safety blocks, Defender for AI detects patterns; jailbreak coverage specifically depends on Content Safety Prompt Shields being active
- **[[Microsoft Purview DSPM for AI]]** — the data-security side; DSPM for AI reads the same prompt/response stream for governance while Defender for AI reads it for threats. Customers almost always want both
- **[[Microsoft Sentinel]]** — optional SIEM for multi-source correlation, long-retention, custom analytics
- **[[Microsoft Entra ID]] with Managed Identity / user-context tokens** — alerts are more useful (and Purview integration requires) requests authenticated with user context, not static API keys

## VAR positioning

- **The headline pitch: the tenant-native threat-detection answer for Azure AI.** When a security-skeptical customer raises *"how do you detect prompt injection, jailbreaks, credential exfil, and model abuse against our AOAI or Foundry deployment?"* — Defender for AI is the concrete Microsoft answer, not a roadmap promise. GA today for AOAI and AI Model Inference; SOC gets alerts in Defender XDR with MITRE ATT&CK tactics tagged. **This is a real differentiator vs. direct OpenAI API** (no equivalent tenant-integrated threat detection) and vs. AWS Bedrock / Vertex AI (native AI-threat-detection is thinner or absent).
- **Consumption pricing is a feature, not a bug, for the VAR conversation.** No per-seat license to negotiate. Trial is generous (75B tokens / 30 days) — enough to run meaningful POVs without procurement involvement. Position as *"turn it on during the AOAI POV, let it catch real alerts in the customer's own traffic, then price against observed token volume."* Concrete + measurable. Model per-token rate against actual AOAI token spend — Defender for AI is typically a low-single-digit percentage overhead on top of AOAI consumption.
- **Pair with DSPM for AI as the full governance-and-protection story.** One pitch line: *"DSPM for AI tells you what data your people are putting into AI. Defender for AI tells you what attackers are doing to the AI itself. You want both. They hit separate budget lines — DSPM for AI lands on the M365 E5 / E5 Compliance seat license; Defender for AI lands on the Azure consumption meter — so they don't compete for the same dollar."* This is the single strongest multi-SKU position in the Microsoft AI security story.
- **Foundry Agent Service coverage is Preview — be explicit.** As of 2026-04-16 docs, **every** Foundry-agent detection is Preview, and **Purview integration for Foundry agents is explicitly not available**. For a customer mid-deal on Foundry Agent Service: position the AOAI-layer detections (which do cover the models those agents call) as GA, and position the agent-specific detections as *"in active preview, shipping steadily, not fully GA yet"* with a follow-up check at customer kickoff. **Do not position Foundry agent threat protection as a complete GA story** — it will not age well if the customer pushes on specifics.
- **Azure Gov / 21Vianet / AWS disqualifies.** Commercial cloud only. A FedRAMP-high or Chinese-cloud customer cannot use Defender for AI today — route them to DSPM for AI (which has broader cloud availability) and Content Safety, and flag the gap honestly rather than promising a roadmap.
- **Multi-modal deployments have a coverage gap today.** Text tokens only; image and audio tokens aren't scanned. For customers planning heavy image-input workloads (vision, document understanding, speech-to-text front-ends), this is a real limitation worth surfacing upfront — it avoids a post-deployment surprise.
- **Competitive landscape — the AI-security-tooling category is crowded and moving fast:**
  - **Lakera Guard** — AI-security pure-play with strong prompt-injection research and cross-model-provider coverage (OpenAI direct, Anthropic, open-source). Wins on depth of AI-specific detection; loses on Azure-tenant integration.
  - **Protect AI** — acquired by Palo Alto Networks July 2024 and now part of Cortex. Strong on ML supply chain (model scanning, artifact provenance); wins in Palo-Alto-shop accounts.
  - **Prompt Security** — runtime inline enforcement (proxy model), strong on third-party SaaS AI coverage (ChatGPT, Claude, Gemini at the browser layer). Closer to a Purview-DSPM-for-AI + Content-Safety overlap than a Defender-for-AI overlap.
  - **HiddenLayer** — model-scanning and ML-supply-chain depth, strong in regulated-industry accounts.
  - **Robust Intelligence** — acquired by Cisco August 2024, integrating into Cisco AI Defense. Strong on red-teaming/evaluation; wins in Cisco-shop accounts.
- **Positioning vs those competitors:** Microsoft's differentiator is **tenant-native integration** — Defender for AI reuses the Content Safety detection stack, surfaces into Defender XDR alongside endpoint/identity/email alerts, correlates with the same subscription-level Defender for Cloud posture, and bills on the Azure meter. For a Microsoft-shop customer on Azure-hosted AI that's a large operational simplification — no new console, no new policy language, no separate procurement. **Where Microsoft loses:** customers running AI outside Azure (OpenAI direct, Anthropic direct, self-hosted open-source LLMs, multi-cloud AI with AWS Bedrock + Azure). Pure-plays like Lakera and Prompt Security have deeper cross-provider coverage; honest positioning saves the deal later.

## Related

- [[Microsoft Defender for Cloud]] — parent; Defender for AI is one of its plans
- [[Microsoft Defender XDR]] — the SOC portal where Defender for AI alerts live
- [[Microsoft Purview DSPM for AI]] — sibling for *data exposure*; pair with Defender for AI for full governance + protection
- [[Azure AI Content Safety]] — the runtime filter; Prompt Shields is the detection engine behind Defender for AI's jailbreak alerts
- [[Azure OpenAI Service]] — primary GA-today protection surface
- [[Azure AI Foundry]] — Foundry Agent Service coverage is Preview; AOAI-layer coverage is GA
- [[Microsoft Agent 365]] — control-plane governance for agents (identity/Conditional Access); pairs with Defender for AI's runtime threat detection
- [[Microsoft Sentinel]] — optional SIEM for cross-source correlation
- [[Azure Machine Learning]] — target of the AI model security scanning component (Preview)

## External links

- [AI threat protection overview (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-threat-protection)
- [Enable threat protection for AI services (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-onboarding)
- [Alerts for AI services — full alert reference (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/defender-for-cloud/alerts-ai-workloads)
- [Defender for Cloud pricing (Azure)](https://azure.microsoft.com/pricing/details/defender-for-cloud/)
