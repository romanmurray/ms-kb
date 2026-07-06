---
type: architecture
deployment-model: [cloud]
aliases: [AI Agent Governance]
uses-products:
  - "[[Microsoft Agent 365]]"
  - "[[Microsoft Entra Agent ID]]"
  - "[[Microsoft Defender for AI]]"
  - "[[Microsoft Purview DSPM for AI]]"
  - "[[Copilot Studio]]"
  - "[[Azure AI Foundry]]"
suggested-licenses:
  - "[[Microsoft Agent 365]]"
  - "[[Microsoft 365 E7]]"
tags: [architecture, ai, agents, governance]
url: https://www.microsoft.com/en-us/microsoft-agent-365
---

# Agent Governance with Agent 365

> Apply enterprise identity, security, compliance posture to the rapidly growing fleet of AI agents.

## Three control planes

- **Identity:** [[Entra Agent ID]] gives every agent a managed identity, lifecycle, role assignments
- **Security:** [[Microsoft Defender for AI]] — agent posture, runtime protection, jailbreak/prompt-injection detection
- **Compliance/Data:** [[Microsoft Purview DSPM for AI|DSPM for AI]] — agent data exposure mapping, [[Sensitivity Labels]] respected

## In scope

- Agents from [[Copilot Studio]]
- Agents from [[Azure AI Foundry]] (Agent Service)
- 3rd-party agents: Adobe, ServiceNow, Workday, Glean, LangChain, CrewAI

## Suggested licensing

- 🎫 [[Microsoft Agent 365]] ($15/u/mo)
- 🎫 Or [[Microsoft 365 E7]] (bundles Agent 365 + Copilot + Entra Suite)

## External links

- [Microsoft Agent 365](https://www.microsoft.com/en-us/microsoft-agent-365)
- [Agent 365 docs](https://learn.microsoft.com/en-us/microsoft-agent-365/)
