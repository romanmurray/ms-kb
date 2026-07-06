---
type: suite
suite: Azure
aliases: [Azure]
includes-licenses: []
tags: [suite, azure]
url: https://azure.microsoft.com
---

# Microsoft Azure

> Microsoft's hyperscale public cloud — IaaS, PaaS, and AI/data services.

## What it bundles together

Compute, storage, networking, databases, AI, analytics, IoT, hybrid ([[Azure Local]]), and a massive catalog of managed services. Unlike M365 or D365, Azure is **not sold as per-user SKUs** — it's consumption-priced infrastructure with hundreds of individually metered services.

## Map of content

See [[Azure MOC]] for the full product list.

## Licensing model

**Consumption-based**, not per-seat. There are no "Azure licenses" in the per-user-SKU sense. Customers commit and discount via:

- [[Azure Reservations]] — 1 or 3 year capacity commits
- [[Azure Savings Plan for Compute]] — flexible compute commitment
- [[Azure Hybrid Benefit]] — BYO Windows Server / SQL Server licenses for VM and database price reductions
- [[Microsoft Customer Agreement]] / EA volume tiers — contract-level discounts

## Key things VARs sell

- Migration ([[Azure Migrate]] assessments)
- Landing zones ([[Azure Landing Zones]] / Cloud Adoption Framework)
- AI workloads ([[Azure OpenAI Service]] / [[Azure AI Foundry]])
- Data platform ([[Microsoft Fabric]])

## Identity overlap

Azure shares [[Microsoft Entra ID]] with M365 — the same tenant. Customers running both don't have two identity systems; they have one.

## External links

- [Azure pricing calculator](https://azure.microsoft.com/en-us/pricing/calculator/)
- [Azure architecture center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure docs root](https://learn.microsoft.com/en-us/azure/)
