---
type: license
suite: Server
sku-family: System Center
price-usd: 3968.00
billing: per-16-core-license
seat-cap: 16-core minimum per server, 8-core minimum per processor
aliases: [System Center 2025 Datacenter, System Center 2022 Datacenter, SC Datacenter, SC2025 Datacenter]
includes-products:
  - "[[System Center Operations Manager]]"
  - "[[System Center Virtual Machine Manager]]"
  - "[[System Center Data Protection Manager]]"
  - "[[System Center Service Manager]]"
  - "[[System Center Orchestrator]]"
compatible-addons:
  - "[[Azure Backup]]"
  - "[[Azure Monitor]]"
best-for-roles:
  - "[[IT Administrator]]"
tags: [license, server, on-prem, system-center]
url: https://www.microsoft.com/en-us/cloud-platform/system-center-pricing
---

# System Center Datacenter

> The [[System Center]] edition for densely-virtualized hosts and fleet-scale management estates. Per-core licensing with a **16-core minimum**, **unlimited managed OSEs** per licensed pair (vs Standard's 2), all five System Center components (SCOM / SCVMM / SCDPM / SCSM / SCO) included with one license. System Center 2025 Datacenter MSRP: **~$3,968 per 16-core license** (Open NL ERP reference; verify current pricing on Microsoft's licensing data sheet at quote time) — ~2.7× the Standard price per core. Mirrors the [[Windows Server Datacenter]] license math: same 16-core floor, same unlimited-OSE entitlement (on-prem), same break-even point (~8 managed OSEs per host). **No subscription / PAYG path** — System Center is perpetual-only as of April 2026.

**Price:** ~$3,968 USD MSRP per 16-core license — Open NL ERP reference; actual pricing varies by program (EA, MCA-E, CSP, Open Value). Verify on Microsoft's [System Center licensing data sheet](https://www.microsoft.com/licensing/docs/view/System-Center) at quote time.
**Per-core math:** ~$248 list per core × 16-core minimum = ~$3,968 floor per server. Add 2-core packs above 16 cores.
**Managed OSE entitlement (on-prem):** **Unlimited managed OSEs per licensed core pair** — license once per host, manage every OSE on the host. Under **License Mobility through SA on shared cloud / hosting-provider servers**, the entitlement is capped at **10 Managed OSEs per Licensed Server** (every 16 MLs with active SA) per Product Terms April 13, 2026 — meaningfully different from the on-prem unlimited entitlement.
**Server ML included:** Server Management License entitling SC components to manage server-OS workloads ships bundled with the SC Datacenter license. No separate Server ML purchase required.
**Client ML (separate purchase):** Required for managing client-OS endpoints (Windows 11, macOS, iOS, Android) with SCOM, SCSM, or SCO. Per-device or per-user, not interchangeable. Same Client ML SKU as [[System Center Standard]] — Datacenter does not change the client-side licensing.
**No subscription path:** Unlike [[Windows Server Datacenter]] and [[SQL Server Enterprise]], System Center Datacenter has no PAYG / per-month CSP option as of April 2026 — perpetual-only.
**Channels:** CSP/NCE, MPSA, EA (+EAS, SCE), MCA-E, OVOVS. Open License and Select / Select Plus (sales-closed for new) still publish SC 2025 Server Management License line items for existing-customer renewals per Product Terms April 13, 2026.
**Cross-agreement notes:** MCA Availability table lists **only 2-pack Core Licenses** (no 16-pack) and notes the SKU "may not be available in all sales channels and geos for MCA, may require engaging with a Microsoft representative to place an order"; EA / MPSA / OVOVS list both 2-pack and 16-pack Core Licenses. **License Mobility through SA caps Datacenter at 10 Managed OSEs per Licensed Server** on shared cloud / hosting-provider servers — a real constraint when comparing on-prem (unlimited) vs cloud-hosted Datacenter economics. **CIS Suite (Core Infrastructure Server Suite) Datacenter** bundles [[Windows Server Datacenter]] + System Center Datacenter as a Software Assurance Renewal Offer; published in EA / MCA / MPSA / OVOVS. **No Azure Hybrid Benefit, no subscription license** — System Center is not in the April 1, 2026 MCA Subscription Product Terms consolidation that granted AHB rights to Windows Server / SQL Server subscription customers. Not listed in EES (academic).
**Editions of System Center Datacenter in support:** 2025 (current LTSC, GA **Nov 1, 2024**; mainstream end **Jan 8, 2030**, extended end **Jan 9, 2035**), 2022 (mainstream end **Apr 13, 2027**, extended end Apr 13, 2032), 2019 (extended support — security-only — through **Apr 9, 2029**), 2016 (extended support ends **Jan 11, 2027** — no ESU available for System Center, unlike Windows Server).

## VAR positioning

- **Edition selection — when Datacenter wins.** Datacenter is the right edition above ~8 managed OSEs per host. Each licensed core pair grants **unlimited managed OSEs** vs [[System Center Standard|Standard]]'s 2 — Datacenter's flat per-core math beats Standard's stacking math at density. Customers running densely-virtualized Hyper-V hosts under SCVMM management, large SCOM-monitored estates (hundreds of servers per management group), customer-operated HCI clusters, or fleet-scale SCDPM backup deployments belong on Datacenter regardless of host count. Customers running ≤4 managed OSEs per host belong on Standard; the messy middle (5–8 OSEs) needs side-by-side modeling at quote time.
- **Datacenter is the right answer for fleet-scale management.** Customers managing hundreds or thousands of OSEs across many hosts hit the Standard-stacking math fast — at fleet scale, Datacenter's flat per-core economics dominate. SCVMM-managed Hyper-V fabrics with 50+ hosts, SCOM management groups monitoring 500+ servers, SCDPM deployments protecting hundreds of workloads — all natural Datacenter territory.
- **The 16-core minimum still applies.** Datacenter SC management servers running on small hosts still pay the 16-core floor at the higher per-core rate. **A 4-vCPU SCOM management server licensed Datacenter is ~$3,968 — vs ~$1,455 for Standard.** If the customer's managed footprint genuinely fits within Standard's 2-OSE-per-pair math, Datacenter is over-spec. **Reflexive Datacenter quotes burn customer budget on small deployments.**
- **Lifecycle pressure mirrors Standard.** System Center 2016 mainstream support ended Jan 2022; **extended support ends Jan 2027 with no paid ESU**. System Center 2019 entered extended support April 2024. The same upgrade / migrate-to-cloud / decommission decision applies to Datacenter customers as Standard customers. Always raise lifecycle in conversations with customers running System Center 2016 or older.
- **SQL Server is the hidden cost-center — and bigger at Datacenter scale.** Datacenter customers running fleet-scale SCOM management groups need **SQL Server Enterprise** for data-warehouse partition-table parallelism — a real cost adder ($15K+ per 2-core pack vs $4K for Standard). Multi-management-group SCOM deployments multiply this cost. **Always model the SQL Server cost alongside the SC license** in any Datacenter-scale System Center quote.
- **VMware-replacement projects often land on Datacenter.** Post-Broadcom-acquisition VMware re-evaluations have driven enterprise SCVMM + Hyper-V conversations. Customer-operated HCI on Hyper-V + Windows Server Datacenter + SCVMM (under SC Datacenter) is the Microsoft answer to vSphere + vSAN + vCenter for self-operated estates. **Pair SC Datacenter with [[Windows Server Datacenter]] for the canonical dense-Hyper-V stack** — both editions priced at the per-core flat rate, both granting unlimited OSE entitlements.
- **[[Azure Local]] is the Microsoft-operated alternative.** Customers wanting Microsoft to run the HCI platform (managed update orchestration, Azure-billed consumption, Arc-native management) should evaluate [[Azure Local]] instead of building self-operated Hyper-V + SCVMM + SC Datacenter clusters. SCVMM under SC Datacenter remains the answer for **self-operated multi-fabric (Hyper-V + VMware) estates** that Azure Local can't address. **For greenfield HCI in 2026, lead with Azure Local; for self-operated multi-fabric, lead with SC Datacenter.**
- **Configuration Manager confusion still applies.** Customers say "we run System Center" and mean "we run SCCM" — Configuration Manager hasn't been part of System Center since 2020. **System Center Datacenter does not include Configuration Manager.** Diagnose what the customer actually runs before quoting; Configuration Manager is licensed via [[Microsoft Intune|Intune Plan 1]], not via System Center.
- **Software Assurance attach is the right default on Datacenter deployments.** SA enables: new-version upgrade rights (2019 → 2022 → 2025), License Mobility through SA for moving licenses between data centers within 90 days. Quote SA on every production Datacenter purchase unless the customer has explicit reasons not to. Note: there is no further step-up from Datacenter — Datacenter is the top SC SKU.
- **No subscription path remains a real constraint at Datacenter scale.** Fleet-scale enterprises wanting OPEX billing for management workloads can't get it on System Center — perpetual-only. The OPEX path forces customers toward cloud equivalents ([[Azure Monitor]], [[Azure Backup]], [[Azure Automation]]) or third-party SaaS alternatives. **For OPEX-mandate enterprises, this often tips the modernization decision** — push them at cloud-native equivalents rather than expanding the SC Datacenter footprint.
- **Don't quote Datacenter for low-density needs.** A 200-user file/print/AD shop running a single SCOM management server monitoring 20 servers has no business on Datacenter — the per-core delta vs Standard ($248 vs $91 list) doesn't pay back without the unlimited-OSE entitlement. Reflexive Datacenter quotes burn customer budget. Reserve Datacenter for customers who genuinely need >8 managed OSEs per host or have fleet-scale management ambitions.
- **Component selection still drives infrastructure cost.** All five SC components (SCOM, SCVMM, SCDPM, SCSM, SCO) ship with one Datacenter license — but **deploying all five still requires five separate management servers** (each with its own SQL DB and management server VM). The Datacenter license entitlement is unlimited managed OSEs; it doesn't reduce the infrastructure footprint of running multiple components. Customers running only SCOM and SCVMM at fleet scale still consume infrastructure for two management servers and two SQL DBs.
- **Competitive landscape (by component):**
  - **Monitoring (vs SCOM):** Datadog, Dynatrace, New Relic, Splunk Observability — modern SaaS observability; win on cloud-native breadth, lose on air-gapped on-prem depth.
  - **Virtualization fabric management (vs SCVMM):** VMware vCenter (Broadcom) for VMware-only estates; SCVMM positions as the multi-fabric Hyper-V-primary option. [[Azure Local]] for Microsoft-operated HCI.
  - **Backup (vs SCDPM):** Veeam, Commvault, Rubrik, Cohesity — the modern enterprise backup market.
  - **ITSM (vs SCSM):** ServiceNow (enterprise), Jira Service Management (mid-market). SCSM has lost essentially all greenfield share.
  - **Runbook automation (vs SCO):** [[Azure Automation]], Power Automate, Ansible, Terraform, GitHub Actions.

## Compatible add-ons

- 🎫 [[Azure Backup]] — long-term retention tier for [[System Center Data Protection Manager|SCDPM]] (DPM → Azure Backup Vault); the standard 2026 pattern for offsite retention without tape. Azure-billed consumption; no separate System Center cost.
- 🎫 [[Azure Monitor]] — modern monitoring layer; SCOM-Azure-Monitor connector forwards alerts to Azure for hybrid monitoring planes. Doesn't replace SCOM but complements it for cloud-leaning customers.
- 🎫 Software Assurance — optional on perpetual licenses; enables new-version upgrade rights (2019 → 2022 → 2025) and License Mobility for moving licenses between data centers within 90 days. Typically purchased alongside the perpetual license. (Concept note coming in Batch S8.)
- 🎫 Client Management License (CML) — required for managing client-OS endpoints with SCOM / SCSM / SCO. Per-device or per-user, sold separately from the Server ML included with SC Datacenter.

## Includes (products)

All five System Center components ship under one license — install whichever components the customer needs, skip the rest:

- [[System Center Operations Manager]] — health and performance monitoring
- [[System Center Virtual Machine Manager]] — Hyper-V (and limited VMware) fabric management
- [[System Center Data Protection Manager]] — backup and recovery
- [[System Center Service Manager]] — ITSM and CMDB *(maintenance mode)*
- [[System Center Orchestrator]] — graphical runbook automation *(maintenance mode)*

## Includes (key features)

Everything in [[System Center Standard|Standard]], plus the Datacenter-only set:

- **Unlimited managed OSEs per licensed core pair** — vs Standard's 2. The headline entitlement.
- **All Standard features** — per-core licensing with 16-core minimum, all five System Center components included, Server ML included, Software Assurance benefits with active SA.

## Best for

- Roles: [[IT Administrator]]
- Workload patterns: densely-virtualized Hyper-V hosts (>8 VMs per host) under SCVMM management, fleet-scale SCOM management groups (hundreds of monitored servers), customer-operated HCI clusters, large SCDPM backup deployments protecting hundreds of workloads, VMware-conversion programs targeting customer-operated Hyper-V replacement.
- Customer profiles: enterprise datacenters with HCI mandates, post-Broadcom VMware-conversion shops evaluating self-operated Hyper-V + SCVMM, fleet-scale Microsoft-stack management estates, large enterprises with deep existing System Center investments at scale.

## External links

- [System Center pricing (Microsoft)](https://www.microsoft.com/en-us/cloud-platform/system-center-pricing)
- [System Center licensing data sheet (Microsoft)](https://www.microsoft.com/licensing/docs/view/System-Center)
- [System Center documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/system-center/)
- [System Center 2025 lifecycle (Microsoft Learn)](https://learn.microsoft.com/en-us/lifecycle/products/system-center-2025)
