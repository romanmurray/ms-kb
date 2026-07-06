---
type: feature
category: ai
in-skus: [M365-E7]
aliases: [AI agent governance, agent governance plane]
provided-by:
  - "[[Microsoft Agent 365]]"
  - "[[Microsoft Entra Agent ID]]"
  - "[[Microsoft Defender for AI]]"
  - "[[Microsoft Purview DSPM for AI]]"
included-in:
  - "[[Microsoft Agent 365]]"
  - "[[Microsoft 365 E7]]"
related-features:
  - "[[Conditional Access]]"
  - "[[Sensitivity Labels]]"
  - "[[Data Loss Prevention]]"
tags: [feature, ai, agents, governance, identity, security, compliance]
url: https://www.microsoft.com/en-us/microsoft-agent-365
---

# Agent governance

> Three-plane control fabric for AI agents — identity, security, and data — applied uniformly to Copilot Studio agents, Foundry agents, and certified third-party agents (Adobe, ServiceNow, Workday, Glean, LangChain, CrewAI). The platform is **[[Microsoft Agent 365]]** (GA'd 2026-05-01); the planes are existing Microsoft surfaces wired together as the agent-population grows from per-user Copilot to fleet scale.

## Provided by

- [[Microsoft Agent 365]] — the umbrella platform; lights up the three planes against any agent registered in the tenant. **GA'd 2026-05-01.**
- [[Microsoft Entra Agent ID]] — identity plane; managed identity per agent, lifecycle, role assignments, Conditional Access applicability. **GA'd 2026-05-01.**
- [[Microsoft Defender for AI]] — security plane; runtime posture, jailbreak/prompt-injection detection, anomalous-tool-call alerts. **GA.**
- [[Microsoft Purview DSPM for AI]] — data plane; agent data-exposure mapping, Sensitivity Labels honored on agent-accessed content, prompt/response auditing. **GA.**

## Related features

- [[Conditional Access]] — once agents have Entra Agent IDs, CA policies can gate agent sign-ins like any other principal.
- [[Sensitivity Labels]] — agents inherit label-based access decisions on the data they touch.
- [[Data Loss Prevention]] — DLP rules apply to agent prompts and outputs through Purview.

## Included in licenses

- 🎫 [[Microsoft Agent 365]] — the dedicated standalone add-on; the per-user path to the full three-plane fabric. See the license note for current pricing and channel availability.
- 🎫 [[Microsoft 365 E7]] — bundles Agent 365 alongside Microsoft 365 E5, M365 Copilot, and Entra Suite.

## External links

- [Microsoft Agent 365](https://www.microsoft.com/en-us/microsoft-agent-365)
- [Microsoft Entra Agent ID docs](https://learn.microsoft.com/en-us/entra/identity/agent-id/)
- [Microsoft Defender for AI docs](https://learn.microsoft.com/en-us/defender-for-cloud/ai-threat-protection)
- [Microsoft Purview DSPM for AI docs](https://learn.microsoft.com/en-us/purview/dspm-for-ai)
