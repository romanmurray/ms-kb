---
type: license
suite: Server
sku-family: System Center
price-usd: 1455.00
billing: per-16-core-license
seat-cap: 16-core minimum per server, 8-core minimum per processor
aliases: [System Center 2025 Standard, System Center 2022 Standard, SC Standard, SC2025 Standard]
includes-products:
  - "[[System Center Operations Manager]]"
  - "[[System Center Virtual Machine Manager]]"
  - "[[System Center Data Protection Manager]]"
  - "[[System Center Service Manager]]"
  - "[[System Center Orchestrator]]"
compatible-addons:
  - "[[Azure Backup]]"
  - "[[Azure Monitor]]"
step-up:
  - "[[System Center Datacenter]]"
best-for-roles:
  - "[[IT Administrator]]"
tags: [license, server, on-prem, system-center]
url: https://www.microsoft.com/en-us/cloud-platform/system-center-pricing
---

# System Center Standard

> The default [[System Center]] edition for traditional and lightly-managed on-prem datacenters. Per-core licensing with a **16-core minimum**, **2 managed OSEs** per licensed core pair, all five System Center components (SCOM / SCVMM / SCDPM / SCSM / SCO) included with one license. System Center 2025 Standard MSRP: **~$1,455 per 16-core license** (Open NL ERP reference; verify current pricing on Microsoft's licensing data sheet at quote time). Mirrors the [[Windows Server Standard]] license math — same 16-core floor, same 2-OSE-per-pair entitlement, same Datacenter step-up math (break-even ~8 managed OSEs per host). **No subscription / PAYG path** — System Center is perpetual-only as of April 2026.

**Price:** ~$1,455 USD MSRP per 16-core license — Open NL ERP reference; actual pricing varies by program (EA, MCA-E, CSP, Open Value). Verify on Microsoft's [System Center licensing data sheet](https://www.microsoft.com/licensing/docs/view/System-Center) at quote time.
**Per-core math:** ~$91 list per core × 16-core minimum = ~$1,455 floor per server. Add 2-core packs above 16 cores.
**Managed OSE entitlement:** **2 managed OSEs per licensed core pair** — license-stacking allowed for higher density (8× licenses on one host = 16 OSEs).
**Server ML included:** Server Management License entitling SC components to manage server-OS workloads ships bundled with the SC Standard license. No separate Server ML purchase required.
**Client ML (separate purchase):** Required for managing client-OS endpoints (Windows 11, macOS, iOS, Android) with SCOM, SCSM, or SCO. Per-device or per-user, not interchangeable. Uncommon outside large enterprises with custom SCSM ticketing or SCOM client-OS monitoring.
**No subscription path:** Unlike [[Windows Server Standard]] and [[SQL Server Standard]], System Center Standard has no PAYG / per-month CSP option as of April 2026 — perpetual-only.
**Channels:** CSP/NCE, MPSA, EA (+EAS, SCE), MCA-E, OVOVS. Open License and Select / Select Plus (sales-closed for new) still publish SC 2025 Server Management License line items for existing-customer renewals per Product Terms April 13, 2026.
**Cross-agreement notes:** MCA Availability table lists **only 2-pack Core Licenses** (no 16-pack) and notes the SKU "may not be available in all sales channels and geos for MCA, may require engaging with a Microsoft representative to place an order"; EA / MPSA / OVOVS list both 2-pack and 16-pack Core Licenses. **License Mobility through SA (shared cloud servers):** every 16 SC Standard MLs with active SA grants 2 Managed OSEs per Licensed Server — matching the on-prem stacking math. **CIS Suite (Core Infrastructure Server Suite) Standard** bundles [[Windows Server Standard]] + System Center Standard as a Software Assurance Renewal Offer; published in EA / MCA / MPSA / OVOVS. **No Azure Hybrid Benefit, no subscription license** — System Center is not in the April 1, 2026 MCA Subscription Product Terms consolidation that granted AHB rights to Windows Server / SQL Server subscription customers. Not listed in EES (academic).
**Editions of System Center Standard in support:** 2025 (current LTSC, GA **Nov 1, 2024**; mainstream end **Jan 8, 2030**, extended end **Jan 9, 2035**), 2022 (mainstream end **Apr 13, 2027**, extended end Apr 13, 2032), 2019 (extended support — security-only — through **Apr 9, 2029**), 2016 (extended support ends **Jan 11, 2027** — no ESU available for System Center, unlike Windows Server).

## VAR positioning

- **Edition selection — when Standard wins.** Standard is the right edition under ~8 managed OSEs per host. Each licensed core pair grants **2 managed OSEs**, so the 16-core minimum gives 16 OSEs only if the customer **stacks** the license 8× on the same host. Above ~8 managed OSEs per host, [[System Center Datacenter|Datacenter]]'s flat per-core math beats the stacking math. SCOM-only deployments monitoring a small Windows Server estate, SCDPM backing up a 1–4 VM Hyper-V host, single-purpose SCO automation — all belong on Standard. Reflexively quoting Standard on dense Hyper-V hosts (SCVMM-managed clusters with 20+ VMs) costs the customer money on consolidation projects.
- **The 16-core minimum applies regardless of host size.** Small SC management servers running on 8-core hosts still pay the 16-core floor. Customers running a single SCOM management server on a 4-vCPU VM are paying for 16 cores of SC Standard — there's no "small server" exception. Diagnose host size before quoting; the per-core minimum is a real budget consideration for small deployments.
- **Lifecycle pressure mirrors Windows Server.** System Center 2016 mainstream support ended Jan 2022; **extended support ends Jan 2027 with no paid ESU**. System Center 2019 entered extended support April 2024. Customers running 2016 face a forced decision before Jan 2027: upgrade to 2022 / 2025, migrate components to cloud equivalents (Azure Monitor for SCOM, Azure Backup for DPM, Azure Local for SCVMM, Azure Automation for SCO, ServiceNow for SCSM), or decommission no-longer-load-bearing components. Always raise lifecycle in conversations with customers running System Center 2016 or older.
- **SQL Server is the hidden cost-center.** Every System Center component requires SQL Server, and customers frequently miss this line item in TCO conversations. **Operations Manager at scale needs SQL Server Enterprise** for data-warehouse retention — a real cost adder. **Always model the SQL Server cost alongside the SC license** in any new System Center quote.
- **No subscription path is a real customer constraint.** Unlike Windows Server and SQL Server, System Center has no PAYG / per-month CSP option — perpetual-only with optional Software Assurance. Customers wanting OPEX billing for management workloads have to look at cloud equivalents or third-party SaaS alternatives. This is a real friction point for OPEX-mandate enterprises.
- **What [[System Center Datacenter|Datacenter]] gets you (vs Standard).** **Unlimited managed OSEs per licensed core pair** — the headline entitlement. Datacenter wins above ~8 managed OSEs per host, on dense Hyper-V hosts under SCVMM management, on large SCOM-monitored estates, and on customer-operated HCI clusters. If the customer's managed footprint stays under ~8 OSEs per host, Standard is the right answer.
- **Configuration Manager confusion is the #1 sales-conversation trap.** Customers say "we run System Center" and mean "we run SCCM" — Configuration Manager hasn't been part of System Center since 2020. **System Center Standard does not include Configuration Manager.** Diagnose what the customer actually runs before quoting; Configuration Manager is licensed via [[Microsoft Intune|Intune Plan 1]], not via System Center.
- **Software Assurance attach is the right default on production deployments.** SA enables: new-version upgrade rights (2019 → 2022 → 2025), Step-up SKU from Standard to Datacenter without repurchase, License Mobility through SA for moving licenses between data centers within 90 days. Standard-without-SA customers face a repurchase if they later need the Datacenter step-up. Quote SA on every production Standard purchase unless the customer has explicit reasons not to.
- **Component selection drives real cost.** All five SC components (SCOM, SCVMM, SCDPM, SCSM, SCO) ship with one Standard license — but **deploying all five requires five separate management servers** (each with its own SQL DB and OSE consumption). Customers running only SCOM and SCDPM consume two managed OSEs (the management servers themselves) plus the OSEs of monitored / backed-up workloads. **Diagnose what components the customer actually needs before sizing the license**; reflexive "deploy all five" advice burns customer budget on infrastructure they won't use.
- **Don't quote System Center for cloud-native datacenter management.** For customers with cloud-leaning infrastructure ([[Azure Local]] HCI, Azure-native VMs, multi-cloud workloads), **lead with [[Azure Monitor]] + [[Azure Backup]] + [[Azure Automation]] instead** — they're cheaper, get continuous Microsoft investment, and integrate with Defender for Cloud and Microsoft Sentinel. System Center is the answer for **on-prem-bound, sovereignty-constrained, or paid-for-on-prem-infrastructure** customers — not the default for any datacenter-management need.

## Step-up paths

- ⬆ [[System Center Datacenter]] — when managed-OSE density exceeds ~8 per server, when running densely-virtualized SCVMM-managed Hyper-V clusters, when SCOM monitors a large estate (hundreds of servers), or when the customer wants the unlimited-OSE entitlement for fleet-scale management. With active Software Assurance the move is a step-up SKU; without SA it's a repurchase at the Datacenter price.

## Compatible add-ons

- 🎫 [[Azure Backup]] — long-term retention tier for [[System Center Data Protection Manager|SCDPM]] (DPM → Azure Backup Vault); the standard 2026 pattern for offsite retention without tape. Azure-billed consumption; no separate System Center cost.
- 🎫 [[Azure Monitor]] — modern monitoring layer; SCOM-Azure-Monitor connector forwards alerts to Azure for hybrid monitoring planes. Doesn't replace SCOM but complements it for cloud-leaning customers.
- 🎫 Software Assurance — optional on perpetual licenses; enables new-version upgrade rights (2019 → 2022 → 2025), Datacenter step-up without repurchase, and License Mobility for moving licenses between data centers within 90 days. Typically purchased alongside the perpetual license. (Concept note coming in Batch S8.)
- 🎫 Client Management License (CML) — required for managing client-OS endpoints with SCOM / SCSM / SCO. Per-device or per-user, sold separately from the Server ML included with SC Standard.

## Includes (products)

All five System Center components ship under one license — install whichever components the customer needs, skip the rest:

- [[System Center Operations Manager]] — health and performance monitoring
- [[System Center Virtual Machine Manager]] — Hyper-V (and limited VMware) fabric management
- [[System Center Data Protection Manager]] — backup and recovery
- [[System Center Service Manager]] — ITSM and CMDB *(maintenance mode)*
- [[System Center Orchestrator]] — graphical runbook automation *(maintenance mode)*

## Includes (key features)

- **Per-core licensing** with a 16-core minimum per server and 8-core minimum per processor.
- **2 managed OSEs per licensed core pair** — each OSE counts whether it's a physical host or a virtual machine being monitored / virtualized / backed up / ticketed / automated by a System Center component.
- **License-stacking allowed** — 8× Standard licenses on one host grants 16 managed OSEs.
- **Server ML included** — entitlement to manage server-OS workloads ships bundled with the SC Standard license.
- **All five System Center components** — install any combination; no per-component licensing.
- **Software Assurance benefits (with active SA)** — new-version upgrade rights (2019 → 2022 → 2025), Datacenter step-up SKU, License Mobility through SA.

### Datacenter-only (not in Standard)

- **Unlimited managed OSEs per licensed core pair** — the headline Datacenter entitlement.

## Best for

- Roles: [[IT Administrator]]
- Workload patterns: SCOM-only monitoring shops with small Windows Server estates, single-purpose SCDPM backup deployments, lightly-virtualized Hyper-V hosts (≤8 VMs), customers running 1–2 SC components rather than the full five, on-prem-bound datacenters without HCI or dense-virtualization requirements.
- Customer profiles: traditional-IT shops with Microsoft-stack workloads; SMB / mid-market without HCI requirements; customers building modest System Center deployments without fleet-scale management ambitions.

## External links

- [System Center pricing (Microsoft)](https://www.microsoft.com/en-us/cloud-platform/system-center-pricing)
- [System Center licensing data sheet (Microsoft)](https://www.microsoft.com/licensing/docs/view/System-Center)
- [System Center documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/system-center/)
- [System Center 2025 lifecycle (Microsoft Learn)](https://learn.microsoft.com/en-us/lifecycle/products/system-center-2025)
