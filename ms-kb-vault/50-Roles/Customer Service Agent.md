---
type: role
aliases: [CSR, Support Agent]
typical-licenses:
  - "[[Dynamics 365 Customer Service]]"
  - "[[Dynamics 365 Contact Center]]"
  - "[[Microsoft 365 E3]]"
typical-products:
  - "[[Dynamics 365 Customer Service]]"
  - "[[Dynamics 365 Contact Center]]"
  - "[[Service in Microsoft 365 Copilot]]"
  - "[[Case Management Agent]]"
  - "[[Microsoft Teams]]"
  - "[[Microsoft 365 Copilot]]"
tags: [role, persona, service]
url: https://learn.microsoft.com/en-us/dynamics365/customer-service/
---

# Customer Service Agent

> Fields customer inquiries across voice, chat, email, and social. Works cases start-to-resolution against CRM; escalates tier-2+. Metric-driven (AHT, CSAT, FCR).

## Core needs

- Unified case queue across channels
- Instant access to customer history, contract, entitlement
- Guided resolution (knowledge articles, scripted flows)
- AI-assisted case summarization and response drafting
- Supervisor escalation + real-time coaching

## Typical license stack

- 🎫 [[Dynamics 365 Customer Service]] Enterprise (mid-market default) or Premium (bundles Contact Center + base Copilot Credit capacity)
- 🎫 [[Dynamics 365 Contact Center]] — only quoted separately when running CS Enterprise without the attach (or non-D365 CRM)
- 🎫 [[Microsoft 365 E3]] for base productivity (Outlook, Teams, Office)

## Key products

- [[Dynamics 365 Customer Service]] / [[Dynamics 365 Contact Center]]
- [[Service in Microsoft 365 Copilot]] — lights up when the CRM is third-party (Salesforce, ServiceNow, Zendesk) and the agent has an [[Microsoft 365 Copilot]] license; included at no additional cost as of Oct 2025. NOT additive to Contact Center (which has Copilot agent assist built in).
- [[Case Management Agent]] — autonomous triage; included in CS Premium's base Copilot Credit capacity
- [[Microsoft Teams]] — supervisor huddles, swarming

## Common gotchas

- Voice minutes on [[Dynamics 365 Contact Center]] are billed separately via Azure Communication Services — not bundled into the seat price. Existing SIP carriers preserve via Azure Direct Routing.
- [[Service in Microsoft 365 Copilot]] is the path for third-party contact-center + CRM stacks (delivered at no additional cost via the agent's [[Microsoft 365 Copilot]] license). If the customer buys [[Dynamics 365 Contact Center]], Copilot agent assist is already native — double-counting is a classic over-quote.
- CS Premium ($195) = CS Enterprise ($105) + Contact Center attach (~$90). Premium wins the default quote because it bundles base Copilot Credit capacity for four included agents; attach path only makes sense when the customer won't run those agents.
- The 40% channel promo on CS Premium + Contact Center SKUs runs Oct 1 2025 – Jun 30 2026 (CSP/EA only).

## Typical industries

- [[Retail]], [[Financial Services]], telecom, [[Healthcare]], utilities — anywhere case volume + omnichannel routing are core

## External links

- [Dynamics 365 Customer Service docs](https://learn.microsoft.com/en-us/dynamics365/customer-service/)
- [Dynamics 365 Customer Service pricing](https://www.microsoft.com/en-us/dynamics-365/products/customer-service-pricing)
- [Service in Microsoft 365 Copilot overview](https://www.microsoft.com/en-us/ai/microsoft-copilot-for-service)
