---
type: feature
suite: Azure
category: cost-management
aliases: [RIs, Reserved Instances, Azure RI, Reserved Capacity]
part-of:
  - "[[Microsoft Azure]]"
tags: [feature, azure, cost, commercial-lever]
---

# Azure Reservations

> 1-year or 3-year SKU commit in exchange for up to ~72% off PAYG on compute, databases, storage capacity, and more. The oldest and deepest Azure discount instrument. Stacks with [[Azure Hybrid Benefit]] on Windows/SQL for combined savings up to ~80%. Applied BEFORE [[Azure Savings Plan for Compute]] at billing time.

## What it is

Azure Reservations are 1-year or 3-year commitments to a **specific resource SKU in a specific region**. In exchange, Microsoft discounts the hourly rate by up to ~72% vs pay-as-you-go (PAYG). Purchased per-SKU, per-region, per-term; billed upfront or monthly (same total cost, no interest).

Reservations are the highest-discount Azure lever — but also the least flexible. If a workload moves to a different region or switches SKU family, the reservation can strand. Reservations are the right instrument when the workload is known, stable, and locked to a specific shape.

## What Reservations cover

Reservations exist for a wider catalog than [[Azure Savings Plan for Compute]]. Coverage is always **the base meter only** — other charges on the same resource bill separately.

- **Compute (VMs + Dedicated Host)** — compute hours. Does NOT cover Windows or RHEL/SUSE licenses (use [[Azure Hybrid Benefit]] for Windows/SQL), networking, or managed disks.
- **Azure SQL Database / SQL Managed Instance** — compute (vCores / DTUs) only. Licensing, storage, and I/O billed separately.
- **Azure Cosmos DB** — provisioned throughput (RU/s). Storage and networking billed separately.
- **Blob Storage / Data Lake Storage Gen2** — storage capacity (reserved capacity TB-month). Bandwidth and transactions billed separately.
- **Azure Files** — storage capacity across premium / hot / cool / transaction-optimized tiers. Hot/cool exclude bandwidth and transactions.
- **App Service** — Premium v3 and Isolated v2 only. Standard, Basic, PremiumV2, and the newer PremiumV4 / Isolated v3 are not reservable today (verify when Microsoft publishes new SKUs); App Service Environment stamp fee is separately reservable.
- **Databases for MySQL / PostgreSQL / MariaDB** — compute only.
- **Other meters with reserved pricing** — Azure Databricks DBUs, Synapse dedicated SQL pools, Azure Cache for Redis, Azure NetApp Files capacity pools, Azure VMware Solution nodes.

> Not reservable: most consumption-based PaaS (Functions consumption plan, Logic Apps, Event Grid), raw egress/bandwidth, per-transaction meters, and anything without a predictable units-per-hour shape. Those are either full PAYG or, for VM/container compute, candidates for [[Azure Savings Plan for Compute]].

## Pricing mechanics

- **Terms** — 1-year (typical 30-40% off PAYG) or 3-year (typical 50-72% off PAYG). Exact discount varies by SKU family and region.
- **Billing** — upfront (single invoice) or monthly (same total cost, no financing charge). No difference in total spend; monthly helps with cash flow and expense recognition.
- **Scope** — *shared* (discount auto-applies across any subscription in the billing scope) or *single-subscription* / *single-resource-group* (narrower, useful for chargeback).
- **Instance-size flexibility** — most VM reservations apply proportionally across sizes in the same family and region (e.g., a D4s_v5 reservation covers two D2s_v5 hours). Enable explicitly when purchasing.
- **Exchange & refund** — Microsoft permits self-service exchanges (swap SKU/region/term, within certain rules) and refunds capped at **$50,000 USD per 12-month rolling window** across all reservations under the agreement scope. Rules change periodically; confirm current exchange/refund policy before committing a customer to a large purchase.

## When to use Reservations (VAR lens)

- **Predictable 24×7 workloads** — production VMs, baseline database tiers, storage floors that won't shrink. Rough break-even: ~65-70% utilization over the term.
- **Workloads locked to a region or SKU** — data-residency constraints, specific GPU SKUs (H100/H200 where supply is locked), storage whose tier is dictated by access pattern.
- **Non-compute discountable services** — Reservations are the only lever for databases (SQL/Cosmos/MySQL/PostgreSQL), storage capacity, App Service Premium V3/Isolated, Databricks DBUs. [[Azure Savings Plan for Compute]] can't touch these.
- **Windows/SQL workloads with Software Assurance** — stack Reservation + [[Azure Hybrid Benefit]] for the deepest discount in Azure (~80% combined on eligible Windows Server / SQL Server VMs).

## How Reservations interact with other levers

**Order of discount application at billing time:** Reservation → Savings Plan → Hybrid Benefit → PAYG remainder.

- **Reservations + [[Azure Hybrid Benefit]]** — stackable and additive on Windows Server and SQL Server. Reservation covers compute hours; Hybrid Benefit waives the Windows/SQL license charge. Combined savings reach ~80% on eligible workloads — the strongest discount stack in Azure.
- **Reservations + [[Azure Savings Plan for Compute]]** — not double-applied to the same hour. Reservation wins first; Savings Plan then covers compute usage that *isn't* under a Reservation (e.g., overflow, new SKUs, workloads that moved). Useful as a safety net beneath a Reservation portfolio.
- **Reservations + [[Microsoft Customer Agreement]] / EA / CSP** — purchasable through any billing relationship. CSP partners can transact, manage, and earn margin on Reservations on the customer's behalf.

## Common mistakes (VAR lens)

- **Reserving below the threshold where it's worth the admin overhead** — rough heuristic: under ~$50k/year Azure spend, Reservation management (right-scoping, exchange tracking, utilization reviews, renewal cadence) typically costs more in advisory time than the savings return. Steer these customers to [[Azure Savings Plan for Compute]] first (simpler, lower stranding risk); revisit Reservations when spend stabilizes and databases/storage become a material line item.
- **Over-reserving 3-year on 30 days of data** — Azure Advisor's reservation recommendations use ~30 days of history and undercount seasonality and roadmap changes. For 3-year commits, require ≥12 months of stable utilization plus a locked workload plan. 1-year is the VAR-safe default when either is missing.
- **Assuming instance-size flexibility survives a VM generation change** — flexibility floats within a family *and* series (e.g., `D*s_v5` in one region). A `D4s_v5` reservation does NOT cover `D4s_v6`, `D4as_v5`, or the same SKU in a different region. Microsoft ships a new VM generation every ~18-24 months; 3-year reservations bought on the current generation will partially strand when the customer migrates. Budget 1-2 mid-term exchanges per 3-year reservation, or default to 1-year on the newest generation.
- **Wrong scope choice** — buying *single-subscription* when the workload may move strands the reservation; buying *shared* when finance needs per-subscription chargeback obscures attribution. Default to *shared* unless chargeback requires otherwise.
- **Misreading the CSP vs EA channel dynamics** — Reservations carry partner margin through CSP and do not through direct EA or MCA-E. In CSP deals, reservation recommendations are a margin lever for the partner *and* a savings lever for the customer — these aren't opposed, but the partner has an incentive to maximize reserved footprint that the customer should understand. In EA-direct, reservation advisory is pure services revenue; the partner's incentive is aligned to right-sizing, not scaling up commits.
- **Forgetting the uncovered charges** — a reserved VM still pays full price for managed disks, egress, load balancers, and any Windows/SQL license not covered by [[Azure Hybrid Benefit]]. A 60%-off compute hour can be wiped out by unmanaged egress. Always size the savings against *total* resource cost, not just compute.
- **Not reviewing before renewal** — Reservations auto-renew if configured to. Confirm utilization and SKU relevance in the last 60-90 days before the term ends, not after. Set a calendar reminder at purchase time.

## External links

- [Microsoft Learn — What are Azure Reservations?](https://learn.microsoft.com/en-us/azure/cost-management-billing/reservations/save-compute-costs-reservations)
- [Microsoft Learn — Decide between a savings plan and a reservation](https://learn.microsoft.com/en-us/azure/cost-management-billing/savings-plan/decide-between-savings-plan-reservation)
- [Azure Reservations pricing offer page](https://azure.microsoft.com/en-us/pricing/offers/reservations)
- [How reservation discounts are applied](https://learn.microsoft.com/en-us/azure/cost-management-billing/reservations/reservation-discount-application)
