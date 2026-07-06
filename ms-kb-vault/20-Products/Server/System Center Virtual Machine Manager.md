---
type: product
suite: Server
category: virtualization-management
status: ga
pillars: [Server]
deployment-model: [on-prem, hybrid]
in-skus: [System-Center-Datacenter, System-Center-Standard]
aliases: [SCVMM, VMM, Virtual Machine Manager, MSCVMM, VMM 2025, VMM 2022]
part-of:
  - "[[System Center]]"
  - "[[System Center Standard]]"
  - "[[System Center Datacenter]]"
related:
  - "[[System Center]]"
  - "[[System Center Standard]]"
  - "[[System Center Datacenter]]"
  - "[[Windows Server]]"
  - "[[Windows Server Datacenter]]"
  - "[[SQL Server]]"
  - "[[Azure Local]]"
  - "[[Azure Arc]]"
  - "[[Active Directory]]"
tags: [product, server, on-prem, system-center, virtualization]
url: https://learn.microsoft.com/en-us/system-center/vmm/
---

# System Center Virtual Machine Manager

> **The virtualization-fabric management component of [[System Center]]** — centralized management of [[Windows Server]] Hyper-V hosts, clusters, logical networks, storage classifications, and library shares; with **read + limited-write management of VMware ESXi fabrics** for mixed-hypervisor estates. Actively developed; **VMM 2025 (GA November 2024)** added [[Azure Local]] cluster management improvements, modernized networking, and improved Linux guest support. Licensed under [[System Center Standard]] (2 managed OSEs per licensed core pair) or [[System Center Datacenter]] (unlimited). Microsoft's preferred-direction modern HCI is [[Azure Local]] (Microsoft-operated), but VMM remains **the answer for self-operated multi-hypervisor estates** — particularly customers running mixed Hyper-V + VMware fabrics in the wake of Broadcom-VMware pricing.

## What it is

A VMM management server sits at the top of one or more **host groups** (logical groupings of Hyper-V or VMware hosts) and manages:

- **Hosts and clusters** — Hyper-V hosts (single or clustered), Hyper-V failover clusters, [[Azure Local]] clusters, VMware ESXi hosts (read + limited write via vCenter integration).
- **Logical networks** — abstracted network definitions that decouple VM network configuration from physical network topology; supports VLANs, VXLAN overlays, and Network Controller-managed SDN.
- **Storage classifications** — Gold / Silver / Bronze tiers backed by file shares, block storage, or Storage Spaces Direct pools.
- **Library shares** — centralized repositories for VHDs, ISOs, VM templates, service templates, and PowerShell-driven scripted deployments.
- **VM templates and service templates** — reusable VM definitions; service templates orchestrate multi-VM application stacks.
- **Bare-metal provisioning** — discover and image new Hyper-V hosts via PXE / WinPE / unattended setup; the path for greenfield Hyper-V cluster builds.

VMM is the management plane; the workload plane is Hyper-V (or VMware) running underneath. **VMM doesn't add hypervisor capabilities** — it adds a centralized management surface and provisioning automation across many hosts.

## Part of

- ⬆ Suite: [[System Center]] (the datacenter-management suite — VMM is one of five components)
- 🎫 Licensed via [[System Center Standard]] (2 managed OSEs per licensed core pair) or [[System Center Datacenter]] (unlimited managed OSEs)
- 🏢 Server ML included with the SC license

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **SCVMM** (this note) | Centralized Hyper-V (and limited VMware) fabric management; on-prem, customer-operated | [[Azure Local]] | [[Azure Local]] is **Microsoft-operated HCI** (managed update orchestration, Azure-billed consumption, Arc-native management) running Windows Server Datacenter: Azure Edition. SCVMM is **customer-operated multi-fabric management** with VMware-host support. Different operational models — Azure Local is "Microsoft runs the platform"; SCVMM is "you run the platform." |
| **[[Azure Local]]** | Microsoft-operated hyperconverged-infrastructure platform | SCVMM | Microsoft's preferred-direction modern HCI for net-new builds. Hyper-V-only (no VMware support); Azure-Arc-native; Microsoft-managed update orchestration. Doesn't replace SCVMM in customer-operated multi-fabric estates. |
| **Windows Admin Center (WAC)** | Modern browser-based admin pane for [[Windows Server]] | SCVMM | WAC is a **lighter-weight admin tool** for managing individual Windows Servers, clusters, and Azure Local. **Doesn't manage VMware**, doesn't have VMM's fabric abstractions (logical networks, storage classifications, library shares), doesn't orchestrate bare-metal provisioning. WAC + Azure Arc covers many lighter SCVMM scenarios; SCVMM remains the answer for fabric-scale management. |
| **VMware vCenter (Broadcom)** | The VMware-native fabric management server | SCVMM | vCenter is the **production VMware admin plane**. SCVMM can read from and (with limits) write to VMware via vCenter integration but is not a vCenter replacement. Customers running VMware-only estates use vCenter; SCVMM enters the picture when the customer has Hyper-V (primary) + VMware (secondary). |
| **Hyper-V Manager (MMC)** | Per-host Hyper-V admin GUI | SCVMM | Hyper-V Manager manages **a single host or a small set of hosts**. SCVMM is the answer at fabric scale (dozens to hundreds of hosts, clusters, multi-site). Don't try to manage a fabric from Hyper-V Manager; don't deploy SCVMM for a 2-host shop. |
| **PowerShell `Hyper-V` module** | Direct PowerShell control of Hyper-V hosts | SCVMM | Same scope as Hyper-V Manager (per-host or scripted-multi-host). SCVMM adds the orchestration layer that ad-hoc PowerShell scripts replicate poorly at scale. |

**Rule of thumb:** SCVMM is the answer when the customer has **fabric-scale Hyper-V infrastructure (especially mixed Hyper-V + VMware), needs bare-metal host provisioning automation, or has deep service-template-driven application provisioning**. For Hyper-V-only customers building net-new HCI, [[Azure Local]] is the modern direction; for small Hyper-V deployments, Windows Admin Center + Hyper-V Manager + PowerShell is sufficient.

## Architecture and deployment

- **VMM management server** — the core service; runs on [[Windows Server]] (typically clustered for HA in production), backed by [[SQL Server]] (Standard usually sufficient).
- **VMM library** — file share for VHDs, ISOs, templates, scripts; centralized asset repository.
- **Self-service portal** — App Controller (deprecated; replaced by Azure-based self-service patterns) historically provided self-service VM provisioning.
- **VMware integration** — read + limited-write management of vCenter-managed ESXi hosts; covers basic VM lifecycle, host inventory, network/storage visibility. Doesn't replace vCenter for advanced VMware operations.
- **[[Azure Local]] integration** — VMM 2025 added improved cluster lifecycle management for Azure Local instances.
- **Network Controller integration** — VMM can deploy and manage Network Controller / Software-Defined Networking on Windows Server Datacenter clusters (the Microsoft answer to NSX).

## Where it surfaces

- **VMM Console** (MMC-based rich client) — the production daily driver for VMM admins
- **PowerShell `VirtualMachineManager` module** — scripting and automation against the management server
- **VMM REST APIs** — for programmatic integration (less commonly used than PowerShell)
- **Service Provider Foundation (SPF)** — REST API layer for hosters / service providers
- **[[Azure Arc]]** — projects Hyper-V VMs managed by VMM into Azure for Arc-enabled VM management

## Related

- [[System Center]] — the datacenter-management suite parent
- [[System Center Standard]] / [[System Center Datacenter]] — the per-core licenses under each VMM management server
- [[Windows Server]] — VMM management servers and managed Hyper-V hosts run on Windows Server
- [[Windows Server Datacenter]] — the typical edition for densely-virtualized Hyper-V hosts under VMM management
- [[SQL Server]] — required back-end for the VMM database
- [[Azure Local]] — modern Microsoft-operated HCI alternative; VMM 2025 manages Azure Local clusters
- [[Azure Arc]] — projects VMM-managed Hyper-V VMs into Azure for Arc-enabled VM management
- [[Active Directory]] — domain-joined VMM management servers are the standard production posture

## External links

- [Virtual Machine Manager documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/system-center/vmm/)
- [What's new in VMM 2025 (Microsoft Learn)](https://learn.microsoft.com/en-us/system-center/vmm/whats-new-in-vmm)
- [Manage Azure Local with VMM (Microsoft Learn)](https://learn.microsoft.com/en-us/system-center/vmm/manage-azure-stack-hci)
- [VMM system requirements (Microsoft Learn)](https://learn.microsoft.com/en-us/system-center/vmm/system-requirements)
