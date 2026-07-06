---
type: feature
suite: Azure
category: cost-management
aliases: [Azure Savings Plan, ASP, Savings Plan for Compute]
part-of:
  - "[[Microsoft Azure]]"
tags: [feature, azure, cost, commercial-lever]
---

# Azure Savings Plan for Compute

> $/hour compute commit (1 or 3 year) covering VMs, container instances, Functions Premium, App Service, and AKS nodes — globally, across SKU family, region, and OS. Up to ~65% off PAYG at 3-year. More flexible than [[Azure Reservations]]; narrower coverage (compute only — no databases, storage, or consumption-PaaS). Applied AFTER Reservations, BEFORE [[Azure Hybrid Benefit]] at billing time. Introduced October 2022.

## What it is

Azure Savings Plan for Compute is a **dollar-per-hour** commitment to Azure compute spend for 1 or 3 years. Microsoft auto-applies the committed hourly rate as a discount across any eligible compute usage — any SKU, any family, any region, any OS. Unused commit in an hour is forfeited (no rollover, no refund, no exchange).

It trades the depth of Reservation discounts for breadth of coverage. Intended as the flexible-compute lever for workloads that won't sit still long enough to justify a Reservation.

## What Savings Plan covers

Compute meters only:

- **Virtual Machines** — any SKU, family, region, or OS. Dedicated Host and spot VMs are excluded.
- **Azure Container Instances**
- **Azure Container Apps (dedicated plan)**
- **Azure Functions (Premium plan only)** — Consumption plan is not eligible.
- **App Service (dedicated plan, all tiers including Standard and Basic)** — broader than [[Azure Reservations]], which restrict to Premium V3 and Isolated.
- **Azure Kubernetes Service (AKS)** — via the underlying VM node pool.

> Not covered: any database service (SQL, Cosmos, MySQL, PostgreSQL, MariaDB), storage capacity (Blob, Files, Data Lake), networking, egress, any consumption-based PaaS (Functions Consumption, Logic Apps), Dedicated Host, Azure VMware Solution, spot VMs. For these, the lever is [[Azure Reservations]] or PAYG.

## Pricing mechanics

- **Terms** — 1-year (typically ~11-20% off PAYG on compute) or 3-year (typically ~35-65% off, deepest on VM SKUs). Exact discount varies by meter.
- **Commit unit** — dollars per hour, billed for every hour of the term whether or not compute is consumed. Below-baseline commits are the low-risk default; Microsoft's recommendation engine defaults below p50 historical usage.
- **Billing** — upfront (single invoice) or monthly (same total cost, no financing charge).
- **Scope** — *shared* (any subscription in the billing scope) or *single-subscription*.
- **No exchange, no refund, no cancellation** — unlike [[Azure Reservations]], Savings Plans cannot be modified after purchase. Commit cautiously.

## When to use Savings Plan (VAR lens)

- **Dynamic or evolving compute** — workloads that shift across regions, SKU families, or OS; autoscaling groups; Kubernetes node pools that change instance types mid-term; workloads on SKUs that may be deprecated within the term.
- **Mid-size customers building cost discipline** — simpler than Reservations (no SKU picks, no region picks, no scope fragmentation to track). Good first commit for customers below ~$250k/year compute where Reservation admin overhead isn't justified.
- **Safety net under a Reservation portfolio** — cover overflow capacity, new workloads, and in-flight SKU migrations while Reservations handle the stable 24×7 baseline. A common VAR pattern: Reservations for the known 60-70%, Savings Plan for the variable top layer.
- **Non-reservable compute surfaces** — Functions Premium, App Service Standard/Basic, short-lived AKS workloads. Reservations can't touch these; Savings Plan can.

## How Savings Plan interacts with other levers

**Order of discount application:** [[Azure Reservations]] → Savings Plan → [[Azure Hybrid Benefit]] → PAYG.

- **Savings Plan + [[Azure Reservations]]** — not double-applied to the same hour. Reservation wins first; Savings Plan covers compute hours that *aren't* under a Reservation. Use them together, not as alternatives.
- **Savings Plan + [[Azure Hybrid Benefit]]** — stackable on Windows Server and SQL Server. Savings Plan discounts the compute hour; Hybrid Benefit waives the OS license. Combined savings less aggressive than Reservations + Hybrid Benefit but far broader in coverage.
- **Savings Plan + [[Microsoft Customer Agreement]] / EA / CSP** — purchasable through any billing relationship. Partner margin on Savings Plan in CSP is typically thinner than on Reservations; factor this into channel strategy.

## Common mistakes (VAR lens)

- **Committing at or above baseline compute spend** — Savings Plan is use-it-or-lose-it per hour. If committed $/hr > average actual compute spend, the difference is burned every hour for the full term. Microsoft's recommendation engine suggests commits below the 30-day p50 — respect that floor; don't round up to "headline" numbers for procurement optics.
- **Treating Savings Plan as a substitute for Reservations on databases/storage** — a common customer ask ("can we put a Savings Plan on our Cosmos spend?"). Answer: no. For predictable non-compute spend, the only lever is [[Azure Reservations]]. Keep the two mental models separate in sales conversations.
- **Buying Savings Plan before evaluating Reservation coverage** — for stable 24×7 VM workloads on a fixed SKU, Reservation discount is deeper. The right decision tree: Reservation first if workload is stable and SKU-locked → Savings Plan if compute is dynamic or non-reservable → PAYG otherwise. Skipping the Reservation check leaves ~10-15% of potential savings on the table.
- **Ignoring the no-exchange rule on 3-year commits** — Reservation mistakes are recoverable via exchange or refund; Savings Plan mistakes aren't. Default to 1-year on the first purchase; upgrade to 3-year only after observing a full year of utilization and confirming the customer's compute strategy won't pivot (e.g., to ARM-based SKUs, to containers on serverless).
- **Underweighting the CSP margin flip vs Reservations** — for partners, Reservation resale typically carries meaningfully more margin than Savings Plan resale. Partner-led recommendations should be honest about which lever serves the customer best on the workload profile, not default to the higher-margin instrument.

## External links

- [Microsoft Learn — What are Azure savings plans for compute?](https://learn.microsoft.com/en-us/azure/cost-management-billing/savings-plan/savings-plan-compute-overview)
- [Microsoft Learn — Decide between a savings plan and a reservation](https://learn.microsoft.com/en-us/azure/cost-management-billing/savings-plan/decide-between-savings-plan-reservation)
- [Azure savings plan pricing](https://azure.microsoft.com/en-us/pricing/offers/savings-plan-compute)
