---
type: product
suite: Azure
category: hybrid
pillars: [Azure]
deployment-model: [hybrid]
aliases: [Azure Stack HCI, Azure Local, Azure Stack, Azure Arc-enabled HCI]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure Arc]]"
  - "[[Azure Virtual Machines]]"
  - "[[Azure Kubernetes Service]]"
  - "[[Azure Virtual Network]]"
  - "[[Azure ExpressRoute]]"
  - "[[Azure Hybrid Benefit]]"
  - "[[Azure Monitor]]"
  - "[[Microsoft Defender for Cloud]]"
tags: [product, azure, hybrid, edge]
url: https://learn.microsoft.com/en-us/azure/azure-local/
---

# Azure Local

> **Microsoft's hybrid infrastructure platform — customer-owned hardware running Azure-managed services on-prem.** Renamed from **Azure Stack HCI** to **Azure Local** in October 2024; `Azure Stack HCI` remains a widely-used alias. Runs Windows Server VMs, Linux VMs, AKS clusters (Arc-enabled), and Arc-enabled data services on validated hardware from Dell, HPE, Lenovo, Cisco, Fujitsu, DataON, Supermicro, and others. Managed via the Azure portal through [[Azure Arc]]. Priced per physical core per month (subscription); Windows Server guest workloads can use [[Azure Hybrid Benefit]]. Use cases: edge locations, data sovereignty / residency, low-latency branch / retail / manufacturing, disconnected/intermittent-network scenarios. **Different from Azure Stack Hub** (a legacy "full Azure on-prem" offering) and **Azure Stack Edge** (ML inference appliance). Competes with: VMware Cloud Foundation / vSAN, Nutanix AHV, AWS Outposts, Google Distributed Cloud.

## What it is

Azure Local is a **Hyper-V-based hyperconverged infrastructure (HCI) platform** that customers deploy on their own hardware and manage through Azure. Microsoft supplies the HCI operating system (based on Windows Server / Azure Stack HCI OS), storage software (Storage Spaces Direct), networking (Software-Defined Networking), and the Azure Arc-enabled management plane. Customers supply validated hardware and network.

### What runs on Azure Local

- **Windows Server / Linux VMs** — standard virtual machines, managed as Arc-enabled Azure VMs. VM creation, lifecycle, and policy via the Azure portal.
- **AKS on Azure Local** (formerly AKS-HCI) — Kubernetes clusters running on the local cluster, managed via Azure Arc.
- **Azure Arc-enabled data services** — SQL Managed Instance, PostgreSQL on Arc, running on Kubernetes on the local cluster. Gives customers PaaS-style databases on-prem.
- **[[Azure Virtual Desktop]] on Azure Local** — VDI running on the local hardware, managed via AVD's control plane. For data-residency or low-latency desktop scenarios.
- **Azure Site Recovery** — uses Azure Local clusters as replication targets or sources for hybrid DR.

### Hardware model

- **Validated Integrated Systems** — pre-configured nodes sold by Dell, HPE, Lenovo, Cisco, DataON, Supermicro (and more) as a turnkey solution. Customer gets hardware + Azure Local OS + support from the OEM. The fast-deployment path.
- **Validated Nodes** — Microsoft-approved hardware from the same OEMs that customers assemble into clusters. More flexibility; more integration work.
- **Premier Solution** — top-tier validated systems with extra performance / support SLA commitments.

A cluster is typically 2-16 nodes, but the platform supports from single-node (edge) to much larger clusters.

### Integration with Azure Arc (essential)

Azure Local is **Arc-first by design**. Every Azure Local deployment registers with Azure Arc; administrators manage VMs, policies, monitoring, and updates through the Azure portal. The on-prem cluster has local management UI (Windows Admin Center) but the primary admin surface is Azure.

This matters for: **RBAC via Entra** (Entra groups on Azure Local resources), **Azure Policy compliance** (same policy engine as cloud), **[[Azure Monitor]] + Defender for Cloud integration** (same tools, on-prem), **Automation via Azure** (Bicep / Terraform / CLI).

### Update and patching

Microsoft delivers updates through Azure — OS updates, driver/firmware updates, security patches — orchestrated via Azure portal. This is materially different from traditional on-prem Windows Server, where the customer is responsible for coordinating driver + firmware + OS updates across vendor tooling.

### Connectivity requirements

Azure Local requires periodic outbound connectivity to Azure for billing, updates, and management. Supports **disconnected mode** for up to 30 days (varies by feature) — longer disconnects require specific DoD / sovereign configurations. Not suitable for truly air-gapped scenarios unless specifically licensed for that.

### Integrations (status-tagged)

- **[[Azure Arc]]** — the management plane; mandatory. *GA today.*
- **[[Azure Virtual Machines]]** Arc-enabled — VMs on Azure Local surface as Arc VMs in the portal. *GA today.*
- **[[Azure Kubernetes Service]] (AKS on Azure Local)** — Arc-enabled K8s running on the local cluster. *GA today.*
- **Arc-enabled data services** — SQL MI + PostgreSQL running on Kubernetes on Azure Local. *GA today (with active feature growth).*
- **[[Azure Hybrid Benefit]]** — Windows Server + SQL Server guest workloads qualify for AHB. *GA today.*
- **[[Azure Monitor]] / VM Insights / Container Insights** — operational telemetry via AMA + Container Insights. *GA today.*
- **[[Microsoft Defender for Cloud]]** — Defender for Servers coverage on Azure Local guest VMs. *GA today.*
- **[[Azure ExpressRoute]] / VPN Gateway** — recommended connectivity back to Azure for management traffic. *GA today.*
- **Azure Backup** — backs up Azure Local VMs. *GA today.*
- **Azure Site Recovery** — cross-cluster DR and hybrid DR between Azure Local and Azure regions. *GA today.*

## Pricing model

Subscription per physical core per month, separate from Azure consumption. Guest workloads bill normally (or use Hybrid Benefit).

### What meters

- **Azure Local subscription** — per physical core per month (approximately $10/core/month; verify current rates at quote time). Billed through the customer's Azure subscription as a consumption line. Replaced the older "Azure Stack HCI" licensing model.
- **Hardware (OEM)** — paid to the OEM (Dell / HPE / etc.), not Microsoft. Capex or opex depending on purchase model.
- **Windows Server guest licenses** — bring existing licenses with [[Azure Hybrid Benefit]] (most common) OR subscribe to Windows Server via Azure. For AHB, Datacenter edition's unlimited-VMs-per-core-pair advantage applies on-prem too.
- **[[SQL Server]] guest licenses** — same pattern as [[Windows Server]]; AHB for SQL Server applies.
- **Azure Arc-enabled services** — Arc agent is free; consumption of Arc-enabled services (Defender for Cloud, Monitor, Policy, etc.) bills per their normal pricing.
- **Connectivity to Azure** — ExpressRoute or VPN, billed normally.
- **Backup / ASR** — normal Azure service pricing.

### Commercial levers

- **[[Azure Hybrid Benefit]] for guest Windows Server / SQL Server** — decisive for cost. Datacenter + AHB for dense VM fleets; SQL Enterprise + AHB for database workloads.
- **Validated Integrated Systems vs Validated Nodes** — integrated systems reduce deployment time and service risk; validated nodes are more flexible and can be cheaper on the hardware line. Choose based on customer IT maturity and timeline.
- **Cluster size / node count planning** — Azure Local supports 2-16 nodes per cluster; smaller clusters have a subscription premium per-core. Right-size node count to actual workload, not "enterprise" assumptions.
- **Multi-cluster pricing** — per-cluster subscription; for highly distributed customers (many branches), multiply per-site core count by Azure Local cost. Often comparable to or cheaper than equivalent VMware cluster per site.
- **Traditional Windows Server HCI (Datacenter + Storage Spaces Direct)** — an alternative for customers who don't want the subscription model. Loses the Arc-integrated management plane but some customers prefer the purely on-prem economic model.

### Sizing estimates

A typical 4-node Azure Local cluster with 96 cores total: subscription ~$960/month; hardware ~$80k-$200k capex depending on OEM + spec. Guest workloads (Windows Server VMs + SQL Server on guests) bill via their own licenses (AHB if available). For comparison: equivalent VMware vSphere + vSAN Enterprise on the same hardware runs $100-$400/core/year in VMware licensing plus SA; Azure Local is often materially cheaper on software subscription, especially with Windows Server + SQL Hybrid Benefit layered in. TODO: Azure Local vs VMware vSAN TCO worksheet.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure Local** (this note) | Hybrid HCI: customer-owned hardware running Azure-managed services on-prem | Azure Stack Hub | Azure Local (formerly Azure Stack HCI) is HYPERCONVERGED compute + storage on validated hardware. Customer manages VMs and K8s through Azure. Deployed at branch, edge, or data center. |
| **Azure Stack Hub** | "Full Azure on-prem" — integrated turnkey Azure regions for on-prem / disconnected / sovereign scenarios | Azure Local / Azure Stack HCI | Hub is the older "Azure in a box" product delivering PaaS services (App Service, Functions, Storage, etc.) on-prem. Much higher complexity, much higher cost, much more specialist hardware. Microsoft has de-emphasized Hub in favor of Azure Local + Arc for most scenarios. Hub persists for customers needing on-prem PaaS without Arc. |
| **Azure Stack Edge** | Microsoft-supplied hardware appliance for ML inference, data transfer, and Azure IoT Edge at the edge | Azure Local | Edge is Microsoft-branded hardware (not customer-specified); smaller footprint; purpose-built for ML inference and data-ingestion scenarios. Not a general-purpose compute platform. |
| **Traditional Windows Server + Hyper-V + Storage Spaces Direct** | Customer-built Windows Server HCI without the Azure Local subscription | Azure Local | The pre-Azure Local pattern. Still supported. No Azure-integrated management plane; customer manages locally via Windows Admin Center. Economics can be comparable at scale; Azure Local's value is management parity with cloud. |
| **Azure Arc (standalone)** | Management-plane extension for existing on-prem / other-cloud workloads | Azure Local | Arc brings existing (non-Azure Local) servers and K8s under Azure management. Azure Local is Arc-first infrastructure; Arc-only attaches to anything. Use Arc on existing estates; use Azure Local for new hyperconverged on-prem buildouts. |
| **VMware Cloud Foundation / vSAN** | VMware-branded HCI platform | Azure Local | Direct competitor. VCF with vSAN is the enterprise incumbent in HCI. Azure Local wins on Azure management integration and licensing economics (post-Broadcom-VMware pricing changes). VCF wins on VMware ecosystem maturity and customers' existing VMware expertise. |
| **Nutanix AHV** | Nutanix's hypervisor-agnostic HCI platform | Azure Local | Competitor. Nutanix multi-hypervisor (AHV, ESXi, Hyper-V); Azure Local Hyper-V only. Nutanix wins on multi-hypervisor flexibility and specific feature maturity; Azure Local wins on Azure integration and Microsoft-stack customers. |
| **AWS Outposts** | AWS hardware racks running AWS services on-prem | Azure Local | AWS's equivalent of "cloud on-prem." Very different business model: AWS-owned hardware, fixed configs, AWS-delivered as racks. Azure Local is customer-owned hardware, customer-chosen OEM, subscription model. |
| **Google Distributed Cloud** | Google's managed on-prem platform | Azure Local | Google's entrant. Typically focused on regulated or edge scenarios; less broad customer base than Azure Local or AWS Outposts. |

**Rule of thumb:** Azure Local for new hyperconverged on-prem deployments with Microsoft-stack affinity. Azure Arc alone for managing existing diverse on-prem estates. Azure Stack Hub only when on-prem PaaS services are specifically required. Azure Stack Edge for ML inference appliances. VMware / Nutanix remain valid for customers with strong ecosystem investment in those platforms.

## Where it surfaces

- **Azure portal** → Azure Arc → Azure Local clusters. *GA.*
- **Windows Admin Center** — local cluster management. *GA.*
- **PowerShell** (Az.StackHCI, Az.ArcResourceBridge) — scripting + automation. *GA.*
- **Azure CLI** — Azure Local resources through standard `az` commands post-Arc registration. *GA.*
- **Bicep / ARM / Terraform** — declarative provisioning of VMs, policy, monitoring settings on Azure Local clusters. *GA.*
- **Azure Monitor / VM Insights / Container Insights** — operational telemetry. *GA today.*
- **Defender for Cloud** — security posture + Defender for Servers on guest VMs. *GA today.*

## Recommended companions

- **[[Azure Arc]]** — mandatory management plane.
- **[[Azure ExpressRoute]] or VPN Gateway** — recommended for management-plane connectivity. Not required for data-plane workloads.
- **[[Azure Hybrid Benefit]]** — for Windows Server + SQL Server guest licenses.
- **Azure Backup** — integrated VM backup.
- **Azure Site Recovery** — hybrid DR between Azure Local and Azure regions.
- **[[Azure Monitor]] + VM Insights + Container Insights** — operational telemetry parity with cloud workloads.
- **[[Microsoft Defender for Cloud]] + Defender for Servers Plan 2** — security posture + runtime protection.
- **Validated OEM hardware** — Dell APEX Cloud Platform, HPE ProLiant for Azure Local, Lenovo ThinkAgile, Cisco UCS, Fujitsu PRIMEFLEX.

## VAR positioning

- **Azure Local is the Microsoft answer for VMware-displacement and edge-infrastructure deals.** The VMware/Broadcom pricing changes have opened a window where customers with perpetual VMware licenses + Software Assurance are re-evaluating their hypervisor strategy. Azure Local + [[Windows Server Datacenter]] + Hyper-V is a credible landing spot, especially for customers already heavily Microsoft-integrated. Lead with TCO modeling (VMware subscription vs Azure Local subscription + hardware + AHB).
- **Edge + data-residency is the expanding use case.** Customers with branch offices, manufacturing floors, retail locations, or sovereign data requirements use Azure Local to run Azure-managed services where the data must live. The Arc management plane means branch IT doesn't need local specialists; centralized cloud ops teams manage everything through the Azure portal.
- **AKS on Azure Local + Arc-enabled data services is the "PaaS on-prem" play.** For customers who want PaaS-style experience on-prem (self-healing, declarative, consistent with cloud) but can't migrate to public cloud, AKS on Azure Local running Arc-enabled SQL MI / PostgreSQL delivers that. Pitch for regulated industries (healthcare, finance, government) where data residency drives architecture.
- **Validated Integrated Systems is the fast-deploy path.** Customers without deep Hyper-V / networking expertise should buy an integrated system (Dell APEX Cloud Platform, HPE ProLiant for Azure Local, etc.) rather than assembling validated nodes. The deployment-time delta is weeks, and integrated systems come with vendor-delivered support.
- **Don't underquote the management conversation.** Azure Local isn't just "Windows Server HCI + Azure bill." Customers migrate from VMware because they want unified management — that unification only works if the customer adopts Arc, Azure Policy, Defender for Cloud, Monitor, and the Azure portal as primary admin surfaces. If the customer wants traditional on-prem-only ops, a plain [[Windows Server Datacenter]] + Hyper-V + Storage Spaces Direct deployment may serve them better without the subscription.
- **Hybrid DR pairing is an underused commercial motion.** Customers hesitant about public cloud can use Azure Local as primary + Azure region as DR via Azure Site Recovery. This preserves on-prem production (compliance / latency) AND delivers real cloud DR (not cost-prohibitive tape storage in an alternate site). Often the stepping-stone to eventual full-cloud migration.
- **Air-gap is a hard constraint — set expectations early.** Azure Local is designed for periodic-connectivity scenarios (30 days max disconnect for standard deployments). Customers with strict air-gap requirements (certain DoD, classified, offshore oil-and-gas) need the sovereign / DoD-specific SKUs and specific cluster configurations. Don't quote standard Azure Local into truly air-gapped requirements without validating the support path.
- **Competitive landscape:**
  - **VMware Cloud Foundation / vSphere + vSAN** — the enterprise HCI incumbent. Post-Broadcom pricing changes have shifted relative economics dramatically in favor of alternatives. Still dominant at customers with deep VMware expertise and ops tooling.
  - **Nutanix** — multi-hypervisor HCI, strong at mid-market + regulated industries. Wins on multi-hypervisor flexibility and specific features (Karbon K8s, Files, Objects).
  - **AWS Outposts** — AWS's "cloud on-prem" model. Very different buying model (AWS-owned hardware + monthly fees). Wins at AWS-shop customers. Loses on Microsoft-stack integration.
  - **Google Distributed Cloud** — niche competitor. Wins at customers wanting Anthos / GCP integration.
  - **Red Hat OpenShift on bare metal** — K8s-first platform; different architecture. Wins at Red-Hat-centric customers.
  - **Traditional [[Windows Server Datacenter]] + Hyper-V + Storage Spaces Direct (no Azure subscription)** — sibling Microsoft product. Wins when customer refuses subscription model.
- **Positioning vs those competitors:** Azure Local's wins are **management-plane parity with Azure** (Arc, Policy, Defender, Monitor all work the same on-prem as cloud; no tool-parallelism tax), **Hyper-V + [[Windows Server Datacenter]] + AHB economics** (especially post-VMware-Broadcom), **broad OEM hardware validation** (customer choice unlike Outposts), and **integration with Azure services** (Backup, ASR, Arc data services). **Where Azure Local loses:** VMware ecosystem maturity and 20+ years of vSphere operational knowledge; Nutanix multi-hypervisor and specific features; AWS Outposts' "everything-AWS-including-the-hardware" model for AWS shops; customers with deep Linux-only / Red Hat investment.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure Arc]] — mandatory management plane
- [[Azure Virtual Machines]] — Arc-enabled VMs running on Azure Local
- [[Azure Kubernetes Service]] — AKS on Azure Local (Arc-enabled K8s)
- [[Azure Virtual Network]] — on-prem networking can interoperate with Azure VNets via ExpressRoute / VPN
- [[Azure ExpressRoute]] — recommended management-plane connectivity
- [[Azure Hybrid Benefit]] — decisive licensing lever on guest Windows / SQL workloads
- [[Azure Monitor]] — operational telemetry parity
- [[Microsoft Defender for Cloud]] — security posture + Defender for Servers

## External links

- [Azure Local documentation](https://learn.microsoft.com/en-us/azure/azure-local/)
- [Azure Local catalog of validated hardware](https://azurestackhcisolutions.azure.microsoft.com/)
- [Azure Local pricing](https://azure.microsoft.com/en-us/pricing/details/azure-stack/hci/)
- [AKS on Azure Local](https://learn.microsoft.com/en-us/azure/aks/aksarc/)
- [Azure Stack Hub (distinct product)](https://learn.microsoft.com/en-us/azure-stack/operator/)
- [Azure Stack Edge (distinct product)](https://learn.microsoft.com/en-us/azure/databox-online/)
