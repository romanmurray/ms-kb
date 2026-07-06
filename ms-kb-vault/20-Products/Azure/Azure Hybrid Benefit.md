---
type: feature
suite: Azure
category: cost-management
aliases: [AHB, Hybrid Benefit, Azure Hybrid Use Benefit, HUB]
part-of:
  - "[[Microsoft Azure]]"
tags: [feature, azure, cost, commercial-lever, licensing]
---

# Azure Hybrid Benefit

> Apply existing [[Windows Server]] / [[SQL Server]] licenses (with active Software Assurance or qualifying subscription) — or qualifying RHEL / SUSE subscriptions — to waive the OS-license portion of Azure compute cost. Stacks with [[Azure Reservations]] (up to ~80% combined savings on Windows/SQL) and [[Azure Savings Plan for Compute]]. Applied LAST in the discount stack, after both Reservations and Savings Plan. The single largest lever in Azure pricing for Windows- and SQL-heavy fleets.

## What it is

Azure Hybrid Benefit (AHB) lets customers apply existing on-prem license entitlements — [[Windows Server]], [[SQL Server]], RHEL, or SUSE — to the license portion of Azure compute charges. Microsoft bills a "compute-only" rate instead of "compute + license" on eligible VMs and services; the customer's existing SA or subscription provides the license coverage.

AHB is not a discount program in the Reservation / Savings Plan sense. It's a license-portability mechanism. But its effect on the Azure bill is a direct reduction on the license meter — and for Windows/SQL workloads that meter is often 40-50% of the compute line. For any customer with SA on Windows or SQL, enabling AHB is the highest-ROI first move in Azure cost optimization.

## What Hybrid Benefit covers

- **Windows Server VMs** — any Azure VM running Windows Server. Requires per-core Windows Server licenses with active Software Assurance OR a Windows Server subscription. Includes 180-day dual-use rights (license runs on-prem AND in Azure during migration).
- **SQL Server on Azure VMs** — per-core SQL Server licenses with SA waive the SQL charge.
- **Azure SQL Managed Instance / SQL Database (vCore model)** — SQL Server per-core licenses with SA translate to vCore coverage at Microsoft-published exchange rates. Verify the current exchange rate table at quote time; broadly, 1 Enterprise Edition core ≈ 1 Business Critical vCore or ≈ 4 General Purpose vCores.
- **Azure Kubernetes Service (AKS) on Windows nodes** — same rules as Windows Server VMs.
- **[[Azure Local]] / Azure Stack HCI** — AHB applies to Windows Server guest VMs on the hybrid infrastructure.
- **RHEL and SUSE (Linux)** — customers with qualifying Red Hat Cloud Access or SUSE subscriptions can apply them to Azure RHEL/SUSE VMs, waiving the per-minute distribution charge.

> AHB does NOT apply to Azure App Service, Functions, most PaaS, or consumption-based services. It's a VM / compute-license mechanism, not a universal discount.

## License mechanics

- **Edition matters** — [[Windows Server Datacenter]] provides unlimited virtual OSEs per licensed core pair on Azure VMs; [[Windows Server Standard]] provides 2 virtual OSEs per licensed pair. [[SQL Server Enterprise]] gives broader vCore exchange rights than [[SQL Server Standard|Standard]].
- **Per-core minimums apply** — AHB respects the on-prem core minimums (16 cores / 8 cores depending on edition). 4 cores of SA can't cover a 4-core VM if the on-prem minimum is 8.
- **Dual-use period (Windows Server)** — 180 days from migration start; the license legitimately runs on-prem AND in Azure during cutover. SQL Server does not have a finite dual-use window.
- **No cost to enable** — AHB itself is free; customers pay for Software Assurance (or Windows Server subscription) separately. SA is the real unit cost; AHB is one of its entitlements.

## When to use Hybrid Benefit (VAR lens)

- **Windows / SQL fleets moving to Azure** — always. Not enabling AHB on eligible workloads leaves roughly 40-50% of compute-line cost on the table. Every Windows- or SQL-heavy Azure quote should assume AHB from the start.
- **Mixed hybrid customers mid-migration** — the 180-day dual-use window for Windows Server carries them through cutover weekends without double-paying.
- **SQL modernization to SQL MI or SQL DB vCore** — AHB is the economic reason SQL MI total cost is competitive with SQL Server on a VM baseline. Don't quote SQL MI without modeling AHB.
- **Don't use when** — SA has lapsed, is lapsing within the Azure commit window with no renewal planned, or the workload is being replaced by open-source alternatives (Postgres on a Linux VM, MariaDB, etc.).

## How Hybrid Benefit interacts with other levers

**Order of discount application:** [[Azure Reservations]] → [[Azure Savings Plan for Compute]] → Hybrid Benefit → PAYG.

- **AHB + [[Azure Reservations]]** — the headline discount stack. Reservation discounts the compute hour; AHB waives the Windows/SQL license. Combined savings reach ~80% on eligible Windows Server / SQL Server VMs — the deepest discount in Azure. Every serious Windows-heavy Azure quote should include this stack.
- **AHB + [[Azure Savings Plan for Compute]]** — Savings Plan discounts the compute hour, AHB waives the OS license. Less aggressive than Reservation + AHB but broader coverage on dynamic compute.
- **AHB + [[Microsoft Customer Agreement]] / EA / CSP** — AHB eligibility is tied to the SA or Windows Server subscription, not to the Azure billing agreement. Customers with SA on a legacy EA can apply AHB to Azure purchased through MCA-E or CSP; the two agreements are independent.

## Common mistakes (VAR lens)

- **Not auditing SA expiration before selling a 3-year Reservation** — if SA lapses mid-Reservation, AHB on those VMs stops and the customer keeps paying the reservation plus the Windows/SQL license charge they thought they'd waived. Confirm SA renewal through the full Reservation term; put it on a governance calendar, not a post-it.
- **Double-applying past the 180-day Windows Server dual-use window** — customers who never decommission the on-prem host slide into license non-compliance. Treat the 180-day clock as a control, not marketing. SQL Server doesn't have this window but Windows Server does.
- **Using [[Windows Server Standard]] where [[Windows Server Datacenter|Datacenter]] math wins** — for dense Azure fleets (>8 VMs per 2-socket-equivalent core pair), Datacenter + AHB is cheaper than Standard + AHB because Datacenter unlocks unlimited virtual OSEs per licensed core pair. VARs frequently recommend Standard out of habit; model the break-even at quote time.
- **Missing the SQL vCore exchange rate for the right service tier** — SQL Enterprise cores convert favorably to Business Critical vCores but unfavorably to General Purpose vCores (roughly 1 EE core = 4 GP vCores). Customers deploying to General Purpose with Enterprise SA are overpaying for the tier they actually need. Surface this during SQL sizing.
- **Quoting Linux AHB without verifying subscription eligibility** — Red Hat Cloud Access and SUSE BYOS require specific subscription types; not all RHEL or SUSE subs qualify. Always confirm eligibility with the Linux vendor before quoting AHB savings on Linux workloads. A failed eligibility check at deployment time re-prices the entire Linux fleet.
- **Under-leveraging AHB in SQL MI sizing conversations** — SQL MI total cost without AHB looks uncompetitive vs SQL Server on a VM. Without leading with AHB, customers often reject SQL MI in the sizing review. Always quote SQL MI with AHB applied and show the delta explicitly.

## External links

- [Microsoft Learn — Azure Hybrid Benefit](https://learn.microsoft.com/en-us/azure/virtual-machines/windows/hybrid-use-benefit-licensing)
- [Microsoft Learn — Azure Hybrid Benefit for SQL Server](https://learn.microsoft.com/en-us/azure/azure-sql/azure-hybrid-benefit)
- [Azure Hybrid Benefit for Linux VMs](https://learn.microsoft.com/en-us/azure/virtual-machines/linux/azure-hybrid-benefit-linux)
- [Azure Hybrid Benefit pricing calculator](https://azure.microsoft.com/en-us/pricing/hybrid-benefit/)
