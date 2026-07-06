---
type: moc
tags: [moc, architecture]
---

# Architectures MOC

Parent: [[🏠 Home]]

> Common solution patterns to anchor customer conversations. Each architecture note describes the deployment shape, the components involved, suggested licensing, and the VAR positioning angle.

## Foundational

The identity-and-trust patterns every other architecture leans on. Land here first when scoping any Microsoft 365 or Azure engagement.

- [[Zero Trust Reference Architecture]] — Microsoft's pillar model (identity, devices, apps, data, network, infrastructure). The default security posture customers ask for by name.
- [[Hybrid Identity with Entra Connect]] — sync from on-prem AD into Entra ID. The bridge pattern for any customer not already cloud-only.

## Productivity & workplace

The patterns that shape how end users work day-to-day. These overlap heavily — a customer doing Modern Workplace usually also needs Teams Phone scoped.

- [[Modern Workplace Reference Architecture]] — the M365-anchored productivity stack (mail, files, collab, identity, endpoint, security baseline).
- [[Teams Phone Deployment Patterns]] — the four PSTN paths (Calling Plan, Operator Connect, Direct Routing, Teams Phone Mobile) and when each fits.

## AI & agents

The newer architectures, both still in flight. Pair them — Copilot readiness work feeds directly into Agent 365 governance.

- [[Copilot Readiness Pattern]] — the data-hygiene + permissions-audit motion that has to precede Copilot rollout.
- [[Agent Governance with Agent 365]] — identity, security, and observability for agents from Copilot Studio, Azure AI Foundry, and third parties (Adobe, ServiceNow, Workday, Glean, LangChain, CrewAI).

## Data platform

- [[Data Estate with Microsoft Fabric]] — the unified data platform (lakehouse, warehouse, real-time, Power BI) replacing per-product Synapse / Data Factory / Power BI Premium silos.

## Out of scope (intentionally)

- **Azure migration patterns** — Microsoft's [Cloud Adoption Framework (CAF)](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/) covers landing zones, migration scenarios, and the Well-Architected Framework. No separate vault note duplicates that material.
- **M365 security baseline** — [[Zero Trust Reference Architecture]] + [[Copilot Readiness Pattern]] together cover the Microsoft-recommended controls. A standalone "M365 Security Baseline" note would duplicate.

## Reference

- [Microsoft Cloud Adoption Framework](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)
- [Microsoft Zero Trust guidance](https://learn.microsoft.com/en-us/security/zero-trust/)
