---
type: product
suite: Azure
category: compute
pillars: [Azure]
deployment-model: [cloud]
aliases: [Azure VMs, Azure VM, IaaS VMs, Virtual Machines]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure App Service]]"
  - "[[Azure Kubernetes Service]]"
  - "[[Azure Container Apps]]"
  - "[[Azure Functions]]"
  - "[[Azure Arc]]"
  - "[[Azure Hybrid Benefit]]"
  - "[[Azure Reservations]]"
  - "[[Azure Savings Plan for Compute]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Microsoft Defender for Endpoint]]"
  - "[[Azure Monitor]]"
  - "[[Microsoft Entra ID]]"
  - "[[Azure Migrate]]"
tags: [product, azure, iaas, compute]
url: https://learn.microsoft.com/en-us/azure/virtual-machines/
---

# Azure Virtual Machines

> **Microsoft's IaaS compute primitive — Windows and Linux VMs billed per-second.** The foundational Azure compute service; every PaaS / serverless option in the portfolio ([[Azure App Service]], [[Azure Kubernetes Service|AKS]], [[Azure Container Apps]], [[Azure Functions]]) runs on top of VM infrastructure Microsoft operates. Customers choose Azure VMs directly when they need **OS-level control, legacy workloads that can't be re-platformed, ISV software with VM-only deployment models, or specialized hardware (GPU, HPC, confidential compute)**. Primary commercial levers: [[Azure Reservations]], [[Azure Savings Plan for Compute]], [[Azure Hybrid Benefit]] (BYOL Windows Server / SQL Server), Spot VMs (up to 90% off for interruptible workloads), and EA Dev/Test pricing. Positioning vs AWS EC2 / Google Compute Engine is most favorable for **Windows Server and SQL Server workloads** where Hybrid Benefit is the decisive cost lever.

## What it is

Azure VMs are the rent-a-machine layer of Azure: a customer picks a **size** (vCPU, RAM, disk, network profile), an **image** (Windows Server, Ubuntu, RHEL, SUSE, Marketplace-vendor images, or a custom image), a **region**, and **storage** (managed disk tier), and Azure provisions a Hyper-V-backed VM billed per-second. Compared to PaaS options, the customer owns the OS — OS patching, antivirus, backup, runtime installation, application deployment, and network access controls are all customer-managed (or delegated to companion services).

### VM size families

Azure groups VM sizes into **series** optimized for different workload shapes. Current generations (April 2026):

- **B-series** — burstable; low cost, accumulates CPU credits when idle. Dev/test, small web servers, low-traffic LOB apps.
- **D / Dv6** series — general-purpose, balanced CPU:memory. The most common choice for web servers, app tiers, small databases, LOB apps.
- **E / Ev6** series — memory-optimized; high memory-to-vCPU ratio. In-memory databases, [[SQL Server]], SAP HANA, analytics.
- **F / Fv6** series — compute-optimized; high CPU-to-memory ratio. Batch processing, game servers, scientific compute.
- **M / Mv3** series — memory-and-compute-optimized; largest memory capacity in the fleet. SAP HANA-class workloads, large SQL Server, in-memory analytics.
- **N-series** (NC, ND, NV) — GPU-equipped; AI/ML training and inference, rendering, HPC, visualization. NC/ND for compute (A100, H100, MI300X depending on series); NV for visualization.
- **H / HB / HX** series — HPC-optimized; Infiniband-networked for tightly-coupled workloads (CFD, FEA, weather modeling).
- **L-series** — storage-optimized; high local-NVMe throughput for NoSQL, data-warehouse nodes.
- **DC / EC** confidential VMs — AMD SEV-SNP or Intel TDX for memory encryption; workloads where the hypervisor itself shouldn't see the VM's memory (regulated / sensitive data).

Microsoft retires older series regularly — check the VM size selector before quoting; sizing guidance from 2023-24 often references retired generations.

### Storage

- **Managed Disks** — Azure manages the storage account; customers pick a tier per disk.
  - **Ultra Disk** — submillisecond latency, configurable IOPS/throughput per disk. Mission-critical OLTP, SAP HANA.
  - **Premium SSD v2** — high IOPS, new default-choice SSD; replaces Premium SSD v1 for most new workloads.
  - **Premium SSD** (v1) — legacy default; still common, predictable performance.
  - **Standard SSD** — dev/test, low-IOPS workloads.
  - **Standard HDD** — archival, infrequent access.
- **Disk snapshots + Azure Backup + Azure Site Recovery** — backup and DR orchestration layered over Managed Disks.
- **Shared Image Gallery / Azure Compute Gallery** — custom-image distribution across regions and subscriptions.

### Availability constructs

- **Availability Zones** (3 per region in most regions) — physically separated datacenters within a region; zone-redundant VMs get 99.99% SLA. Preferred modern pattern.
- **Availability Sets** — fault/update-domain isolation within a single datacenter; 99.95% SLA. Older pattern, used where Availability Zones aren't available.
- **Virtual Machine Scale Sets (VMSS)** — horizontally-scaling VM fleets with autoscale rules. Two orchestration modes: **Uniform** (homogeneous, legacy) and **Flexible** (mixed sizes, modern default; unified VM + VMSS API model).
- **Dedicated Hosts** — physical server dedication for license-compliance (some ISVs) or noisy-neighbor mitigation. Premium pricing.

### Identity, security, and management extensions

VMs surface in multiple Microsoft security and management surfaces through **extensions** — agents Azure installs into the guest OS on enrollment:

- **Microsoft Defender for Cloud + Defender for Servers** — posture management + threat detection. Defender for Servers Plan 2 bundles [[Microsoft Defender for Endpoint|MDE]] for server workloads. *GA today.*
- **Microsoft Entra ID login** (Windows and Linux) — SSO with Entra identities, MFA-capable RDP/SSH. *GA today (Windows and Linux).*
- **Azure Monitor Agent (AMA)** — metrics + logs to [[Azure Monitor]] / Log Analytics. *GA today; legacy Log Analytics Agent retired 2024.*
- **Update Manager** — patching orchestration (Windows + Linux, cross-subscription, cross-cloud via [[Azure Arc]]). *GA today.*
- **Azure Backup** — VM-level backup + instant-restore + cross-region restore. *GA today.*
- **Azure Site Recovery** — DR orchestration (Azure-to-Azure, on-prem-to-Azure). *GA today.*
- **Trusted Launch** (Gen2 VMs) — secure boot + vTPM + boot integrity monitoring. *GA today; default for new Gen2 VMs.*

### Networking

VMs live in an [[Azure Virtual Network|Azure VNet]] with Network Security Groups, optional Public IP (or accessed via [[Azure Bastion]] / [[Azure Virtual Network|VNet]] peering / ExpressRoute / VPN), and optional integration with [[Azure Firewall]], [[Azure Front Door]], Application Gateway, or a load balancer depending on exposure shape.

## Pricing model

**Consumption-based per-second** (typically rounded to the minute in invoices), plus storage, plus egress.

### What meters

- **Compute** — per-second for the VM size + region. Running cost only; stopped+deallocated VMs pay storage only.
- **OS licensing** — Windows Server / SQL Server surcharges baked into the hourly rate **unless** [[Azure Hybrid Benefit]] applies. Linux images are OS-license-free (RHEL / SUSE carry vendor support surcharges, separate from Microsoft billing).
- **Storage** — per-GB-month per Managed Disk tier, plus IOPS/throughput meters for Premium v2 / Ultra.
- **Networking** — inbound free; outbound egress per-GB after the monthly free tier, varies by region and destination.
- **Backup / Site Recovery** — per-instance + storage consumed.
- **Reserved Capacity** (for specific premium storage / Ultra disk) — optional commitment meters.

### Commercial levers

- **[[Azure Reservations]]** — 1-year or 3-year commitment on a specific VM size in a region; ~30-70% off PAYG. Flexible instance-size-flexibility within a series lets reservations apply across sizes.
- **[[Azure Savings Plan for Compute]]** — hourly $ commitment (1-yr or 3-yr) that flexes across VM sizes, regions, **and** across compute services ([[Azure Container Apps]], [[Azure Functions]] Premium, [[Azure App Service]], [[Azure Kubernetes Service|AKS]]). More flexible than Reservations, smaller discount.
- **[[Azure Hybrid Benefit]]** — BYOL for [[Windows Server Datacenter]] / [[Windows Server Standard]] (with active Software Assurance or subscription) and [[SQL Server]]. **The single largest discount available on Azure VMs for Microsoft workloads**; Windows Server Hybrid Benefit alone can cut VM cost by 40-50% vs PAYG-with-Windows-included.
- **Spot VMs** — up to 90% off PAYG; Azure can evict with 30-second notice when capacity is needed for on-demand customers. CI/CD, batch, dev/test, stateless workloads that tolerate eviction.
- **EA Dev/Test subscriptions** — reduced rates for non-production workloads in eligible subscription types; Windows Server license cost is dropped. Mixing production workloads in Dev/Test subscriptions is a contract violation — worth flagging to customers.
- **Regional pricing variance** — same VM size is cheaper in some regions (North Central US, East US 2) than others (West Europe, Australia); data-residency requirements usually constrain the choice, but for workloads with flexibility this is a real lever.

### Sizing estimates

Typical VM spend varies over two orders of magnitude based on size, hours, storage tier, and hybrid-benefit posture. **Don't quote $/month figures without running the customer's workload through the Azure Pricing Calculator.** For deal-sizing, model: VM size × hours/month × region rate, plus disk storage tier × GB, plus outbound egress × GB/month, plus backup retention × daily change rate. TODO: add a reusable sizing worksheet once a few field deals have validated the input ranges.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure Virtual Machines** (this note) | IaaS — customer owns OS + runtime + app | [[Azure App Service]] | App Service is PaaS for web apps (Microsoft manages OS + runtime); VMs are IaaS (customer manages OS). If the customer wants to deploy code to a URL without touching an OS, App Service. If they need OS-level control (kernel tuning, third-party agents, legacy runtime), VMs. |
| **[[Azure Kubernetes Service]]** | Managed Kubernetes control plane + worker nodes | VMs | AKS worker nodes **are** Azure VMs under the hood; the customer gets the Kubernetes abstraction on top. Don't quote both for the same workload — pick AKS if the customer wants container orchestration, VMs if they want bare VMs. |
| **[[Azure Container Apps]]** | Managed container runtime (KEDA-based autoscale, no K8s expertise) | VMs | Container Apps is the "I have a container, just run it" answer. VMs are the "I need OS access" answer. Container Apps wins for microservices without Kubernetes-admin burden; VMs win when containerization isn't feasible. |
| **[[Azure Functions]]** | Event-driven serverless compute, per-invocation billing | VMs | Functions is for event-driven, short-duration work (webhooks, queue processors, cron jobs). VMs are for long-running workloads or anything that can't fit the serverless execution model. |
| **Azure VMware Solution (AVS)** | VMware vSphere environment on dedicated Azure hardware | Azure VMs | AVS is **VMware-native** on Azure — vCenter, vMotion, NSX, VSAN. For customers lifting existing VMware estates without re-platforming. Azure VMs are **Azure-native** Hyper-V VMs — cheaper per-VM but require a migration project. AVS is quoted in node-counts; Azure VMs per-VM-size. |
| **[[Azure Arc]]** | Control plane for servers **outside** Azure (on-prem, AWS, GCP) | Azure VMs | Arc isn't a VM host — it's a management layer that projects on-prem / other-cloud servers **into Azure** for policy, monitoring, Defender for Servers, and Update Manager. Azure VMs live in Azure; Arc-enabled servers live elsewhere but inherit Azure management. |
| **Windows 365 / [[Azure Virtual Desktop]]** | End-user desktop VMs (Cloud PC, AVD) | Azure VMs | Windows 365 and AVD are **end-user desktops** — licensed per user, Windows 10/11 client OS, session-host management surfaces. Azure VMs are **workload hosts** — licensed per VM, Windows Server or Linux, no desktop-broker layer. Don't cross-quote; the SKUs and conversations are entirely different. |
| **[[Azure Local]] / Azure Stack HCI** | Hyperconverged infrastructure running Azure-consistent VMs on-prem | Azure VMs | Azure Local is **on-prem hardware** that runs Azure-consistent VMs (the customer owns the iron). Azure VMs run in Microsoft's datacenters. Azure Local is for customers with data-residency / latency / sovereignty constraints that rule out public cloud. |
| **AWS EC2 / Google Compute Engine (GCE) / Oracle OCI Compute** | Competing IaaS VM services from other clouds | Azure VMs | See VAR positioning. |

**Rule of thumb:** VMs are the fallback when no higher-level service fits the workload. For greenfield apps, start with the PaaS/serverless option (App Service / Container Apps / Functions) and fall back to VMs only when OS control, specialized hardware, or non-containerizable software demands it.

## Where it surfaces

- **Azure portal** → Virtual machines (primary admin UI for create/manage/monitor). *GA.*
- **Azure CLI** — `az vm` command family. *GA.*
- **Azure PowerShell** — `Az.Compute` module. *GA.*
- **ARM / Bicep / Terraform** — declarative VM provisioning; Bicep is Microsoft's modern DSL; Terraform is the dominant third-party option via the AzureRM / AzAPI providers. *All GA.*
- **VS Code Azure extension** — browse / start / stop / SSH. *GA.*
- **Azure Mobile app** — iOS/Android, status + basic operations. *GA.*
- **Microsoft Defender portal** — VM alerts and posture surface for Defender for Cloud / Defender for Servers customers. *GA.*
- **[[Azure Monitor]] / Log Analytics** — VM metrics, guest-OS logs, boot diagnostics. *GA.*
- **[[Microsoft Sentinel]]** — VM security events flow through the Defender connector. *GA.*

## Recommended companions

VMs without these leave obvious gaps — quote them together on IaaS-heavy deals.

- [[Microsoft Defender for Cloud]] + Defender for Servers Plan 2 — posture + MDE-for-servers threat detection; the standard security-attach on VM workloads.
- [[Azure Monitor]] + Log Analytics + Application Insights — observability baseline; guest-OS agent (AMA) deployed as part of VM provisioning policy.
- [[Azure Backup]] — VM-level backup; retention policies per compliance framework. *Wikilink resolves; Azure Backup note lives under Batch 10 treatment.*
- Azure Site Recovery — DR orchestration for mission-critical VMs; consumption scales with protected VMs + storage.
- [[Azure Bastion]] — RDP/SSH without public IP; a near-mandatory attach for any security-conscious deployment. *Wikilink may resolve as stub until Batch 10.*
- Update Manager — patching at scale; integrates with [[Azure Arc]] for on-prem and multi-cloud servers.
- [[Microsoft Entra ID]] login (Windows + Linux) — SSO + MFA for RDP/SSH; replaces local accounts.
- [[Azure Reservations]] / [[Azure Savings Plan for Compute]] / [[Azure Hybrid Benefit]] — the three commercial levers that turn VM margins from break-even to meaningful.
- Azure Policy — compliance / guardrail enforcement (require tags, block public IPs, require encryption, etc.).

## VAR positioning

- **VMs are the legacy-workload answer, not the greenfield answer.** For Microsoft-shop customers, the right first question on any net-new workload is "can this run on App Service / Container Apps / AKS / Functions?" — because PaaS/serverless carries less management overhead, lower customer-ops cost, and better economics at most scales. **VMs win when the customer has workloads that can't be re-platformed**: ISV software that ships as a VM image, legacy .NET Framework apps, Oracle / SAP / custom LOB apps with OS-level dependencies, Windows Server roles (Active Directory Domain Services on IaaS, specific print-server roles), or specialized hardware needs (GPU training, HPC clusters, confidential compute). Quote VMs where the decision is genuinely made; don't use them as the default.
- **Hybrid Benefit is the single largest VM-deal lever for Microsoft-shop customers.** A customer with Software Assurance on Windows Server / SQL Server licenses can apply Hybrid Benefit on Azure VMs and cut VM cost by 40-50% (Windows Server alone) up to ~80% (Windows + SQL on large VMs). **On every VM quote for a customer with existing EA / Software Assurance**, walk through the Hybrid Benefit math explicitly — it's the difference between Azure looking expensive and looking cheap vs AWS EC2. The math also makes Azure competitive for Windows workloads where AWS EC2 Windows pricing is notably higher.
- **Reservations + Savings Plan are the ongoing-commitment levers.** For predictable production workloads (databases, app tiers that don't autoscale much), [[Azure Reservations]] at 3-year terms deliver the deepest discount (~60-70% off PAYG). For workloads with variability or mixed compute services, [[Azure Savings Plan for Compute]] trades some discount depth for dramatic flexibility — a single $/hour commitment spans VMs + Container Apps + Functions Premium + App Service. **Most VAR margin on VM-heavy deals comes from reservation sales cycles**: identify stable workloads, model the 1-yr vs 3-yr trade-off, quote the commitment alongside the consumption.
- **Spot VMs are the dev/test and batch lever.** Up to 90% off for workloads that tolerate eviction — CI/CD agents, rendering farms, batch data processing, non-production environments. Customers new to Azure often don't know Spot exists; showing them a CI/CD pipeline that runs on Spot agents is a common wedge into a broader compute optimization conversation. Don't quote Spot for production-critical workloads — eviction semantics (30-second notice) break most stateful apps.
- **EA Dev/Test pricing is a compliance trap worth flagging.** Customers on EA / MCA Enterprise agreements with a Dev/Test subscription type get reduced VM rates and no Windows license charge. Mixing production workloads into a Dev/Test subscription is a contract violation — Microsoft can and does audit for this. Flag explicitly during deployment planning so the customer doesn't misuse the discount and face remediation.
- **Migration from on-prem is still the biggest VM use case.** Lift-and-shift from on-prem VMware, Hyper-V, or physical servers. [[Azure Migrate]] is the migration assessment + execution surface. Greenfield VMs are secondary to the migration story in most mid-market and enterprise deals. Pair VMs with [[Azure Migrate]] + Site Recovery + Hybrid Benefit in migration-shaped deals.
- **AI/ML workloads are driving N-series demand.** GPU-equipped VMs (NC / ND / NV series) are where most 2024-2026 VM-growth sits — AI training, AI inference, fine-tuning, and rendering. Supply is constrained for H100-class SKUs (ND-H100-v5); reservations + queue position matter. For customers planning AI training budgets, have the Microsoft regional capacity conversation **before** quoting.
- **Confidential VMs are a regulated-industry lever.** DC / EC series with AMD SEV-SNP or Intel TDX encrypt VM memory so even the hypervisor can't read it. The pitch lands in regulated industries (financial services, healthcare, government) and scenarios where the customer's legal team has "Microsoft could theoretically read our data" as a blocker. Doesn't come up on most deals; a strong differentiator when it does.
- **Competitive landscape:**
  - **AWS EC2** — the market leader, broader instance catalog, more mature autoscaling stories, and deeper third-party ecosystem. Wins in AWS-shop accounts and in pure-Linux workloads where the Azure OS-licensing advantage doesn't apply. Loses in Microsoft-shop accounts on Windows Server + SQL Server workloads where Azure Hybrid Benefit dominates.
  - **Google Compute Engine (GCE)** — custom-machine-types (arbitrary vCPU:RAM ratios), strong per-second billing, best price-performance on several Linux workloads. Wins in Google-data-platform-heavy accounts (BigQuery, Looker). Loses in Microsoft-shop accounts and on Windows workloads (no Hybrid Benefit equivalent).
  - **Oracle Cloud Infrastructure (OCI) Compute** — specifically strong for Oracle Database workloads (Oracle's own licensing costs far less on OCI than on Azure/AWS). Wins in Oracle-heavy accounts where database licensing dominates total cost. Narrow scope beyond that.
  - **IBM Cloud, Alibaba Cloud, DigitalOcean, Linode, Vultr** — niche players or regional (Alibaba for Asia). Rarely cross-quoted in Microsoft-channel deals.
  - **VMware Cloud on AWS / Google Cloud VMware Engine** — VMware-on-hyperscaler alternatives to Azure VMware Solution. Cross-evaluate for customers with existing VMware estates; AVS has deeper Microsoft-tenant integration.
- **Positioning vs those competitors:** Azure's wins are **Windows Server + SQL Server workloads with Hybrid Benefit** (significantly cheaper than EC2 Windows), **tenant-native identity** (Entra ID login for Windows + Linux without federation complexity), **tight integration with Defender for Cloud / Sentinel / Azure Monitor** (one admin plane vs stitching AWS/GCP SecurityHub/CloudWatch equivalents), and **Microsoft workload affinity** (M365 tenant-adjacent network paths, Azure AD B2B for partner access). **Where Azure loses:** Linux-only workloads with no Microsoft dependencies often perform and price similarly on all three clouds — differentiation is thin; customer incumbency usually wins. Specialized workloads where AWS has a better instance (certain high-core-count Graviton configurations, specific SAP-certified instances) or where Google has a better per-core price on Linux. Accounts where the customer's data gravity is already on another cloud and egress costs outweigh VM-cost savings.
- **Don't quote VMs to a customer who doesn't need OS access.** The most common VM over-quote is "we need a server for our web app" — where App Service or Container Apps delivers the same outcome with less operational load. When the customer's requirements are "run this application," not "run this OS," push to a PaaS option. Quote VMs when the customer has a specific reason they can't use PaaS — and document that reason in the deal notes, because the same question will come up in the next compute refresh cycle.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure App Service]] — PaaS web apps; first-choice for greenfield web workloads
- [[Azure Kubernetes Service]] — managed Kubernetes; VM-backed worker nodes
- [[Azure Container Apps]] — managed container runtime without Kubernetes overhead
- [[Azure Functions]] — event-driven serverless compute
- [[Azure Arc]] — project on-prem / multicloud servers into Azure management
- [[Azure Hybrid Benefit]] — BYOL Windows Server / SQL Server; largest single discount lever
- [[Azure Reservations]] — 1-yr / 3-yr commitment discounts
- [[Azure Savings Plan for Compute]] — flexible hourly-commitment discount across compute services
- [[Microsoft Defender for Cloud]] — posture + Defender for Servers threat detection for VM workloads
- [[Microsoft Defender for Endpoint]] — endpoint threat detection; Defender for Servers P2 bundles MDE for Servers
- [[Azure Monitor]] — metrics, logs, application insights
- [[Microsoft Entra ID]] — Entra login for Windows / Linux VMs
- [[Azure Migrate]] — on-prem → Azure migration assessment + execution

## External links

- [Azure Virtual Machines documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/virtual-machines/)
- [Azure VM pricing](https://azure.microsoft.com/en-us/pricing/details/virtual-machines/)
- [VM size selector](https://azure.microsoft.com/en-us/pricing/vm-selector/)
- [Azure Hybrid Benefit](https://azure.microsoft.com/en-us/pricing/hybrid-benefit/)
- [Azure Reservations](https://learn.microsoft.com/en-us/azure/cost-management-billing/reservations/)
