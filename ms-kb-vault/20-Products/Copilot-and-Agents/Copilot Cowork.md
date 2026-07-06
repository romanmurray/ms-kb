---
type: product
suite: Copilot
category: ai
status: ga
pillars: [Copilot]
deployment-model: [cloud]
in-skus: [M365-E7]
aliases: [Cowork]
prerequisites:
  - "[[Microsoft 365 Copilot]]"
  - "[[Anthropic Claude]]"
tags: [product, copilot, ai, agents]
url: https://learn.microsoft.com/en-us/microsoft-365/copilot/cowork/
---

# Copilot Cowork

> **Long-running, multi-step agentic work inside [[Microsoft 365 Copilot]]**, developed in close collaboration with Anthropic and using Anthropic models as a subprocessor. Carries out tasks across Outlook, Teams, Word, Excel, PowerPoint, OneDrive, and SharePoint with explicit user approval before taking any consequential action. **GA since June 16, 2026** — requires a [[Microsoft 365 Copilot]] license plus usage-based billing via Copilot Credits.

## Status

**Generally available since June 16, 2026** (previously a research preview in Microsoft 365 Copilot's Frontier program from April 2026). At GA, Cowork is licensed as: a [[Microsoft 365 Copilot]] User Subscription License on the assigned user **plus usage-based billing with Copilot Credits** (pay-as-you-go from $0.01 per credit; commitment pricing available — task complexity drives credit consumption). It is still **not a licensed inclusion in [[Microsoft 365 E7]]** — the credits meter runs regardless of suite.

## What it does

Cowork performs multi-step work across the user's Microsoft 365 environment with approval-gated actions:

- **Email + Teams**: drafts, sends, posts, replies, manages inbox folders
- **Documents**: creates Word docs, Excel spreadsheets, PowerPoint decks, PDFs from scratch; edits existing files; reorganizes OneDrive/SharePoint folders
- **Calendar + meetings**: schedules, declines (with auto-message to organizer), pre-meeting briefings, daily briefings
- **Research + search**: enterprise search across the user's work content; deep-research synthesis from multiple sources
- **Automation**: scheduled prompts that recur on a cadence

## Built-in skills (13)

Word, Excel, PowerPoint, PDF, Email, Scheduling, Calendar Management, Meetings, Daily Briefing, Enterprise Search, Communications, Deep Research, Adaptive Cards.

Users can also create up to **50 custom skills** by placing `SKILL.md` files in `OneDrive/Documents/Cowork/skills/` (one subfolder per skill) or by asking Cowork to author a skill in natural language.

## How it differs from Anthropic's Claude Cowork

| | Claude Cowork (Anthropic) | Microsoft Copilot Cowork |
|---|---|---|
| Where it runs | Locally on user's device | In the cloud inside the customer's M365 tenant |
| Data boundary | Anthropic's | Microsoft 365 Enterprise Data Protection |
| Identity / permissions | Anthropic account | Microsoft Entra account; respects M365 file/Graph permissions |
| Skills surface | Claude desktop | M365 surfaces (Outlook, Teams, OneDrive, SharePoint) |

The two products share an underlying agentic technology, but the productized integrations diverge.

## Surfaces in

- Browser at [m365.cloud.microsoft](https://m365.cloud.microsoft)
- **Microsoft 365 Copilot desktop app** for Windows and Mac
- **Outlook and Teams** (entry points to Cowork)
- **Mobile**: not yet available

## Prerequisites

- A [[Microsoft 365 Copilot]] license on the assigned user
- **Copilot Credits** usage billing enabled in the tenant (pay-as-you-go or commitment) — Cowork tasks consume credits by complexity
- **Anthropic enabled in tenant** (subprocessor consent toggle) — Cowork uses Anthropic models. See [[Anthropic Claude]] for the subprocessor governance flow.
- Tenant in an **Anthropic-supported region** — Cowork is not available in regions where Anthropic doesn't operate (no exception for Cowork specifically)

## VAR positioning

- **GA now, but usage-billed — not an E7 inclusion.** A common misread of the March 2026 Frontier Suite announcement is "Cowork is in M365 E7" — it isn't. Cowork rides on the M365 Copilot license plus a Copilot Credits meter (GA June 16, 2026). Quote the credits line explicitly: Microsoft publishes a [Cowork cost estimator](https://aka.ms/CustomerCoworkEstimator) for sizing.
- **The Anthropic-subprocessor toggle is a live procurement gate.** Customers who haven't enabled Anthropic as a subprocessor will see Cowork blocked — see the [[Anthropic Claude]] memory for current consent flow (one-toggle in non-EU; two-toggle EU/EFTA/UK; unavailable in GCC).
- **Approval-gated UX is the security pitch.** Every consequential action (send email, post to Teams, schedule meeting) prompts the user before execution, with risk indicators on medium/high actions. This is the answer to "what if it sends the wrong thing?" — it can't, by design.
- **250,000-character prompt window (April 2026 update)** plus 50 custom skills makes Cowork meaningfully more capable than the standard Copilot Chat single-turn experience for users with workflows that span apps and time.

## External links

- [Cowork overview (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoft-365/copilot/cowork/)
- [Get started with Cowork (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoft-365/copilot/cowork/get-started)
- [Cowork common questions (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoft-365/copilot/cowork/cowork-faq)
- [Frontier Suite announcement (Microsoft, March 2026)](https://blogs.microsoft.com/blog/2026/03/09/introducing-the-first-frontier-suite-built-on-intelligence-trust/)
