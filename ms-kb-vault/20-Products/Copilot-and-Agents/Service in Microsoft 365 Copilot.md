---
type: product
suite: Copilot
category: ai
pillars: [Copilot]
deployment-model: [cloud]
aliases: [Copilot for Service, Microsoft 365 Copilot for Service, M365 Copilot for Service, Service agent]
best-for-roles:
  - "[[Customer Service Agent]]"
part-of:
  - "[[Microsoft 365 Copilot]]"
prerequisites:
  - "[[Microsoft 365 Copilot]]"
tags: [product, copilot, service, role-based]
url: https://www.microsoft.com/en-us/microsoft-365/business/microsoft-365-copilot-for-service
---

# Service in Microsoft 365 Copilot

> **Role-scoped customer-service capability inside [[Microsoft 365 Copilot]].** Surfaces case history, KB articles, and customer context from Salesforce Service Cloud, ServiceNow, Zendesk, or [[Dynamics 365 Customer Service]] — inside Outlook, Teams, and Edge. As of October 2025 this is INCLUDED in M365 Copilot at no additional cost — it is no longer a standalone SKU.

## Licensing

- **Included in [[Microsoft 365 Copilot]]** at no additional cost (October 2025 onward)
- Previously sold as "Microsoft 365 Copilot for Service" — $50/user/month standalone or $20/user/month add-on to M365 Copilot. **Those SKUs are retired.**
- A CRM / case-management license is still required — see "CRM compatibility"

## Rename history

- **Copilot for Service**
- → **Microsoft 365 Copilot for Service**
- → **Service in Microsoft 365 Copilot**
- → **Service agent** (current — Microsoft has applied the same "agent" rename pattern as [[Sales in Microsoft 365 Copilot|Sales agent]] across the role-Copilot family; verify per-customer naming at quote time)

## What it does

- **Case summarization** — collapses long ticket threads into 3-bullet summaries with current state + next action
- **Customer context surface** — pulls entitlements, prior cases, purchase history from CRM into the agent's email/chat surface
- **KB article drafting** — turns resolved-case content into reusable knowledge articles
- **Agent assist in email/chat** — suggested replies, tone adjustment, next-best-action prompts
- **Cross-channel context** — an agent helping a customer via Teams chat sees the same case context that's in the CRM

## CRM compatibility

- **[[Dynamics 365 Customer Service]]** — deepest integration
- **Salesforce Service Cloud** — first-class connector
- **ServiceNow (ITSM / CSM)** — first-class connector
- **Zendesk** — first-class connector

## Surfaces in

- **[[Microsoft Outlook]]** — case context alongside customer emails
- **[[Microsoft Teams]]** — chat-based case handling with context sidebar
- **[[Microsoft Edge]]** — sidebar Copilot that reads the agent's active CRM page

## Prerequisites

- [[Microsoft 365 Copilot]] license on the assigned user
- A supported CRM / case-management license
- Connector license for the target CRM if the customer doesn't already license it through their CRM vendor

## VAR positioning

- **Bundled ≠ free.** The Copilot capability is now no-additional-cost inside [[Microsoft 365 Copilot]], but the customer still needs a case-management or CRM license — [[Dynamics 365 Customer Service]] (Professional / Enterprise / Premium) or a third-party equivalent (Salesforce Service Cloud, ServiceNow, Zendesk). **The VAR service motion is the case-management line, not a separate Copilot add-on line.**
- **Don't double-quote alongside [[Dynamics 365 Contact Center]].** Contact Center has native Copilot agent assist built in — don't layer a "Copilot for Service" line item on top. This was the classic over-quote trap and remains so.
- **"Ride the existing CRM investment" pitch is unchanged.** Customers heavily invested in Salesforce Service Cloud or ServiceNow often assume vendor-native AI (Agentforce, Now Assist) is the only path. Service in M365 Copilot wins when the customer's *agents live in Outlook and Teams* — it surfaces CRM context where the work actually happens rather than pulling agents into another tab.
- **Legacy quotes:** any proposal or renewal still showing "Copilot for Service $50/user/month" or "$20 add-on" needs re-paper. Customers should NOT be paying a standalone line item for this anymore.
- **Pre-quoting question:** "Where do your agents do 80% of their work — in the CRM UI, in Outlook, or in Teams?" If CRM-native, push vendor Copilot or D365 CS Copilot. If Outlook/Teams-heavy, the bundled Service capability wins.

## External links

- [Microsoft 365 Copilot Enterprise pricing](https://www.microsoft.com/en-us/microsoft-365-copilot/pricing/enterprise) — explicitly lists Sales, Service, and Finance agents as included in the $30 tier
- The standalone `business/microsoft-365-copilot-for-service` marketing URL has been retired — Service capability is now folded into the M365 Copilot agent surface
