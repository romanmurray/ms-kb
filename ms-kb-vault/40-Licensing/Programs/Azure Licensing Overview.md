---
type: license
suite: Azure
sku-family: Azure Consumption
aliases: [Azure Licensing, Azure Pricing]
related:
  - "[[Microsoft Customer Agreement]]"
  - "[[Volume Licensing]]"
  - "[[Software Assurance]]"
  - "[[Azure Hybrid Benefit]]"
  - "[[Azure Reservations]]"
  - "[[Azure Savings Plan for Compute]]"
tags: [license, azure, consumption]
url: https://learn.microsoft.com/en-us/azure/cost-management-billing/
---

# Azure Licensing Overview

> Azure is **consumption-based, not per-user**. Customers buy through one of four contract vehicles ([[Microsoft Customer Agreement|MCA-E]] / [[Microsoft Customer Agreement|MCA via CSP]] / [[Microsoft Customer Agreement|MCA Online]] / legacy EA) and combine three discount levers ([[Azure Reservations|Reservations]], [[Azure Savings Plan for Compute|Savings Plan]], [[Azure Hybrid Benefit|AHB]]) on top of consumption meter pricing. The agreement governs *who invoices and at what discount*; the levers cut the per-meter cost.

## Buying channels (2026)

- **[[Microsoft Customer Agreement|MCA-E (Microsoft Customer Agreement – Enterprise)]]** — Microsoft-direct, negotiated-discount variant. Microsoft is seller of record. The dominant path for new enterprise Azure customers replacing EA. Typical fit: >$1M/year Azure spend, in-house FinOps capability.
- **[[Microsoft Customer Agreement|MCA via CSP]]** — Cloud Solution Provider partner is seller of record. Partner sets pricing, invoices, owns tier-1 support, retains margin. Bundled with partner-delivered managed services.
- **[[Microsoft Customer Agreement|MCA Online (Web Direct / Pay-as-you-go)]]** — self-serve via the Azure portal. List price, no negotiation. Credit card or invoice. Fit for small orgs, ISVs, startups, dev/test.
- **Enterprise Agreement (EA, legacy)** — 3-year term with annual true-ups. Server and Cloud Enrollment (SCE) was the on-prem-with-SA + Azure consumption commit shape. Microsoft has restricted new EA sign-ups since 2023; renewals are migrating to MCA-E. See [[Volume Licensing#Enterprise Agreement (EA, sunsetting)|Volume Licensing — EA]].

## Cost optimization levers

All three levers compose — apply Reservations or Savings Plan to compute, layer AHB on top of covered Windows Server / SQL Server VMs, and the discounts stack.

- **[[Azure Reservations]]** — pre-purchase 1- or 3-year capacity for VMs, Cosmos DB, SQL Database, App Service, Storage, etc. Typical savings 30–72% vs pay-as-you-go.
- **[[Azure Savings Plan for Compute]]** — commit to a fixed hourly compute spend for 1 or 3 years. More flexible than Reservations (works across regions and VM families); typical savings up to ~65%.
- **[[Azure Hybrid Benefit]]** — apply existing [[Windows Server]] / [[SQL Server]] **licenses with active [[Software Assurance|SA]]** (or qualifying subscription license) to Azure VMs and managed services. Pay the Linux compute rate on Windows VMs; bring SQL Server license benefit at varying levels. **AHB applies to server licenses, not CALs.** Microsoft consolidated MCA Subscription Product Terms April 1, 2026 to grant subscription customers AHB rights equivalent to SA-covered perpetual customers.
- **Azure Spot VMs** — bid on unused Azure capacity for up to ~90% savings; workloads can be evicted with short notice. Right for fault-tolerant batch / dev / CI workloads, wrong for production-critical workloads.
- **Dev/Test pricing** — discounted Azure rates for non-production workloads, gated by an active [[Visual Studio]] subscription on the user account. No Windows licensing fee on dev/test VMs.

## How agreement and lever interact

The discount levers are **agreement-agnostic at the technical level** — Reservations, Savings Plan, and AHB apply to consumption regardless of whether it bills through MCA-E, CSP, EA, or MCA Online. The agreement affects *who earns margin and how flexibly the customer can negotiate*, not *whether the discount applies*.

- **CSP** earns partner margin on Reservation resale; thinner on Savings Plan. AHB savings flow to the customer regardless.
- **MCA-E** passes Microsoft's published Reservation / Savings Plan discounts through directly; customer-direct negotiation also adjusts the consumption meter rate.
- **MCA Online** — list price; no negotiation. Reservations and Savings Plan still purchasable at standard published rates.
- **EA** — Reservations and Savings Plan purchasable under EA; SCE Azure consumption commits set spend floor.

## VAR positioning

- **CSP gives partners** billing relationship + ability to overlay services + tier-1 support attach. Partner margin built into the rate.
- **MCA-E is direct** but partner-of-record can still attach for services delivery without resale margin (the "MCA-E + partner services" hybrid pattern is increasingly common for enterprises wanting Microsoft-direct billing with partner-delivered FinOps / managed services).
- **FinOps practice is the highest-value managed service overlay on top of Azure** — most customers under-utilize Reservations / Savings Plan / AHB; ongoing FinOps tuning typically delivers 15–30% net Azure savings on top of the agreement-level discount.
- **Audit AHB eligibility before quoting Azure migration.** OEM-licensed [[Windows Server]] / [[SQL Server]] doesn't qualify for AHB. Customers planning lift-and-shift to Azure VMs need to budget for re-licensing under [[Volume Licensing|volume licensing]] with [[Software Assurance|SA]] (or migrate to a qualifying subscription license) before the migration starts. Common late-stage migration surprise — flag early.

## Related

- [[Microsoft Customer Agreement]] — the modern contract vehicle (MCA-E / MCA via CSP / MCA Online)
- [[Volume Licensing]] — umbrella program family (MCA, EA, MPSA, Open Value, OEM, CSP)
- [[Software Assurance]] — perpetual-license benefits including AHB eligibility
- [[Azure Landing Zones]] — architecture / governance baseline
- [[Azure Migrate]] — workload assessment and migration tooling

## External links

- [Azure pricing](https://azure.microsoft.com/en-us/pricing/)
- [Azure pricing calculator](https://azure.microsoft.com/en-us/pricing/calculator/)
- [Cost Management docs](https://learn.microsoft.com/en-us/azure/cost-management-billing/)
- [Azure Hybrid Benefit (Microsoft)](https://azure.microsoft.com/en-us/pricing/hybrid-benefit/)
- [Reservations vs Savings Plan (Microsoft)](https://learn.microsoft.com/en-us/azure/cost-management-billing/savings-plan/reservation-vs-savings-plan)
