---
type: product
suite: Security
category: data-security
status: ga
pillars: [Security]
deployment-model: [cloud]
in-skus: [Agent-365]
aliases: [AI Hub, Purview AI Hub, Microsoft Purview AI Hub, DSPM for AI, DSPM for AI classic]
part-of:
  - "[[Microsoft Purview]]"
related:
  - "[[Microsoft Purview]]"
  - "[[Microsoft Purview DSPM]]"
  - "[[Microsoft Purview Information Protection]]"
  - "[[Microsoft Purview Data Loss Prevention]]"
  - "[[Microsoft Purview Insider Risk Management]]"
  - "[[Microsoft 365 Copilot]]"
  - "[[Microsoft Agent 365]]"
  - "[[Microsoft Defender for AI]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft Purview Suite]]"
prerequisites:
  - "[[Microsoft 365 E5]]"
tags: [product, security, purview, ai, dspm, data-security]
url: https://learn.microsoft.com/en-us/purview/ai-microsoft-purview
---

# Microsoft Purview DSPM for AI

> **Data Security Posture Management for AI-interaction surfaces.** The governance answer for generative-AI deployments — visibility into what prompts users submit, what sensitive data flows into LLMs, what DLP applies to Copilot interactions. Formerly branded **AI Hub** (Nov 2024 rebrand); now labeled **DSPM for AI (classic)** in the Purview portal — GA and in production today. The new unified **[[Microsoft Purview DSPM|DSPM (preview)]]** **merges both classics** — DSPM classic (data-estate posture) and DSPM for AI classic (this note) — into a single console. GA targeted **early June 2026** per Microsoft message-center update MC1191257. **Both classics remain accessible** alongside the unified preview; all three experiences share the same E5 / E5 Compliance entitlement. Part of the **Data Security pillar of [[Microsoft Purview]]**.

## What it is

DSPM for AI gives security and compliance teams **visibility and control over generative-AI usage** across three surfaces:

- **Microsoft AI apps** — [[Microsoft 365 Copilot]], Copilot Studio agents, [[Microsoft Agent 365]] fleet
- **Third-party AI assistants** — ChatGPT (consumer + enterprise), Google Gemini, Anthropic Claude, others reached via browser
- **Enterprise AI apps built on Azure OpenAI or custom LLM endpoints** — first-party and line-of-business AI

For each surface it answers: *who used AI, what prompts did they submit, did sensitive data leave the tenant, what DLP policies apply, what compliance risk did that create*. Outputs feed [[Microsoft Purview Data Loss Prevention|DLP]], [[Microsoft Purview Insider Risk Management|IRM]], and [[Microsoft Purview Communication Compliance|Communication Compliance]] the same way any other Purview signal source does.

### Core capabilities

- **AI interaction discovery** — catalogs every AI interaction (prompts, responses, attachments) across supported surfaces
- **Sensitive data detection in prompts** — runs [[Sensitivity Labels]] and DLP classifiers against prompt content, flags PII / confidential / regulated data leaving for an LLM
- **DLP for AI** — blocks, warns, or audits AI interactions based on policy (e.g., "don't send customer PII to ChatGPT")
- **Insider risk signals** — surfaces risky AI usage patterns (bulk prompts from departing employees, unusual query volumes)
- **Compliance reporting** — readiness reports for EU AI Act, NIST AI RMF, ISO 42001, mapped via [[Microsoft Purview Compliance Manager]]
- **Agent governance** — extends to [[Microsoft Agent 365]] agent populations: what are agents prompting, what data are they pulling

## Cost model

- **Bundled in [[Microsoft 365 E5]]** ($60 /user/month since July 1, 2026) — full DSPM for AI capabilities
- **Bundled in [[Microsoft Purview Suite]]** ($12 /user/month add-on, requires [[Microsoft 365 E3]] or [[Office 365 E3]] base) — full DSPM for AI capabilities
- **No standalone SKU** — DSPM for AI does not ship as a separate add-on; customers reach it via the E5 stack or E5 Compliance add-on
- **Classic-vs-preview note:** the tool was in preview as "AI Hub" from 2024 through 2025, renamed and GA'd as DSPM for AI, and is now labeled **(classic)** in the Purview portal. The unified **[[Microsoft Purview DSPM|DSPM (preview)]]** is the successor that **merges both classics** — data-estate DSPM classic + DSPM for AI classic — into a single console; GA targeted early June 2026 per MC1191257. Licensing is unchanged across all three experiences: E5 or E5 Compliance. Customers who evaluated during any era do not re-license.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Purview DSPM for AI** (this note) | Posture + DLP for **AI-interaction surfaces** (prompts, LLM responses) | The parent [[Microsoft Purview DSPM\|DSPM]] | DSPM for AI narrows DSPM's scope to AI workloads specifically |
| **[[Microsoft Purview DSPM]]** (preview) | The **unified DSPM** experience — **merges both classics** (data-estate DSPM + DSPM for AI) into a single console with one prioritized risk queue | DSPM for AI classic | Preview today; GA early June 2026 per MC1191257. Both classics remain accessible alongside the unified preview — no forced migration. All three experiences share the same E5 / E5 Compliance entitlement. |
| **[[Microsoft Defender for AI]]** | **Threat** detection for AI workloads (prompt injection, model abuse) | DSPM for AI | Defender for AI = *threats* (jailbreaks, prompt injection, model extraction); DSPM for AI = *data exposure* (what sensitive data went into which prompt) |
| **"AI Hub"** (old name) | Same product, pre-rebrand | N/A — just the old name | The Nov 2024 rebrand moved the product under the DSPM umbrella. Aliases preserve the old name for search. |
| **[[Microsoft 365 Copilot]]** | The AI assistant itself | DSPM for AI | Copilot is the assistant; DSPM for AI is the governance layer over Copilot usage (+ ChatGPT, Gemini, etc.) |

**Rule of thumb:** DSPM for AI is the AI-interaction slice of the DSPM umbrella. If a customer asks about "AI Hub," they mean this product — the rebrand didn't change capabilities, just moved it under a coherent DSPM brand.

## Where it surfaces

- **Microsoft Purview portal** — `purview.microsoft.com` → Data Security Posture Management → AI (primary admin UI)
- **Microsoft 365 admin center** — license + feature enablement
- **Defender XDR portal** — cross-links from AI-related incidents (prompt-injection alerts, risky AI usage)
- **End-user surfaces** — Copilot prompt-time warnings when a submitted prompt would trigger a DLP policy; audit visible to admins, not to end users

## Prerequisites

- [[Microsoft 365 E5]] OR [[Microsoft Purview Suite]] (on top of [[Microsoft 365 E3]] or [[Office 365 E3]])

## Recommended companions

Not licensing prerequisites — but DSPM for AI lands poorly without them:

- Information Protection labels and classifiers deployed via [[Microsoft Purview Information Protection]] — DSPM for AI reuses IP's detection surface, so without labeled content, policies have nothing to match on
- For Copilot / Agent 365 coverage: [[Microsoft 365 Copilot]] or [[Microsoft Agent 365]] licenses on the same tenant
- Edge browser with Purview browser extension for third-party AI coverage (ChatGPT, Gemini, Claude in the browser)

## VAR positioning

- **The headline pitch: "you can't deploy Copilot without Purview."** Security-skeptical customers routinely block Copilot rollouts with "but what data can it see, and what happens when users paste secrets into prompts?" DSPM for AI is the direct answer — it shows Copilot prompts, flags sensitive data, and applies DLP. Position as the **governance prerequisite for any serious Copilot deployment**, not an optional add-on.
- **The ChatGPT / shadow-AI angle is the second pitch.** Most enterprises already have ChatGPT usage they haven't sanctioned. DSPM for AI shows it — browser-based AI interactions, what prompts were submitted, what left the tenant. For customers without a Copilot budget yet, the "we'll show you your shadow-AI exposure" pitch is often what unlocks a DSPM for AI / E5 Compliance deal.
- **E5 Compliance ($12) is the usual attach path.** Customers on E3 who want DSPM for AI are typically not ready for full E5 ($60). E5 Compliance adds the full Purview stack — DSPM for AI plus IRM, eDiscovery Premium, Audit Premium, DLM — for $12/user/month. Model against E5 step-up ($21 gap from E3) — E5 Compliance wins unless the customer also wants Defender XDR or Teams Phone.
- **Don't quote DSPM for AI alone.** There is no standalone SKU. When a customer asks "how much is DSPM for AI," correct to "it's bundled in E5 or E5 Compliance" and move the conversation to the bundle. Isolated "AI governance only" deals don't exist in Microsoft's current packaging.
- **Pair with [[Microsoft Purview Information Protection]] as a precondition.** DSPM for AI relies on the IP classifier + labels surface — if the customer hasn't labeled data, policies have nothing to match on. Include an **IP labeling deployment** in any DSPM for AI quote; otherwise the tool ships empty and the customer blames the tool.
- **Classic-vs-preview positioning.** The production SKU is **DSPM for AI (classic)** — GA today. The new **unified [[Microsoft Purview DSPM|DSPM (preview)]]** merges both classics (data-estate DSPM + DSPM for AI) into a single console; GA targeted early June 2026 per MC1191257. **Either classic works** today and through GA — Microsoft is not forcing migration. When a customer asks "is this production-ready?" → yes, either classic works; opt into the unified preview if they want a look at the GA experience. Don't let the "(classic)" label read as end-of-life — both classics remain accessible at GA, and licensing is unchanged across all three experiences.
- **Competitive landscape — the DSPM-for-AI category is crowded.** Major competitors (all shipped by early 2026):
  - **BigID** — established data discovery/catalog vendor; strongest data-estate coverage outside M365; weaker native integration with Copilot/Office.
  - **Varonis** — strong file-activity telemetry; has added AI-risk dashboards; wins where the customer already runs Varonis for file analytics.
  - **Securiti** — privacy-and-AI-governance pure play; competitive on AI Act / ISO 42001 reporting; smaller install base in Microsoft shops.
  - **Rubrik Data Security Posture** — backup-company pivot into DSPM; strong on data recovery overlap; weaker on real-time prompt inspection.
  - **Normalyze** — newer cloud-native DSPM (Now part of Proofpoint after Feb 2025 acquisition); good multi-cloud (AWS, GCP, Azure, Snowflake); thinner M365-specific AI governance.
- **Positioning vs those competitors:** Microsoft's differentiator is **tenant-native integration** — DSPM for AI reuses IP classifiers, DLP policies, IRM risk signals already deployed in the tenant, with no separate console or policy language. For Microsoft-shop customers that's a significant simplification. **Where Microsoft loses:** customers with heavy non-Microsoft data estates (Snowflake, Databricks, AWS-native workloads) get better multi-cloud coverage from BigID / Normalyze / Securiti. DSPM for AI's scope is centered on M365 + Azure-hosted AI, not the whole enterprise data estate.

## Related

- [[Microsoft Purview]] — the umbrella portfolio; DSPM for AI lives in the Data Security pillar
- [[Microsoft Purview DSPM]] — the parent (non-AI) DSPM; DSPM for AI is the AI-workload slice
- [[Microsoft Purview Information Protection]] — classifier + label surface that DSPM for AI reuses
- [[Microsoft Purview Data Loss Prevention]] — policy enforcement surface for DLP-on-AI
- [[Microsoft Purview Insider Risk Management]] — cross-feed of risky AI usage signals
- [[Microsoft 365 Copilot]] — the primary Microsoft AI surface DSPM for AI observes
- [[Microsoft Agent 365]] — agent governance surface DSPM for AI extends into
- [[Microsoft Defender for AI]] — sibling product for AI *threat* detection (vs DSPM for AI for *data exposure*)
- [[Microsoft 365 E5]] / [[Microsoft Purview Suite]] — the two licensing paths

## External links

- [Learn about DSPM for AI (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/ai-microsoft-purview)
- [Microsoft Purview product page](https://www.microsoft.com/en-us/security/business/microsoft-purview)
- [Secure data as AI scales: Microsoft Purview innovations at RSA 2026 (Microsoft Security Blog)](https://techcommunity.microsoft.com/blog/microsoft-security-blog/secure-data-as-ai-scales-new-microsoft-purview-innovations-at-rsa-2026/4503665)
