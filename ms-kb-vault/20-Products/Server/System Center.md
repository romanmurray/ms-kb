---
type: product
suite: Server
category: datacenter-management
status: ga
pillars: [Server]
deployment-model: [on-prem, hybrid]
aliases: [SC, System Center 2025, System Center 2022, System Center 2019, SC2025, SC2022, MSSC]
related:
  - "[[Windows Server]]"
  - "[[Windows Server Standard]]"
  - "[[Windows Server Datacenter]]"
  - "[[SQL Server]]"
  - "[[Microsoft Configuration Manager]]"
  - "[[Azure Arc]]"
  - "[[Azure Monitor]]"
  - "[[Azure Local]]"
  - "[[Active Directory]]"
tags: [product, server, on-prem, system-center]
url: https://learn.microsoft.com/en-us/system-center/
---

# System Center

> **Microsoft's on-prem datacenter-management suite for [[Windows Server]] estates** — five separately-installable components (Operations Manager, Virtual Machine Manager, Data Protection Manager, Service Manager, Orchestrator) sold under a **single per-core license** (System Center Standard or Datacenter) that mirrors the Windows Server licensing math: 16-core minimum per server, **2 managed OSEs** per licensed pair on Standard, **unlimited** on Datacenter. **Configuration Manager** (formerly SCCM) split out of System Center in 2020 and is now licensed via [[Microsoft Intune|Intune Plan 1]] — see [[Microsoft Configuration Manager]]. System Center 2025 is the current LTSC release (GA November 2024); 2022 and 2019 remain widely deployed under various lifecycle states. The strategic story in 2026 is **mixed**: Operations Manager and Virtual Machine Manager continue active development; Service Manager and Orchestrator are in maintenance mode with Microsoft pointing customers at Azure Monitor, ServiceNow / Power Platform, and Azure Automation as modern alternatives.

## What it is

System Center is **not a single product** — it's a license-bundle of five datacenter-management components that share a SKU, a release train, and a SQL Server back-end requirement, but install and operate independently. Each component owns a specific datacenter-management job:

| Component | Job | Status (Apr 2026) | Modern alternative |
|---|---|---|---|
| **[[System Center Operations Manager\|SCOM]]** | Health monitoring for Windows Server, Linux, network gear, and applications via management packs | GA, actively developed | [[Azure Monitor]] + Managed Prometheus (cloud); SCOM Managed Instance (Azure-hosted SCOM) |
| **[[System Center Virtual Machine Manager\|SCVMM]]** | Centralized management of Hyper-V (and VMware) hosts, clusters, networking, and storage fabric | GA, actively developed | [[Azure Local]] (Microsoft-operated HCI); Windows Admin Center + Azure Arc for lighter deployments |
| **[[System Center Data Protection Manager\|SCDPM]]** | Backup and recovery for Windows Server, SQL Server, Exchange, SharePoint, Hyper-V VMs, and file shares | GA, slow investment | [[Azure Backup]] (cloud-native); Veeam / Commvault / Rubrik (third-party) |
| **[[System Center Service Manager\|SCSM]]** | ITIL-aligned ticketing, change management, and service catalog | **Maintenance mode since ~2017** | ServiceNow; Power Platform-built service desks; Jira Service Management |
| **[[System Center Orchestrator\|SCO]]** | Runbook automation across Windows, Linux, network gear, and third-party systems | **Maintenance mode since ~2017** | [[Azure Automation]]; Power Automate; Ansible / Terraform |

**Filed under Server** — System Center is licensed as a Windows Server companion and only manages on-prem / hybrid server estates. It's distinct from Microsoft's M365 endpoint-management line ([[Microsoft Intune]], [[Microsoft Configuration Manager]]) which lives under the Security/EMS suite.

### Configuration Manager — split off, not part of System Center anymore

**[[Microsoft Configuration Manager|Configuration Manager (formerly SCCM)]]** was the sixth System Center component until 2020, when Microsoft renamed it to Microsoft Endpoint Configuration Manager (briefly), then to Microsoft Configuration Manager, and moved its licensing to **[[Microsoft Intune|Intune Plan 1]] entitlement**. Customers with EMS E3/E5, M365 E3/E5/F1/F3, M365 Business Premium, or standalone Intune already have Configuration Manager use rights — **System Center licenses no longer cover Configuration Manager**, and Configuration Manager licenses no longer cover anything in this note.

The "SCCM" name still appears in customer tickets, vendor docs, and Microsoft articles dating back to 2007. All four names (SMS, SCCM, MECM, MCM) refer to the same product line. **If a customer says "we use SCCM," that's [[Microsoft Configuration Manager]], not System Center.**

### Lifecycle and supported versions

| Release | GA | Mainstream end | Extended end | Notes |
|---|---|---|---|---|
| **System Center 2025** | Nov 2024 | Jan 2030 | Jan 2035 | Current LTSC. SCOM HTML5 console, Azure Monitor Managed Prometheus integration, SCVMM Azure Local management, Azure Arc-projected monitoring. |
| **System Center 2022** | Apr 2022 | Apr 2027 | Apr 2032 | Most-deployed current release. |
| **System Center 2019** | Mar 2019 | Apr 2024 | Apr 2029 | In extended support; security updates only. |
| **System Center 2016** | Oct 2016 | Jan 2022 | Jan 2027 | In extended support; ESU not available. |
| **System Center 2012 R2 / earlier** | retired | retired | various | Past extended support. Any deployment is unsupported. |

System Center has **no paid ESU offering** — once extended support ends, that's the cliff. Plan migrations off 2016 before Jan 2027 and off 2019 before Apr 2029.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **System Center** (this note) | On-prem datacenter-management suite for Windows Server estates — 5 components, one per-core license | [[Microsoft Configuration Manager]] | Configuration Manager **split off in 2020** and is now licensed via [[Microsoft Intune|Intune Plan 1]]. System Center 2025 does **not** include or grant rights to Configuration Manager. |
| **[[Microsoft Configuration Manager]] (SCCM / MECM / MCM)** | On-prem endpoint and server configuration management; OS deployment, patching, software distribution | System Center | Was the 6th component until 2020. Now licensed via Intune entitlement, not via System Center. Customer tickets and vendor docs still call it "SCCM" — translate accordingly. |
| **[[Microsoft Intune]]** | Cloud endpoint management for Windows / macOS / iOS / Android | System Center | Intune is **cloud-native endpoint management**; System Center is **on-prem datacenter management**. Different scope (endpoints vs servers + datacenter fabric), different deployment model (cloud vs on-prem), different licensing parentage (Intune Plan 1 vs Server). They co-exist in most enterprises. |
| **[[Azure Monitor]]** | Cloud-native monitoring, metrics, and logging for Azure, Arc-enrolled, and on-prem resources | [[System Center Operations Manager\|SCOM]] | Azure Monitor is Microsoft's **modern direction** for monitoring — cloud-billed, managed-Prometheus-compatible, integrated with Defender for Cloud and Sentinel. SCOM remains the answer for **air-gapped, on-prem-only, management-pack-dependent** monitoring. SCOM Managed Instance bridges the two (Azure-hosted SCOM with management-pack continuity). |
| **[[Azure Local]]** | Hyperconverged-infrastructure platform built on Windows Server Datacenter: Azure Edition | [[System Center Virtual Machine Manager\|SCVMM]] | Azure Local is **Microsoft-operated HCI** (managed update orchestration, Azure-billed consumption, Arc-native management). SCVMM is **customer-operated Hyper-V fabric management** with VMware-host support. Azure Local is the modern direction for new HCI builds; SCVMM remains relevant for self-operated multi-fabric (Hyper-V + VMware) estates. |
| **[[Azure Backup]]** | Cloud-native backup service for Azure VMs, on-prem servers, SQL Server, Exchange, file shares | [[System Center Data Protection Manager\|SCDPM]] | Azure Backup is **cloud-billed, agent-based** with no on-prem backup server required. SCDPM is **on-prem, SQL-Server-backed, customer-operated** with disk-to-disk-to-tape lineage. SCDPM can target Azure as a long-term retention tier (DPM → Azure Backup), bridging the two. |
| **[[Azure Automation]]** | Cloud runbook automation, configuration management, update management | [[System Center Orchestrator\|SCO]] | Azure Automation is **cloud-native PowerShell / Python runbook orchestration**. SCO is **on-prem graphical runbook designer** with integration packs for Windows-stack systems. Microsoft has pointed at Azure Automation as the modern path for over half a decade — SCO remains in the SC SKU but receives no meaningful new investment. |
| **ServiceNow / Jira Service Management** | Enterprise ITSM platforms | [[System Center Service Manager\|SCSM]] | Industry-standard ITSM in 2026 is ServiceNow (enterprise) or Jira Service Management (mid-market). SCSM ships in System Center 2025 but Microsoft has not invested in it meaningfully since ~2017 — customers building net-new ITSM should evaluate ServiceNow or a Power Platform-built service desk instead. |

**Rule of thumb:** System Center is for **on-prem Windows Server estates** that need monitoring, virtualization fabric management, backup, ITSM, or runbook automation **without a hard cloud dependency**. Customers who can land on Azure-side cloud equivalents ([[Azure Monitor]], [[Azure Local]], [[Azure Backup]], ServiceNow, [[Azure Automation]]) are usually better served there. System Center remains the answer for **air-gapped, sovereignty-constrained, deeply-customized, or paid-for-on-prem-infrastructure** customers.

## Architecture and deployment

- **Components install and operate independently** — most customers run a subset, not the full five. Common patterns: SCOM-only (monitoring shop), SCOM + SCVMM (Hyper-V estate), SCOM + SCVMM + SCDPM (full datacenter ops), the full five (legacy enterprise SCSM-anchored shops).
- **All components require [[SQL Server]]** — Standard edition is sufficient for most components; Enterprise needed at scale or for SCOM data-warehouse retention. The SQL Server license is **separate from the System Center license** and counts as a real cost-center on top of the SC SKU.
- **All components run on [[Windows Server]]** — typically a domain-joined Standard or Datacenter VM. The SC management server itself is licensed as one of the managed OSEs under SC Standard/Datacenter math.
- **Operations Manager** uses a **management group** (one or more management servers + an operational SQL DB + a data-warehouse SQL DB) and pulls health data from agents on Windows / Linux / network devices via management packs.
- **Virtual Machine Manager** sits at the top of a Hyper-V fabric, managing hosts, clusters, logical networks, storage classifications, and library shares; supports VMware ESXi as a managed fabric (read + limited write).
- **Data Protection Manager** runs as a backup server with attached disk pools (DPM disks) plus optional tape and Azure Backup Vault as long-term retention tiers.
- **Service Manager** runs a primary management server, a data warehouse, a self-service portal, and Cireson-style third-party portals; deeply integrated with SCOM (incident-from-alert), SCCM/MCM (CMDB ingestion), and AD (user/group sync).
- **Orchestrator** runs a management server with runbook designer + runbook server workers; runbooks are graphical workflows with PowerShell, .NET, and integration-pack activities.

Most components support **highly available management servers** (clustered or load-balanced) for production deployments. Backup-of-the-management-system is a separate planning exercise from backup-of-customer-data — SCDPM doesn't back itself up, and SCOM management groups need their own DR story.

## Licensing and prerequisites

System Center uses the **same per-core licensing model as [[Windows Server]]** — by design, so the math is portable across customer environments:

- **Per-core licensing** with a **16-core minimum per server** and **8-core minimum per processor**. Both Standard and Datacenter follow this model.
- **Standard** grants **2 managed OSEs (Operating System Environments) per licensed core pair** — each OSE counts whether it's a physical host or a virtual machine being monitored / virtualized / backed up / ticketed / automated by a System Center component. License-stacking allowed: 8× Standard licenses on one host = 16 OSEs.
- **Datacenter** grants **unlimited managed OSEs per licensed core pair** — the dense-virtualization / large-fleet edition. Above ~8 OSEs per host, Datacenter's flat per-core math beats Standard's stacking math.
- **Editions are not interchangeable post-purchase** — moving Standard to Datacenter is a separate purchase, or a Software Assurance step-up if SA is current.
- **Server ML included** — the Server Management License entitling System Center to manage **server-OS workloads** ships bundled with the SC Standard / Datacenter license. No separate Server ML purchase required.
- **Client ML separately licensed** — managing **client-OS endpoints** (Windows 11, macOS, iOS, Android) with SCOM, SCSM, or SCO requires per-device or per-user **Client Management Licenses (CML)**. Uncommon outside large enterprises with custom SCSM ticketing or SCOM client-OS monitoring; most customers manage clients via [[Microsoft Intune]] / [[Microsoft Configuration Manager]] instead.
- **Software Assurance** — optional; required for new-version upgrade rights between major releases (2019 → 2022 → 2025), Step-up SKU from Standard to Datacenter without repurchase, and License Mobility through SA for moving licenses between data centers within 90 days.
- **No subscription / PAYG path** — unlike Windows Server and SQL Server, System Center is **perpetual-only**. There is no "System Center subscription via Azure Arc" or per-month CSP option as of April 2026.
- **License notes** — see [[System Center Standard]] and [[System Center Datacenter]] for SKU-specific pricing, edition selection logic, and Management License math.

## Where it surfaces

- **Operations Manager Console** (legacy MMC) and **HTML5 web console** *(2025)* — operational dashboards, alerts, performance views, distributed application views
- **Virtual Machine Manager Console** — Hyper-V / VMware fabric management; library shares, networking, host groups
- **Data Protection Manager Console** — protection groups, recovery wizards, recovery points, Azure Backup integration
- **Service Manager Console** + self-service portal — incident, change, problem, release management; CMDB browsing
- **Orchestrator Runbook Designer** — graphical runbook authoring; runbook server status; integration-pack management
- **PowerShell modules** — `OperationsManager`, `VirtualMachineManager`, `DataProtectionManager`, `SMLets` (community SCSM), `OrchestratorServiceModule`. Production scripting surface for automation against System Center.
- **[[Azure Arc]]** — projects on-prem Windows Server estates into Azure for Defender for Servers, Azure Monitor, Update Manager. Doesn't replace System Center monitoring/backup/automation but reduces the surface area customers reach for SC for.
- **SCOM Managed Instance** (preview / GA varies by region) — Azure-hosted Operations Manager for customers wanting to retire on-prem SCOM management groups while retaining management-pack continuity.

## Recommended companions

- **[[Windows Server Standard]] / [[Windows Server Datacenter]]** — every System Center management server runs on Windows Server; the OS license is a separate line item from the SC license.
- **[[SQL Server]]** — required back-end for every SC component. Standard sufficient for small / mid-market; Enterprise for SCOM at scale or for long data-warehouse retention windows. Consumes its own per-core licensing.
- **[[Azure Arc]]** — projects on-prem Windows Server into Azure for Defender for Servers, Update Manager, Azure Policy, Azure Monitor; complements (doesn't replace) System Center for cloud-management overlay.
- **[[Azure Monitor]]** — modern monitoring layer; can ingest from SCOM via the SCOM-Azure-Monitor connector for hybrid customers building a unified monitoring plane.
- **[[Azure Backup]]** — long-term retention tier for SCDPM (DPM → Azure Backup Vault); the standard 2026 pattern for offsite retention without tape.
- **[[Azure Local]]** — modern HCI alternative to self-operated Hyper-V + SCVMM clusters. Doesn't replace SCVMM in customer-operated fabrics but is the direction Microsoft pushes new HCI builds.
- **[[Microsoft Defender for Cloud]] + Defender for Servers** — server posture and threat detection across Azure, Arc, AWS, GCP. Doesn't overlap with System Center monitoring; runs alongside.
- **ServiceNow / Power Platform** — modern ITSM alternatives to SCSM; common in enterprises that have already pulled SCSM out of production.
- **[[Azure Automation]]** — cloud runbook automation; the modern alternative to SCO for net-new automation work.

## VAR positioning

- **System Center is "still selling, slow burn" in 2026.** Microsoft hasn't end-of-lifed it, ships annual updates with the LTSC release, and continues to invest meaningfully in **SCOM and SCVMM**. **SCSM and SCO are maintenance-mode** — Microsoft has been pointing at ServiceNow / Power Platform (for ITSM) and Azure Automation (for runbook automation) as the modern paths since ~2017. **Don't position System Center as a future-forward platform**; position it as the right tool for **on-prem Windows Server estates with no cloud connectivity, regulated / sovereignty-constrained workloads, or deep management-pack / runbook investments**.
- **Lifecycle pressure mirrors Windows Server.** System Center 2016 mainstream support ended Jan 2022; extended ends **Jan 2027** with no paid ESU. System Center 2019 entered extended support April 2024. Customers running 2016 face a forced decision before Jan 2027: **upgrade to 2022 or 2025**, **migrate components to cloud equivalents** (Azure Monitor for SCOM, Azure Backup for DPM, Azure Local for SCVMM, Azure Automation for SCO, ServiceNow for SCSM), or **decommission components no longer load-bearing**. Always raise lifecycle in conversations with customers running System Center 2016 or older — there's a quote in it.
- **Edition selection mirrors Windows Server math.** Standard wins under ~8 managed OSEs per host; Datacenter wins above. **The 16-core minimum applies regardless of edition** — small SC management servers running on 8-core hosts still pay the 16-core floor. Reflexive Standard quotes on dense Hyper-V hosts cost the customer money on consolidation projects; reflexive Datacenter quotes on small SCOM-only deployments overcharge.
- **SQL Server is the hidden cost-center.** Every System Center component requires SQL Server, and customers frequently miss this line item in TCO conversations. **Operations Manager at scale needs SQL Server Enterprise** for the data warehouse partition-table parallelism — a real cost adder ($15K+ per 2-core pack vs $4K for Standard). **Always model the SQL Server cost alongside the SC license** in any new System Center quote.
- **Configuration Manager confusion is the #1 sales-conversation trap.** Customers say "we run System Center" and mean "we run SCCM" — Configuration Manager hasn't been part of System Center since 2020. **Diagnose what the customer actually runs before quoting**: SCCM/MECM/MCM is licensed via Intune Plan 1 (and is a separate sales conversation); SCOM/SCVMM/SCDPM/SCSM/SCO are licensed via System Center Standard/Datacenter. Quoting System Center to a Configuration-Manager-only customer is wrong; quoting Intune to a SCOM-only customer is wrong.
- **Cloud-equivalent migration paths are the modernization story.** For each SC component, Microsoft has a cloud equivalent: SCOM → [[Azure Monitor]] (or SCOM Managed Instance for management-pack continuity); SCVMM → [[Azure Local]] (Microsoft-operated HCI); SCDPM → [[Azure Backup]]; SCSM → ServiceNow / Power Platform; SCO → [[Azure Automation]]. **The realistic 2026 migration is component-by-component, not a wholesale System Center retirement** — most enterprises will retire SCSM and SCO first, keep SCOM and SCVMM, and move SCDPM to Azure Backup over a multi-year horizon.
- **SCOM has a real role for air-gapped and management-pack-dependent customers.** Defense, intelligence, regulated-industry, and large-ISV customers with deep management-pack investments (third-party MPs for vendor hardware, custom MPs for in-house apps) cannot easily move to Azure Monitor — the management-pack ecosystem is SCOM-specific. SCOM 2025's modernized HTML5 console, Azure Monitor Managed Prometheus integration, and Linux monitoring improvements keep it credible for these customers. **Don't push these customers off SCOM reflexively.**
- **SCVMM remains the answer for Hyper-V + VMware mixed fabrics.** [[Azure Local]] is Microsoft's preferred-direction HCI, but it's Hyper-V-only and Microsoft-operated. Customers self-operating mixed Hyper-V + VMware estates (common during VMware-conversion programs in the wake of Broadcom pricing) still need SCVMM as the management plane. **Pair SCVMM with [[Windows Server Datacenter]] for densely-virtualized customer-operated HCI builds.**
- **SCDPM-to-Azure-Backup is the active modernization conversation.** SCDPM remains GA but receives slow investment; **[[Azure Backup]]** is Microsoft's modern direction. Most realistic 2026 customers run SCDPM with **Azure Backup Vault as the long-term retention tier** (eliminating tape) as an interim step, then evaluate full SCDPM-to-Azure-Backup migration once on-prem retention requirements drop.
- **SCSM and SCO are de-investment conversations.** Customers running net-new SCSM or SCO in 2026 are doing it wrong — push them at ServiceNow / Power Platform (SCSM replacement) and [[Azure Automation]] / Power Automate / Ansible / Terraform (SCO replacement). Customers with deep existing SCSM customizations or complex SCO runbooks face real migration cost; **plan multi-year wind-downs, not rip-and-replace projects**.
- **No subscription option is a real customer constraint.** Unlike Windows Server and SQL Server, System Center has no PAYG / per-month CSP path — perpetual-only with optional Software Assurance. Customers wanting OPEX billing for management workloads have to look at cloud equivalents ([[Azure Monitor]], [[Azure Backup]], [[Azure Automation]]) or third-party SaaS alternatives. This is a real friction point for OPEX-mandate enterprises.
- **Competitive landscape (by component):**
  - **Monitoring (vs SCOM):** Datadog, Dynatrace, New Relic, Splunk Observability — modern SaaS APM/observability; win on cloud-native breadth and ease of use; lose on air-gapped, on-prem-only, deep-Windows-stack monitoring depth. Open-source alternatives (Zabbix, Nagios, Prometheus + Grafana) are common in Linux-heavy / cost-sensitive shops.
  - **Virtualization fabric management (vs SCVMM):** VMware vCenter (Broadcom) — the long-standing competitor for VMware estates; SCVMM positions as the **multi-fabric** option (Hyper-V primary, VMware secondary). Nutanix Prism — competes for HCI-shop fabric management.
  - **Backup (vs SCDPM):** Veeam, Commvault, Rubrik, Cohesity — the modern enterprise backup market. Veeam is the dominant Hyper-V backup competitor; Commvault and Rubrik retain enterprise share. Most customers running SCDPM also run a third-party backup product alongside; **few enterprises are SCDPM-only in 2026**.
  - **ITSM (vs SCSM):** ServiceNow (enterprise), Jira Service Management (mid-market), Freshservice, Cherwell — the active ITSM market. SCSM has lost essentially all greenfield share to ServiceNow.
  - **Runbook automation (vs SCO):** [[Azure Automation]], Power Automate, Ansible, Terraform, GitHub Actions, Rundeck. SCO retains share only in legacy on-prem-anchored automation estates with deep integration-pack investments.
- **Position vs Azure cloud equivalents:** for **net-new monitoring / backup / automation** workloads in 2026, lead with Azure-side equivalents (Azure Monitor, Azure Backup, Azure Automation) — they're cheaper to operate, get continuous Microsoft investment, and integrate with Defender for Cloud and Microsoft Sentinel. **System Center is the answer when the customer has on-prem-bound workloads, sovereignty constraints, or paid-for SC infrastructure they're amortizing** — not the default for any greenfield datacenter-management need.

## Related

- [[Windows Server]] — the underlying server OS for every System Center component; SC management servers run on Windows Server domain-joined hosts
- [[Windows Server Standard]] / [[Windows Server Datacenter]] — the per-core OS license under each SC management server
- [[SQL Server]] — required back-end for every SC component; separate license cost
- [[Microsoft Configuration Manager]] — split off from System Center in 2020; now licensed via [[Microsoft Intune|Intune Plan 1]], not via System Center
- [[Azure Arc]] — projects on-prem Windows Server into Azure for unified management; complements (doesn't replace) System Center
- [[Azure Monitor]] — modern monitoring layer; alternative to SCOM for cloud-leaning customers
- [[Azure Local]] — Microsoft-operated HCI; alternative to self-operated Hyper-V + SCVMM clusters
- [[Active Directory]] — domain-joined SC management servers are the standard production posture

## External links

- [System Center documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/system-center/)
- [What's new in System Center 2025 (Microsoft Learn)](https://learn.microsoft.com/en-us/system-center/scom/whats-new-in-om?view=sc-om-2025)
- [System Center 2025 lifecycle (Microsoft Learn)](https://learn.microsoft.com/en-us/lifecycle/products/system-center-2025)
- [System Center licensing data sheet (Microsoft)](https://www.microsoft.com/licensing/docs/view/System-Center)
- [System Center pricing (Microsoft)](https://www.microsoft.com/en-us/cloud-platform/system-center-pricing)
