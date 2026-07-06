---
type: license
suite: Power-Platform
sku-family: Add-On
billing: per-tenant-per-month
aliases: [Copilot Studio Message Capacity, Copilot Studio Message Pack]
related:
  - "[[Copilot Studio]]"
  - "[[Microsoft Power Platform]]"
tags: [license, power-platform, copilot, consumption]
url: https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management
---

# Copilot Studio Messages

> **Consumption-pack capacity for [[Copilot Studio]] agents** — message capacity is provisioned per environment to meter user/agent interactions. Distinct from [[Copilot Studio]] author seats; distinct from Microsoft Copilot Credits (the M365 Copilot consumption currency). Required for any production Copilot Studio agent.

> ⚠️ **Two separate consumption stories.** Copilot Studio runs on its own message-capacity model (this SKU). The broader Microsoft *Copilot Credits* model (introduced 2025 for Power Platform AI Builder retirement) is separate — it meters AI Builder model calls and other Power Platform AI surfaces, not Copilot Studio agent messages. Verify which one a customer needs.

## What it is

Tenant-purchased message capacity packs that are then *allocated to specific environments* by a Power Platform admin. Each user-to-agent interaction (and certain agent-to-system actions) consumes messages from the allocated capacity. Without allocated capacity, a deployed Copilot Studio agent stops responding to users.

**Channels:** CSP/NCE, MCA-E, EA, MOSA. Standard Microsoft commercial channels.
**Allocation model:** purchased at the tenant; a Power Platform Administrator allocates message capacity to specific environments where Copilot Studio agents are deployed.
**Cross-agreement notes:**
- Pre-built Microsoft solutions (e.g., Integration assistant for SAP solutions, Account assistant for SAP solutions) require Copilot Studio message capacity *or* a pay-as-you-go billing arrangement on the environment.
- PAYG alternative: tenants without packaged message capacity can opt into per-environment pay-as-you-go billing through an Azure subscription, paying for message consumption at metered rates.

## Talking points (VAR lens)

- **Environment-scoped, not user-scoped.** A common deployment trap: an admin buys message capacity but doesn't allocate it to the production environment, leaving the agent silent. Always confirm allocation, not just purchase.
- **Pricing/sizing changes frequently.** Microsoft has revised the message-pack pricing several times since Copilot Studio (formerly Power Virtual Agents) launched. Verify current rates at quote time — don't quote from memory.
- **Distinct from author seat licensing.** [[Copilot Studio]] author seats are user licenses for people *building* agents. Message Capacity is consumption capacity for *running* agents. A customer who only buys author seats and skips message capacity has built agents that can't talk to users.
- **Separate from Microsoft Copilot Credits.** The Copilot Credits flow (Power Platform AI Builder, generative AI in Power Apps/Automate) is a *different* consumption model. Mixing them up in customer conversations leads to wrong attach motions.

## Related

- [[Copilot Studio]] — the product this capacity meters
- [[Microsoft Power Platform]] — the broader platform context

## External links

- [Copilot Studio message capacity requirements](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management)
- [Copilot Studio licensing overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-licensing)
- [Power Platform pay-as-you-go overview](https://learn.microsoft.com/en-us/power-platform/admin/pay-as-you-go-overview)
