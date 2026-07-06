---
type: product
suite: Copilot
category: ai-agent
pillars: [Copilot]
deployment-model: [cloud]
in-skus: [M365-Copilot]
aliases: [Analyst]
part-of:
  - "[[Microsoft 365 Copilot]]"
related:
  - "[[Researcher Agent]]"
  - "[[Microsoft Agent 365]]"
tags: [product, copilot, agent, reasoning]
url: https://support.microsoft.com/en-us/topic/get-started-with-analyst-in-microsoft-365-copilot-ff505b9c-a06c-4be9-b855-69d89b1d25d2
---

# Analyst Agent

> **Reasoning agent inside [[Microsoft 365 Copilot]]** that thinks like a data scientist. Built on a reasoning-optimized model, uses chain-of-thought to work through complex data analysis iteratively, and can execute Python in-session to crunch numbers. GA June 2025. **Included in Microsoft 365 Copilot ($30/user/month)** — not sold separately — with a shared 25-query/month cap across Analyst + Researcher.

## What it is

- **Reasoning agent** (not a generic LLM call) — uses chain-of-thought to progress through problems iteratively rather than answering in one pass
- **Data analysis focused** — paste or upload a CSV / Excel sheet / JSON, Analyst works through it like an analyst would: explore structure, ask clarifying questions, run transformations, surface findings
- **Live Python execution** — Analyst runs Python code in a sandboxed environment to do the heavy lifting (pandas, numpy, matplotlib). You can view the code it runs and check its work.
- **Inspectable reasoning** — Analyst shows the chain-of-thought and the code, so you can verify before using the output
- Built on a **reasoning-optimized model** — Microsoft rotates the underlying model over time and doesn't pin a specific name in customer-facing docs. Verify current routing on the Microsoft 365 Copilot service description if a customer asks.

## Cost model

- **Included in [[Microsoft 365 Copilot]]** — any M365 Copilot license gets Analyst automatically
- **Usage cap:** 25 combined queries per user per month across Analyst + Researcher
- **No separate SKU** as of 2026 — cannot be licensed without the underlying M365 Copilot $30 SKU

## How it differs from regular Copilot

| | Regular M365 Copilot | Analyst Agent |
|---|---|---|
| Answer style | Single-pass response | Iterative chain-of-thought |
| Data work | Light (summarize, reformat) | Deep — runs Python, builds charts, does statistical analysis |
| Code visibility | None | Shows the code it runs |
| Quota model | Unlimited (fair-use) | 25 queries / user / month (shared with Researcher) |
| Best for | Emails, drafts, summaries | Data science work, ad-hoc analysis |

## Where it surfaces

- **Microsoft 365 Copilot app** — Analyst is pre-pinned as a dedicated agent
- Web interface + mobile clients
- Not currently embedded inside Excel (that's Copilot in Excel — different thing)

## Use cases

- "I have this 50,000-row sales CSV. What are the patterns?" — Analyst explores, segments, surfaces trends
- "Correlate these two datasets and tell me if the relationship is statistically significant" — runs Python, reports with charts
- "Build me a cohort retention chart from this event log" — generates matplotlib output
- Ad-hoc "help me think through a data question" without spinning up a notebook

## Prerequisites

Analyst is **included in** [[Microsoft 365 Copilot]] — it isn't separately licensable, so M365 Copilot is the parent SKU, not a prerequisite (see `part-of` frontmatter). On top of that the operational requirements are:

- Data must be accessible to Copilot — either pasted into chat, attached, or via a connector that Copilot indexes
- Supported region for M365 Copilot

## VAR positioning

- **The "Copilot actually earns its $30" story.** General M365 Copilot has weak attach stickiness for skeptical customers; Researcher + Analyst are the two agents that genuinely change what a knowledge worker can do on a weekday — for analysts specifically, Analyst Agent alone justifies the M365 Copilot cost.
- **Watch the 25-query cap.** Power users (analysts, researchers) burn through this faster than knowledge workers. If a customer's use case is heavy data analysis, position realistically — Analyst is great for a few deep questions per week, not a replacement for a BI tool or Azure Databricks workload.
- **Not a replacement for [[Power BI]] or a data scientist.** Analyst is *analyst assist*, not a full analytics platform. It won't replace Power BI dashboards or scheduled ETL jobs. Pair the pitch carefully.
- **Governance question:** if Analyst runs Python on user-attached data, that data flows through Copilot's Enterprise Data Protection boundary. [[Microsoft Purview DSPM for AI]] logs the prompt/data flow. [[Microsoft Agent 365]] governs agent usage at the tenant level. Security-sensitive customers will ask — have the answer ready.

## Related

- **[[Researcher Agent]]** — sibling reasoning agent, focused on multi-step research (not data analysis). Shares the 25-query/month cap.
- **[[Microsoft Agent 365]]** — tenant-level agent governance. Analyst Agent activity rolls up here.

(Analyst's parent product is [[Microsoft 365 Copilot]] — see the `part-of` and `prerequisites` frontmatter fields. Kept out of this section to avoid triple-edge in the graph.)

## External links

- [Get started with Analyst (Microsoft Support)](https://support.microsoft.com/en-us/topic/get-started-with-analyst-in-microsoft-365-copilot-ff505b9c-a06c-4be9-b855-69d89b1d25d2)
- [Researcher and Analyst GA announcement (Microsoft 365 Blog, June 2025)](https://www.microsoft.com/en-us/microsoft-365/blog/2025/06/02/researcher-and-analyst-are-now-generally-available-in-microsoft-365-copilot/)
