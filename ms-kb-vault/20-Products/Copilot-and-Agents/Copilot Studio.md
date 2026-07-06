---
type: product
suite: Power-Platform
category: ai
pillars: [Copilot]
deployment-model: [cloud]
in-skus: [M365-Copilot]
aliases: [Power Virtual Agents, PVA]
related:
  - "[[Microsoft Agent 365]]"
tags: [product, power-platform, ai, agents]
url: https://learn.microsoft.com/en-us/microsoft-copilot-studio/
---

# Copilot Studio

> Low-code agent builder. Build chatbots/agents that work in Teams, websites, Copilot Chat, M365 apps. Bidirectional [[Model Context Protocol|MCP]] support GA May 2025: register external MCP servers via onboarding wizard, *and* expose Copilot Studio agents as MCP servers to other clients (Claude Code, GitHub Copilot CLI, other agent frameworks).

## Pricing

The billing unit shifted from "messages" to **Copilot Credits** (renamed at Ignite 2024). Pack size and price held steady through the rename.

- **$200/pack/month for 25,000 Copilot Credits** (tenant-pooled). "Save up to 20% with up-front purchase of Copilot Credit Commit Units" for prepaid commitments.
- **Pay-as-you-go** via an Azure subscription billing plan (no upfront commitment; overage past prepaid capacity routes here).
- **Copilot Credit rates per agent feature:** classic answer = 1 credit · generative answer = 2 credits · agent action = 5 credits · tenant graph grounding = 10 credits · agent flow per 100 actions = 13 credits · text-and-generative-AI tools (basic / standard / premium per 10 responses) = 1 / 15 / 100 credits · content processing per page = 8 credits.
- **Microsoft 365 Copilot-licensed users**: employee-facing (B2E) agent usage is **included in the M365 Copilot USL up to fair-usage limits** — does not draw from Copilot Credit packs.
- **Overage enforcement:** at **125%** of prepaid capacity, custom agents are disabled; agent flow runs are blocked at 100%. Pay-as-you-go-billed environments are exempt.

## Builds agents that integrate with
- [[Microsoft 365 Copilot Chat]] / [[Microsoft 365 Copilot]] (extensibility)
- [[Microsoft Teams]]
- Web channels (custom website embed, Direct Line, etc.)
- [[Microsoft Dataverse]]
- Premium [[Power Platform Connectors]] catalog (standard connectors in the Copilot Studio for Teams plan; premium connectors in the standalone subscription)

## Governance
- Agents built here are visible in [[Microsoft Agent 365]] registry

## External links
- [Copilot Studio docs](https://learn.microsoft.com/en-us/microsoft-copilot-studio/)
- [Copilot Studio licensing](https://www.microsoft.com/en-us/microsoft-copilot/microsoft-copilot-studio)
