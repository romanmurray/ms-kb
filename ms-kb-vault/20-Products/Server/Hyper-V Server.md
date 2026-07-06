---
type: product
suite: Server
category: hypervisor
status: retired
pillars: [Windows]
deployment-model: [on-prem]
aliases: [Microsoft Hyper-V Server, Hyper-V Server 2019, Hyper-V Server 2016, Free Hyper-V Server, Standalone Hyper-V Server]
related:
  - "[[Windows Server]]"
  - "[[Azure Local]]"
  - "[[Azure Virtual Machines]]"
  - "[[Azure Arc]]"
  - "[[Azure Migrate]]"
  - "[[Azure Hybrid Benefit]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Microsoft Configuration Manager]]"
  - "[[Active Directory]]"
tags: [product, server, on-prem, retired, hyper-v]
url: https://learn.microsoft.com/en-us/lifecycle/products/hyperv-server-2019
---

# Hyper-V Server

> ⚠️ **Microsoft's free standalone Hyper-V Server product line was retired with the 2019 release.** No 2022, 2025, or future version is planned. Hyper-V Server 2019 reached **mainstream end of support January 9, 2024** and is in extended support through **January 9, 2029** (security updates only; no paid ESU offering). Hyper-V continues as a **role on [[Windows Server]] Standard / Datacenter** and as the foundation under [[Azure Local]] — but the free standalone hypervisor is no longer a Microsoft direction.

## What it is

Hyper-V Server was the **free, headless, standalone hypervisor** — Windows Server Core with the Hyper-V role and **nothing else**, distributed at no cost. Customers used it as a low-end alternative to VMware ESXi free / VMware Hypervisor when they needed a Hyper-V host but didn't want to license Windows Server cores for the host OS. It granted **no Windows Server guest entitlements** (every Windows Server VM running on the host still needed its own license), which limited its appeal — but it made sense for shops running **only Linux guests** or for **pure-virtualization-host duty in Windows Server-licensed estates** where the customer was over-provisioned on Windows Server licenses elsewhere.

The product line went through three releases — Hyper-V Server 2012 R2 / 2016 / 2019 — and was retired after 2019. Microsoft's stated rationale: **the free standalone path no longer made sense in a market where every customer running Windows guests was already licensing Windows Server**, and where the management story (System Center Virtual Machine Manager, Windows Admin Center, [[Azure Local]], [[Azure Arc]]) was always built around Windows Server-licensed hosts.

### Releases and lifecycle

| Release | GA | Mainstream end | Extended end | Status |
|---|---|---|---|---|
| **Hyper-V Server 2019** | Nov 13, 2018 | **Jan 9, 2024** | **Jan 9, 2029** | **Final release.** Extended support (security-only) through Jan 9 2029. **No paid ESU offering** — extended support is the end of the line. |
| **Hyper-V Server 2016** | Oct 15, 2016 | Jan 11, 2022 | Jan 11, 2027 | In extended support; security updates only. |
| **Hyper-V Server 2012 R2** | Oct 18, 2013 | Oct 9, 2018 | Oct 10, 2023 | Past extended support; unsupported in 2026 unless covered by Azure VM ESU pathway (uncommon for hypervisor hosts). |

**The 2026 lifecycle reality:** Hyper-V Server 2019 is **the only standalone Hyper-V Server still in extended support** in 2026 — and there is no successor product. After Jan 9 2029 the entire standalone-hypervisor product family is unsupported. Migration off Hyper-V Server is a planning conversation today, not a 2028 conversation.

### What it included (and what it didn't)

- **Hyper-V hypervisor only** — Windows Server Core kernel + Hyper-V role + Failover Clustering + minimal management surface. **No other server roles** (no AD DS, no IIS, no File Services, no DHCP, no DNS, no Print Services).
- **Headless install** — no Desktop Experience option. All admin via remote tools (Hyper-V Manager from a domain-joined workstation, PowerShell remoting, Windows Admin Center, SCVMM).
- **Free of charge** — no license cost, no subscription. The "Hyper-V Server" label was distinct from the "Hyper-V role on Windows Server."
- **No Windows Server guest entitlement** — the defining limitation. **Every Windows Server VM running on a Hyper-V Server host still required its own license.** This meant Hyper-V Server made commercial sense only when (a) all guests were Linux, or (b) the customer was already over-licensed on Windows Server somewhere else and didn't want to consume those licenses for the host.
- **Same hypervisor as Windows Server Hyper-V** — code-equivalent. The hypervisor in Hyper-V Server 2019 is the same hypervisor in Windows Server 2019 / 2022 with the Hyper-V role enabled. **Customer migrations from Hyper-V Server to Windows Server Hyper-V are operationally trivial** — same VHDX format, same VM XML, same admin tooling — only the host OS license changes.

## Architecture and deployment

- **Operating system** — Windows Server Core (Server Core install mode); same kernel as Windows Server 2019 with Hyper-V role enabled. **No GUI on the host** — admin is exclusively remote.
- **Cluster topology** — typical deployment was a 2-16 node Failover Cluster with Cluster Shared Volumes (CSV) or shared-storage SAN. **Storage Spaces Direct (S2D)** was Datacenter-edition-only on Windows Server, so Hyper-V Server S2D customers had to license Windows Server Datacenter — defeating the point of using Hyper-V Server in the first place.
- **Hyper-V Manager** — primary GUI admin tool; runs on a remote Windows 10/11 / Windows Server workstation, connects to the headless host via WinRM.
- **Failover Cluster Manager** — clustering admin GUI; same remote-tool pattern.
- **PowerShell remoting** — `Hyper-V`, `FailoverClusters`, `Storage`, `NetTCPIP` modules; the production scripting / automation surface.
- **Windows Admin Center** — modern browser-based admin pane; supported against Hyper-V Server hosts; the recommended admin surface for new Hyper-V Server deployments late in the product's life.
- **System Center Virtual Machine Manager (SCVMM)** — enterprise-grade Hyper-V management; the standard tool for large estates with mixed Hyper-V Server + Windows Server Hyper-V hosts.
- **Networking** — Hyper-V Virtual Switch (External / Internal / Private types), VLAN tagging, NIC teaming. Standard Hyper-V networking; nothing Hyper-V-Server-specific.
- **Storage** — local disks, SAN-attached LUNs, SMB 3.0 file shares, iSCSI. **Storage Spaces Direct (S2D) requires Datacenter licensing** which made S2D economically unattractive on Hyper-V Server hosts.
- **Patching** — Windows Update, WSUS, [[Microsoft Configuration Manager]]; standard Windows Server Core patching cadence. **No hotpatching** — that capability is Windows Server 2025 + Datacenter: Azure Edition (or paid Arc subscription) only.

## Where it surfaces

- **Hyper-V Manager (remote)** — primary admin GUI; runs on a Windows 10/11 or Windows Server workstation connecting to the headless host.
- **Failover Cluster Manager (remote)** — clustering admin GUI for multi-node Hyper-V Server clusters.
- **PowerShell remoting** — `Enter-PSSession` to the host; full `Hyper-V` / `FailoverClusters` module surface.
- **Windows Admin Center (browser)** — modern admin pane; supported against Hyper-V Server hosts.
- **System Center Virtual Machine Manager (SCVMM)** — enterprise Hyper-V management; runs against Hyper-V Server and Windows Server Hyper-V hosts uniformly.
- **`sconfig`** — text-mode local configuration menu on the host console; the only on-host admin surface (network config, computer name, domain join, basic firewall).
- **`cmd.exe` / PowerShell on the local console** — text-mode command line on the headless host; rarely used in production after initial setup.

## Recommended companions

For Hyper-V Server in 2026, "companions" are predominantly **migration destinations** — Microsoft has not invested in companion products tied specifically to standalone Hyper-V Server since 2019.

- **[[Windows Server]] Standard or Datacenter (Hyper-V role)** — the canonical successor. Same hypervisor, included at no extra cost in any Windows Server license; the OS-licensed host gets **2 virtual OSEs (Standard) or unlimited (Datacenter)** on top, which Hyper-V Server never granted. **Density-modeling drives Standard vs Datacenter** — break-even is around 8 VMs per host.
- **[[Azure Local]]** — Microsoft's hyperconverged-infrastructure successor for hybrid datacenter virtualization. Built on Windows Server Datacenter: Azure Edition; Azure-billed consumption; Microsoft-managed update orchestration. The right answer for customers who want HCI patterns (compute + storage + networking on a single cluster) and are open to Azure-native management.
- **[[Azure Virtual Machines]]** — for cloud-leaning customers, Azure-hosted Hyper-V VMs replace the on-prem standalone-hypervisor pattern entirely. Pair with [[Azure Hybrid Benefit]] when customers carry Software Assurance.
- **[[Azure Arc]]** — projects on-prem Hyper-V Server hosts (and Windows Server Hyper-V hosts) into Azure for unified management, Defender for Servers, Update Manager, and Azure Policy. **Recommended for any 2026 hybrid Hyper-V deployment**, regardless of host OS.
- **[[Azure Migrate]]** — assessment and replication tool for on-prem Hyper-V VMs → Azure VM lift-and-shift migrations. The standard tool for cloud-leaning Hyper-V Server retirements.
- **System Center Virtual Machine Manager (SCVMM)** — enterprise management for mixed Hyper-V Server + Windows Server Hyper-V estates during a multi-year retirement project.
- **Windows Admin Center** — recommended modern admin GUI; replaces ad-hoc Hyper-V Manager / MMC patterns.
- **[[Microsoft Defender for Cloud]]** — Defender for Servers Plan 2 covers Hyper-V Server hosts via [[Azure Arc]] enrollment, providing posture management and MDE-for-servers threat detection. Closes the on-prem-server-security gap that Hyper-V Server left untouched (the standalone product had no built-in EDR).

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Hyper-V Server** (this note) | Free standalone hypervisor — retired after 2019 | Hyper-V role on [[Windows Server]] | **Same hypervisor, different host OS license.** Hyper-V Server is a **product** (free, headless, no Windows Server guest entitlement); the Hyper-V **role** ships in Windows Server Standard / Datacenter at no extra cost and includes virtualization rights for guest Windows Server VMs (2 with Standard, unlimited with Datacenter). |
| **Hyper-V (the technology)** | Microsoft's Type-1 hypervisor | Hyper-V Server (the retired product) | **Hyper-V the technology is alive and shipping.** It's in every Windows Server release (2025 included), in [[Azure Local]], in [[Windows 11]] for client virtualization, and underneath Microsoft Azure compute itself. **Only the standalone product is retired**, not the hypervisor. Customers asking "is Hyper-V dead?" are conflating product with technology. |
| **VMware ESXi (Broadcom)** | VMware's enterprise hypervisor | Hyper-V Server | Direct competitor at the hypervisor layer. Post-Broadcom acquisition, **VMware free ESXi was discontinued (Feb 2024)** and licensing was consolidated into VMware Cloud Foundation / VMware vSphere Foundation subscription bundles. The Hyper-V Server retirement and the VMware ESXi-free retirement happened on roughly the same timeline; neither vendor is offering a free standalone hypervisor in 2026. Hyper-V customers re-evaluating in light of VMware pricing should look at [[Windows Server]] Standard / Datacenter Hyper-V (license they likely already own) or [[Azure Local]]. |
| **[[Azure Local]]** | Hyperconverged-infrastructure platform built on Windows Server Datacenter: Azure Edition | Hyper-V Server | **Azure Local is the Microsoft HCI successor.** Same hypervisor (Hyper-V) plus integrated S2D + SDN + Microsoft-managed update orchestration + Azure billing. **The right answer when the customer wants HCI patterns** (consolidated compute + storage + networking) and Azure-native management. Hyper-V Server never had a clean HCI story; Azure Local is built for it. |
| **Hyper-V Manager (the GUI tool)** | Admin GUI for Hyper-V hosts | Hyper-V Server (the product) | Hyper-V Manager is **a tool**, not an OS. It's an MMC snap-in shipped with Windows Server, Windows 10 / 11 Pro / Enterprise (RSAT install), and the Hyper-V Server console. Connects to **any Hyper-V host** (Hyper-V Server, Windows Server Hyper-V, [[Azure Local]] node) via WinRM. |
| **Windows Admin Center** | Modern browser-based admin pane | Hyper-V Manager | Windows Admin Center is the **modern successor** to MMC-based admin tools — including most Hyper-V Manager workflows. Recommended for new deployments; Hyper-V Manager remains supported for legacy admin habits. |
| **System Center Virtual Machine Manager (SCVMM)** | Enterprise Hyper-V management platform | Windows Admin Center | SCVMM is **enterprise-grade** management for large mixed Hyper-V estates (hundreds of hosts, multi-fabric, complex networking). Windows Admin Center handles small-to-mid deployments. Customers with existing SCVMM investments tend to keep them; new deployments increasingly rely on Windows Admin Center + Azure Arc for the same scope. |
| **VMware vCenter** | VMware's central management tool | SCVMM | Direct competitor to SCVMM; not a Hyper-V tool. Customers migrating from VMware to Hyper-V replace vCenter with SCVMM or Windows Admin Center + Azure Arc. |
| **[[Azure Virtual Machines]]** | Azure-hosted virtual machines | Hyper-V Server | Azure VMs is the **cloud hosting service**; Hyper-V Server (or any other hypervisor) is irrelevant on Azure — Microsoft runs the hypervisor underneath, customers consume VMs as a managed service. The cloud equivalent of "running Hyper-V Server on-prem" is "running VMs on Azure." |

**Rule of thumb:** Hyper-V Server is **a retired free standalone hypervisor product**; the Hyper-V hypervisor is **alive and shipping in every Windows Server release**; the canonical 2026 path for on-prem Hyper-V is **Hyper-V role on [[Windows Server]] Standard / Datacenter** (or [[Azure Local]] for HCI shapes), with [[Azure Arc]] for hybrid management.

## Customer guidance

- **Don't quote Hyper-V Server for new builds** — the product line is retired. New on-prem virtualization quotes go to **[[Windows Server]] Standard or Datacenter** (whichever wins the per-host density math) or **[[Azure Local]]** for HCI patterns. Cloud-leaning quotes go to **[[Azure Virtual Machines]] + [[Azure Hybrid Benefit]]**.
- **Customers running Hyper-V Server 2019 in 2026** are in extended support (security-only) through Jan 9, 2029. Plan migration off — there's no upgrade path to a "Hyper-V Server 2022/2025." Migrate the workloads to Windows Server Hyper-V hosts (with Standard or Datacenter licensing), [[Azure Local]] clusters, or [[Azure Virtual Machines]]. **The migration is operationally trivial** (same VHDX format, same VM XML, same admin tooling) — only the host OS license changes.
- **Customers running Hyper-V Server 2016 / 2012 R2** are deeper in the lifecycle hole. 2012 R2 is past extended support; 2016 is in extended support with shrinking ESU eligibility (and **no paid ESU for Hyper-V Server** even where Windows Server 2016 has it). Migration is overdue, not "upcoming."
- **Don't assume Hyper-V the technology is going away** — only the free standalone product is retired. Hyper-V the hypervisor ships in every Windows Server release (2025 included) and is the foundation under [[Azure Local]] and Microsoft Azure compute itself. **Customers asking "is Hyper-V dead?" are conflating the product with the technology — only the standalone SKU is gone.**
- **VMware re-evaluations are an opportunity.** Broadcom's VMware acquisition has driven aggressive pricing changes; VMware free ESXi was discontinued in February 2024. **Many mid-market and enterprise customers are re-evaluating their hypervisor strategy in 2026** — and **Hyper-V is already paid for in any Windows Server license.** The Microsoft pitch: same hypervisor your Windows Server license includes for free, integrates natively with [[Azure Arc]] / [[Azure Local]] / Microsoft management, no separate vendor relationship. Operationally less polished than VMware vSphere, but increasingly acceptable in the post-Broadcom pricing landscape.
- **Don't quote Datacenter-on-customer-hardware to get S2D for a Hyper-V cluster** — that pattern is obsolete. **[[Azure Local]] is the Microsoft HCI direction** and includes S2D + Microsoft-managed update orchestration + Azure billing as the package. Customers asking for "a Datacenter Storage Spaces Direct cluster on customer hardware" should be redirected to Azure Local unless there's a hard reason against Azure-billed consumption.
- **Hyper-V on Azure Local is the strategic upsell from Hyper-V Server.** Customers retiring Hyper-V Server clusters should evaluate Azure Local as the successor for any HCI-shaped workload — it's the only Microsoft path that combines Hyper-V + S2D + SDN + cloud-native management in one supported platform. Per-VM consumption pricing requires modeling, but the platform fit is clean.
- **Azure Arc-enrol any retained Hyper-V hosts.** Customers staying on Windows Server Hyper-V (the role) should onboard hosts to [[Azure Arc]] for Defender for Servers / Update Manager / Azure Monitor / Azure Policy. **Hybrid management via Arc is the 2026 standard** regardless of which Hyper-V flavor the customer runs.
- **Competitive landscape:**
  - **VMware ESXi / vSphere (Broadcom)** — the dominant enterprise hypervisor; free tier discontinued Feb 2024; subscription pricing pushed customers to re-evaluate in 2024-2026. Hyper-V (role on Windows Server) is the most-asked alternative. Operationally less polished, but already paid for.
  - **Nutanix AHV** — Nutanix-shop hypervisor; competes with Hyper-V where the customer has Nutanix HCI. [[Azure Local]] is the Microsoft alternative for HCI patterns.
  - **KVM / QEMU + Proxmox / oVirt / Red Hat OpenShift Virtualization** — open-source hypervisor stack; credible for Linux-shop customers and cost-extreme scenarios. Microsoft-shop customers rarely pick this path.
  - **Citrix Hypervisor (XenServer)** — declining market share; mostly customers with deep Citrix Virtual Apps / Desktops investments.
  - **AWS EC2 / Google Compute Engine** — cloud alternatives that bypass on-prem hypervisor decisions entirely. The cloud path is the most common Hyper-V Server retirement destination for cloud-leaning customers.
- **Position vs Windows Server Hyper-V (role):** for any customer running Hyper-V Server 2019 in 2026, the migration target is almost always **Hyper-V role on Windows Server Standard or Datacenter**. **The hypervisor is identical**, the migration is operationally trivial, and the Windows Server license unlocks 2 (Standard) or unlimited (Datacenter) Windows Server guest entitlements that Hyper-V Server never granted. **Quote density-driven Standard vs Datacenter math** as part of the migration plan.

## Related

- [[Windows Server]] — Hyper-V is a role on Windows Server Standard / Datacenter; the canonical successor to standalone Hyper-V Server
- [[Azure Local]] — hyperconverged-infrastructure successor for HCI patterns
- [[Azure Virtual Machines]] — Azure-hosted VMs; cloud alternative to on-prem Hyper-V
- [[Azure Arc]] — projects on-prem Hyper-V hosts into Azure for unified management
- [[Azure Migrate]] — Hyper-V VM → Azure VM assessment and replication
- [[Azure Hybrid Benefit]] — apply Windows Server SA to Azure VMs running Windows Server guest OS
- [[Microsoft Defender for Cloud]] — Defender for Servers covers Arc-enrolled Hyper-V hosts
- [[Microsoft Configuration Manager]] — patch and config management for Hyper-V Server hosts during retirement projects
- [[Active Directory]] — Hyper-V hosts are typically domain-joined for management

## External links

- [Hyper-V Server 2019 lifecycle (Microsoft Learn)](https://learn.microsoft.com/en-us/lifecycle/products/hyperv-server-2019)
- [Hyper-V on Windows Server (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/hyper-v-on-windows-server)
- [Azure Local solution overview (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/azure-local/overview)
- [Windows Admin Center (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/manage/windows-admin-center/overview)
- [Migrate Hyper-V VMs to Azure (Azure Migrate)](https://learn.microsoft.com/en-us/azure/migrate/tutorial-migrate-hyper-v)
