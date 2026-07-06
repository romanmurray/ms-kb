---
type: license
suite: Server
sku-family: Windows Server
price-usd: 1176.00
billing: per-16-core-license
seat-cap: 16-core minimum per server, 8-core minimum per processor
aliases: [Windows Server 2025 Standard, Windows Server 2022 Standard, WS Standard, WS2025 Standard]
includes-products:
  - "[[Active Directory]]"
compatible-addons:
  - "[[Microsoft Defender for Business Servers]]"
  - "[[Azure Hybrid Benefit]]"
  - "[[RDS User CAL]]"
  - "[[RDS Device CAL]]"
step-up:
  - "[[Windows Server Datacenter]]"
best-for-roles:
  - "[[IT Administrator]]"
tags: [license, server, on-prem, windows-server]
url: https://www.microsoft.com/en-us/windows-server/pricing
---

# Windows Server Standard

> The default Windows Server edition for traditional and lightly-virtualized on-prem workloads. Per-core licensing with a **16-core minimum**, **2 virtual OSEs** per licensed core pair, separate User or Device CALs required. Windows Server 2025 Standard MSRP: **$1,176 per 16-core license** (Open NL ERP reference). Datacenter step-up at ~6× the per-core price unlocks unlimited VMs, Storage Spaces Direct, and SDN — the break-even is around 8 VMs per host.

**Price:** $1,176 USD MSRP per 16-core license — Open NL ERP reference; actual pricing varies by program (EA, MCA-E, CSP, Open Value).
**Per-core math:** ~$73.50 list per core × 16-core minimum = $1,176 floor per server. Add 2-core packs above 16 cores.
**Subscription path:** Pay-as-you-go via [[Azure Arc]] — **$33.58 / core / month** or **$0.046 / core / hour** (Microsoft-billed; available with Arc-enrolled hosts running 2022 or 2025 Standard or Datacenter).
**CALs (separate purchase):** Windows Server User CAL **or** Device CAL — ~$45 list per CAL (one CAL per user **or** one CAL per device that accesses the server). External Connector license replaces CALs for high-volume external-user scenarios.
**Channels:** CSP/NCE, MPSA, EA (+EAS, SCE), MCA-E, OVOVS, Web Direct (PAYG via [[Azure Arc]] only). Per Product Terms April 2026 — sales-closed programs (OL, S/S+) carry only legacy / CAL-only line items for Windows Server, not 2025 perpetuals.
**Editions of Windows Server Standard in support:** 2025 (current LTSC, GA Nov 2024), 2022 (most-deployed; mainstream support until Oct 2026), 2019 (extended support, security-only), 2016 (extended support, ESU eligibility narrowing).

## VAR positioning

- **Edition selection — when Standard wins.** Standard is the right edition under ~8 VMs per host. Each licensed core pair grants **2 virtual OSEs**, so the 16-core minimum gives 16 VMs only if the customer **stacks** the license 8× on the same host. Above ~8 VMs per host, [[Windows Server Datacenter|Datacenter]]'s flat per-core math beats the stacking math. Customers running 1–4 VMs, traditional file/print/[[Active Directory|AD]]/IIS roles, or Azure-IaaS-bound migrations belong on Standard. Above 8 VMs, model both editions side-by-side — reflexively quoting Standard on dense Hyper-V hosts costs the customer money.
- **Lifecycle pressure is the #1 conversation driver.** Windows Server 2012/R2 ESU on-prem ends Oct 2026; 2016 mainstream support ended Jan 2022 with ESU narrowing each year; 2019 entered extended support Jan 2024. Customers running 2012/R2 face migrate-to-Azure-VMs (free ESU through Oct 2026), upgrade-to-2022/2025, or pay escalating ESU. **Always raise lifecycle in any conversation with a customer running 2016 or older** — there's a quote in it.
- **[[Azure Hybrid Benefit]] on Standard is the migration lever.** Customers with active Software Assurance on Standard core licenses can apply them to Azure VMs running Windows Server (1:1 core-for-core). Cuts the OS-license portion of the Azure VM bill — typically 40–50% of the compute meter. Stack with [[Azure Reservations]] for compounding savings (~80% combined on Windows VMs). Quote AHB explicitly on every Windows Azure migration. Note: Standard cores applied to Azure VMs follow the same 2-VM-rights-per-pair math as on-prem.
- **CAL economics are invisible and frequently miscounted.** A 200-user customer running file/print + AD on Windows Server needs 200 User CALs (or 200 Device CALs) — separate from the per-core OS license. CALs aren't on the Azure bill; they're on the customer's volume-licensing contract from years ago, often forgotten in TCO conversations. Reconcile CAL counts during any new server-licensing review. Common audit exposure.
- **2025-edition Standard is meaningfully more capable than 2022.** Windows Server 2025 Standard now includes **SMB over QUIC** (was Datacenter: Azure Edition-only in 2022) and **GPU partitioning** for standalone hosts. **Hotpatching** is available on 2025 Standard via [[Azure Arc]]-billed subscription (was Azure Edition-only in 2022). For customers asking about hotpatching at scale on traditional servers, 2025 Standard + Arc subscription is the new path — no Datacenter or Azure Edition required. Reframe legacy quotes that pushed Datacenter for hotpatching alone.
- **What [[Windows Server Datacenter|Datacenter]] still gets you (vs Standard 2025):** Storage Spaces Direct (HCI clustering), Network Controller / Software-Defined Networking, Host Guardian Hyper-V Support (Shielded VMs hosting), clustered GPU partitioning, and unlimited virtual OSEs per licensed core pair. If the customer doesn't need any of those, Standard is the right answer in 2026.
- **Subscription via [[Azure Arc]] is the modern OPEX path.** Per-core monthly billing through CSP / MCA / Azure ($33.58/core/month or $0.046/core/hour PAYG). No SA needed; AHB-equivalent rights while subscription is active. Best for customers who want OPEX, are running short-term workloads, or don't carry Software Assurance. Doesn't replace perpetual + SA for long-lived datacenter estates — model both for any conversion conversation.
- **Hyper-V is undermarketed.** Standard includes the Hyper-V role at no extra cost — most VMware customers don't realize they're already paying for an alternative hypervisor with their Windows Server licenses. Broadcom-VMware pricing has driven Hyper-V re-evaluations across the mid-market and enterprise. Pair Standard + Hyper-V + Windows Admin Center for traditional deployments, or push to [[Windows Server Datacenter|Datacenter]] / [[Azure Local]] for HCI patterns.
- **Don't quote Standard for net-new general-purpose Linux or container workloads.** Linux on Azure VMs / AKS / Container Apps is cheaper and more idiomatic for greenfield. Windows Server economics favor [[Active Directory|AD]]-bound infrastructure, IIS/.NET, SQL Server, Exchange, SharePoint, and RDS — workloads with a Windows-OS dependency.
- **Competitive landscape:**
  - **Linux distributions (RHEL, Ubuntu Server, SUSE, Rocky, AlmaLinux)** — dominate in greenfield, web, and container infrastructure. Standard wins where customer has Windows-bound workloads.
  - **AWS Windows Server license-included EC2** — competes against Azure VMs + AHB. Azure typically wins on Windows + SQL workloads with active SA; AWS wins where customer has no SA or wants pure consumption. Lead with the AHB math.
  - **VMware ESXi on customer hardware** — competes with Hyper-V at the hypervisor layer. Post-Broadcom pricing has driven Hyper-V conversations across mid-market. Standard's Hyper-V role is paid-for; VMware ESXi is a separate license.

## Step-up paths

- ⬆ [[Windows Server Datacenter]] — when host density exceeds ~8 VMs per server, when the customer needs Storage Spaces Direct (HCI), Network Controller (SDN), Shielded VMs hosting, clustered GPU partitioning, or unlimited virtual OSEs per licensed pair. With active Software Assurance the move is a step-up SKU; without SA it's a repurchase at the Datacenter price.

## Compatible add-ons

- 🎫 [[Microsoft Defender for Business Servers]] — SMB-tier endpoint protection for Windows / Linux servers ($3 / server / month). Hard cap of 60 server licenses per tenant; requires [[Microsoft 365 Business Premium]] or [[Microsoft Defender for Business]] standalone. Above 60 servers, move to enterprise [[Microsoft Defender for Endpoint]] Plan 1 / Plan 2.
- 🎫 [[Azure Hybrid Benefit]] — apply on-prem Standard licenses with active Software Assurance (or active Windows Server subscription) to Azure VMs running Windows Server. Not a separate SKU; a benefit unlocked by SA.
- 🎫 [[RDS User CAL]] / [[RDS Device CAL]] — required *on top of* the base Windows Server CAL for any session-based [[Remote Desktop Services|Remote Desktop]] / RemoteApp delivery. Per-user or per-device, not interchangeable post-purchase.
- 🎫 External Connector license — alternative to CALs for high-volume external or anonymous-user scenarios (customer-facing portals, public-facing AD FS). Per-server license covering all unauthenticated external users.
- 🎫 Software Assurance — optional on perpetual licenses; enables AHB, Datacenter step-up rights, new-version upgrade rights, and "Windows Server Management enabled by Azure Arc" benefits (Update Manager, Machine Config, Site Recovery configuration). Typically purchased alongside the perpetual license. (Concept note coming in Batch S8.)

## Includes (products)

- [[Active Directory]] — AD DS / AD CS / AD FS / AD LDS / AD RMS roles ship with the OS. Domain controllers run on Windows Server (Standard or Datacenter).

## Includes (key features)

- **Hyper-V** — Type-1 hypervisor; foundation for on-prem virtualization. Standard grants **2 virtual OSEs per licensed core pair** (license stacking required for higher density).
- **Failover Clustering** — high-availability for SQL Server, Hyper-V, file shares, and generic services.
- **File and Storage Services** — SMB file shares, DFS Namespaces, DFS Replication, Storage Spaces (software-defined storage), Storage Replica (block-level replication), Data Deduplication, Storage Migration Service.
- **Web Server (IIS)** — hosts ASP.NET, .NET Framework, and modern .NET via the ASP.NET Core Module.
- **DNS / DHCP / Network Policy and Access Services** — core network infrastructure roles.
- **SMB over QUIC** *(2025 Standard)* — TCP-port-443 SMB without VPN. Was Datacenter: Azure Edition-only in 2022.
- **GPU partitioning** *(2025 Standard, standalone hosts only)* — assign GPU slices to multiple VMs on a single host. Clustered GPU partitioning requires Datacenter.
- **Hotpatching** *(2025 Standard, Azure Arc subscription billed)* — security updates without reboot. Was Azure Edition-only in 2022; now reachable from Standard via Arc-billed subscription.
- **Windows Subsystem for Linux** — run Linux distributions inside Windows Server.
- **Built-in security and management** — BitLocker, Defender Antivirus, Volume Shadow Copy, Windows Server Backup, Windows Admin Center, Group Policy.
- **Windows Server Management enabled by Azure Arc** *(with active SA or active subscription)* — Azure Update Manager, Change Tracking, Machine Configuration, Azure Site Recovery configuration projected through Arc.

### Datacenter-only (not in Standard 2025)

- **Storage Spaces Direct (S2D)** — HCI clustering; the foundation under Azure Local.
- **Network Controller / Software-Defined Networking** — programmable virtual networks.
- **Host Guardian Hyper-V Support** — host-side requirements for Shielded VMs.
- **Clustered GPU partitioning** — Standard 2025 supports standalone GPU partitioning only.
- **Unlimited virtual OSEs per licensed core pair** — Standard grants 2 virtual OSEs per pair; Datacenter is unlimited.

## Best for

- Roles: [[IT Administrator]]
- Workload patterns: traditional file/print, [[Active Directory]] domain controllers, IIS / .NET application hosts, RDS session hosts (with RDS CALs), small-to-medium SQL Server deployments on Windows, lightly-virtualized Hyper-V hosts (≤8 VMs), Azure VMs running Windows Server with [[Azure Hybrid Benefit]] applied.
- Customer profiles: traditional-IT shops with Microsoft-stack workloads; SMB / mid-market without HCI requirements; cloud-migrating customers with active SA looking to apply [[Azure Hybrid Benefit|AHB]].

## External links

- [Windows Server pricing (Microsoft)](https://www.microsoft.com/en-us/windows-server/pricing)
- [Windows Server editions comparison (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/get-started/editions-comparison)
- [Windows Server 2025 — what's new (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-windows-server-2025)
- [Windows Server lifecycle (Microsoft Learn)](https://learn.microsoft.com/en-us/lifecycle/products/windows-server)
- [Azure Hybrid Benefit for Windows Server (Microsoft)](https://azure.microsoft.com/en-us/pricing/hybrid-benefit/)
- [Windows Server Management enabled by Azure Arc (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/azure-arc/servers/windows-server-management-overview)
