---
type: license
suite: M365
sku-family: Agent
price-usd: 15.00
billing: per-user-per-month
seat-cap: unlimited
aliases: [Agent 365 license]
step-up:
  - "[[Microsoft 365 E7]]"
best-for-roles:
  - "[[IT Administrator]]"
  - "[[Security Analyst]]"
includes-products:
  - "[[Microsoft Entra Agent ID]]"
  - "[[Microsoft Defender for AI]]"
  - "[[Microsoft Purview DSPM for AI]]"
tags: [license, addon, ai, agents, governance]
url: https://www.microsoft.com/en-us/microsoft-agent-365
---

# Microsoft Agent 365 (license)

> $15/user/month control plane for AI agents — identity, security, governance. NOT an agent builder. GA'd May 1, 2026.

**Price:** $15.00 /user/month standalone (per Ignite 2025 announcement and Microsoft pricing references — Microsoft's Agent 365 product page directs to "Contact Sales" for confirmation). Bundled inside [[Microsoft 365 E7]] (Frontier Suite) at $99/u/mo all-in.
**Status:** **GA** (in market since 2026-05-01). **Not in the April 13, 2026 Product Terms publish** — re-verify against the next Product Terms refresh post-2026-05-01. Channels per Microsoft's enterprise sales motion: CSP/NCE, EA (+EAS, SCE), MCA-E, EES (academic).
**Cross-agreement notes:** No Availability / Use Rights tables in the April 13, 2026 Product Terms (pre-dates GA). Microsoft positions Agent 365 as available "as part of qualifying Microsoft 365 plans or as a standalone plan" — confirm prerequisite SKU framing against the next Product Terms refresh. **Bundled-in detection:** Agent 365 is a headline component of [[Microsoft 365 E7]] (Frontier Suite) — E7 customers receive Agent 365 entitlement transitively.

## VAR positioning

- Sell as "the seatbelt for the agent fleet." Tie to upcoming EU AI Act compliance.
- Critical for customers building or buying agents from multiple vendors — Agent 365 is the unified control plane.
- Pairs with [[Microsoft 365 Copilot]] license for governed Copilot Studio agents.

## Step-up paths

- ⬆ Included in [[Microsoft 365 E7]]

## Bundled in

- ✅ [[Microsoft 365 E7]] (Frontier Suite)

## Includes (products)

- [[Microsoft Entra Agent ID]] — every agent gets a managed identity. **Status: GA** (in market since 2026-05-01).
- [[Microsoft Defender for AI]] — agent posture, runtime protection (Defender XDR's "security for AI agents" capability set integrating with Agent 365's Agent Tooling Gateway to evaluate tool invocations before execution). **Status: GA with preview components** — the underlying Defender for Cloud AI threat protection is GA, but the AI agent inventory + AI agent detection/protection surfaces in Defender XDR are preview as of April 2026.
- [[Microsoft Purview DSPM for AI]] — agent data exposure mapping. **Status: GA** (DSPM for AI classic is GA; Purview's new DSPM experience for AI began rolling to worldwide GA in early April 2026, completing by early May 2026 — overlaps with Agent 365 GA).

## Includes (key features)

- Agent lifecycle in Microsoft Entra ID
- Conditional Access for agents
- Agent observability and audit
- Works with agents from Copilot Studio, Azure AI Foundry, plus 3rd-party (Adobe, ServiceNow, Workday, Glean, LangChain, CrewAI)

## Best for

- Roles: [[IT Administrator]], [[Security Analyst]]
- Industries: regulated; any enterprise rolling out agentic AI at scale

## External links

- [Agent 365 product page](https://www.microsoft.com/en-us/microsoft-agent-365)
