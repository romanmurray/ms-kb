---
type: product
suite: Azure
category: hybrid-management
status: ga
pillars: [Azure]
deployment-model: [hybrid]
aliases: [Arc, Azure Arc]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure Virtual Machines]]"
  - "[[Azure Kubernetes Service]]"
  - "[[Azure Local]]"
  - "[[Azure Migrate]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Microsoft Defender for Endpoint]]"
  - "[[Azure Monitor]]"
  - "[[Microsoft Sentinel]]"
  - "[[Microsoft Entra ID]]"
tags: [product, azure, hybrid, multicloud, management]
url: https://learn.microsoft.com/en-us/azure/azure-arc/
---

# Azure Arc

> **Microsoft's control plane for servers, Kubernetes clusters, SQL Server, and data services running outside Azure.** Arc projects non-Azure resources — on-prem Windows / Linux servers, AWS EC2 instances, GCP Compute Engine VMs, EKS / GKE / OpenShift clusters, SQL Server on physical hardware, VMware vSphere VMs — **into Azure as Azure resources**, so they inherit Azure-native management: Azure Policy compliance, [[Azure Monitor]], [[Microsoft Defender for Cloud]], [[Microsoft Sentinel]] telemetry, Azure RBAC via [[Microsoft Entra ID]], Azure Update Manager, GitOps via Flux. The **core Arc control plane is free** — agents are free, resource projection is free — but individual Arc-connected features bill separately (Defender for Servers per core, Log Analytics per GB, Update Manager premium per node, etc.). The substrate that **unlocks Defender for Servers on non-Azure VMs**, the largest single deal-driver for Arc adoption. Also the management plane for [[Azure Local]] / Azure Stack HCI (on-prem Azure-consistent hardware) and AKS Arc (on-prem Kubernetes). Does not *move* workloads to Azure — projects them for management purposes only. ROADMAP flagged this note for extended treatment: Arc's six resource-type stories and layered licensing deserve explicit framing.

## What it is

Arc is a **management overlay**, not a runtime. The customer's workload continues running where it runs (on-prem, AWS, GCP, customer datacenter); Arc installs lightweight agents that register the resource as an Azure resource under a customer subscription. Once registered, Azure's control-plane services — Policy, Monitor, Defender, Sentinel, RBAC, GitOps — treat it like any native Azure resource. Microsoft does not take custody of the workload, its data, or its availability; Arc is purely a management extension.

### Arc-enabled resource types

Six resource-type stories, each with its own agent, its own integrations, and its own licensing implications:

**1. Arc-enabled servers** — the foundational Arc product. Physical servers, VMs, or cloud instances running **Windows Server 2012 R2+ or supported Linux distributions**, registered via the **Azure Connected Machine agent**. Once connected, the server surfaces in the Azure portal as a `Microsoft.HybridCompute/machines` resource, inherits Azure Policy + Monitor + Defender for Servers + Update Manager + Azure RBAC. **The most common Arc adoption driver** — typically started because the customer needs Defender for Servers on non-Azure VMs. *GA today.*

**2. Arc-enabled Kubernetes** — any CNCF-conformant Kubernetes cluster (EKS, GKE, Rancher, OpenShift, k3s, self-hosted on-prem) registered via Arc agents deployed as pods. Once connected, the cluster surfaces in Azure portal, inherits Azure Policy for Kubernetes (Gatekeeper), Azure Monitor Container Insights, Defender for Containers, and GitOps via managed Flux v2. Does **not** replace the cluster's existing control plane; layers Azure management on top. *GA today.*

**3. Arc-enabled data services** — Azure-managed databases (**SQL Managed Instance** and **PostgreSQL**) deployable on customer-owned Arc-enabled Kubernetes. The database runs on the customer's hardware; Microsoft manages patches, HA, backups, scaling through the Arc control plane. For customers with data-residency or latency constraints preventing use of Azure SQL Database in the cloud. *GA today (SQL Managed Instance); PostgreSQL in selective availability.*

**4. Arc-enabled SQL Server** — Windows SQL Server instances (non-containerized) projected into Azure as managed resources. Enables **Pay-as-you-go SQL Server licensing** (launched 2024) where customers with non-Azure SQL Server deployments can switch from perpetual+Software-Assurance licensing to Arc-billed subscription-style licensing. Also unlocks Defender for SQL on non-Azure instances, best-practice assessments, and Azure Monitor for SQL. *GA today.*

**5. Arc-enabled VMware vSphere** — connects an existing VMware vSphere environment's vCenter to Azure; Arc discovers VMs, datastores, networks. VMs can be managed from Azure portal (power operations, guest-agent deploy) and inherit Arc-enabled-servers capabilities when the Connected Machine agent is also installed in the guest OS. *GA today.*

**6. Arc-enabled System Center VMM** — projects Hyper-V infrastructure managed by System Center Virtual Machine Manager into Azure for unified management. Narrower adoption; for Hyper-V-on-SCVMM customers not on Azure Local. *GA today.*

### What Arc-connected resources inherit

Once registered, the resource gets (separately licensed where noted):

- **Azure Policy** — compliance enforcement (required tags, encryption mandates, patching policies). *Included in the free control plane for Arc-connected resources; Policy for Kubernetes bills per Kubernetes vCore.*
- **[[Azure Monitor]] + Log Analytics** — metrics, guest-OS logs, application telemetry via the same Azure Monitor Agent used on Azure VMs. *Per-GB ingestion + retention billed.*
- **[[Microsoft Defender for Cloud]]** — posture management (free) + Defender for Servers P1/P2 / Defender for SQL / Defender for Containers / Defender for APIs for connected resources. *Per-server / per-vCore / per-transaction billing.*
- **[[Microsoft Sentinel]]** — Arc-connected servers feed logs via the AMA-to-Sentinel connector. *Per-GB ingestion / analytics-rule billing.*
- **[[Microsoft Defender for Endpoint]]** — MDE for Servers deploys as an Arc extension; licensing via Defender for Servers P2 or MDE standalone. *GA today.*
- **[[Microsoft Entra ID]] RBAC** — assign Azure roles to individuals or groups for Arc resources; optional Entra ID SSH auth for Linux servers. *Entra ID-included; no extra charge for the Arc projection.*
- **Azure Update Manager** — cross-cloud, cross-OS patching orchestration. *Tiered billing; basic free, premium features per-server.*
- **Azure Automation** — runbooks against Arc machines. *Per-job billing.*
- **Azure Backup / Azure Site Recovery** — Arc-connected servers can be Azure Backup / ASR sources. *Standard Backup / ASR per-instance billing.*
- **GitOps via Flux v2** (Kubernetes only) — managed GitOps reconciliation on Arc-enabled Kubernetes. *Included.*
- **Extensions framework** — Arc extensions deliver Microsoft + third-party agents (Defender for Endpoint, Azure Monitor Agent, custom script extensions, DSC, Qualys/Rapid7 VA scanners). *Extensions themselves free; the software they install may be licensed separately.*

### AKS Arc (AKS on Azure Local)

A distinct related story: [[Azure Kubernetes Service|AKS]] deployed **on [[Azure Local]] / Azure Stack HCI hardware** the customer owns — worker nodes run on customer hypervisors, the cluster projects back to Azure via Arc for Azure-native management. Sold as part of the Azure Local / Azure Stack HCI story but the management plane is Arc.

## Pricing model

Arc's core control plane is free; connected-feature services bill per-service.

### What meters

- **Core Arc control plane** (agent registration, Azure Policy baseline, Azure RBAC, resource projection): **free** across all Arc resource types. No per-server Arc fee.
- **Arc-enabled data services** — billed per vCore-hour of the Arc-deployed SQL MI / PostgreSQL database (regardless of Arc's free projection). Customer pays for the Azure-managed database service even though it runs on customer hardware.
- **Arc-enabled SQL Server Pay-as-you-go** — alternative to perpetual+SA SQL Server licensing: per-vCore-hour subscription billing through Arc. 2024+ lever; typically worth modeling against the customer's existing SA renewal math.
- **[[Microsoft Defender for Cloud]] Defender for Servers** P1/P2 / Defender for Containers / Defender for SQL: standard per-server or per-vCore meters — same rate on Arc-connected as on Azure-native VMs.
- **[[Azure Monitor]] Log Analytics ingestion** — per-GB ingested from Arc-connected resources.
- **Azure Update Manager** — free for basic patching; premium features (cross-subscription targeting, change-management integration) per-server-per-month.
- **[[Microsoft Sentinel]]** — per-GB ingest from Arc-connected data sources (through the standard Sentinel pricing).
- **Azure Automation** — runbook execution minutes.
- **Azure Backup / Site Recovery** — per-instance backup/protection billing.
- **Arc-enabled VMware vSphere** — per-VM-per-hour discovery / management billing in addition to any connected-feature charges on the guest OS (verify current published rate).

### Commercial levers

- **Free Arc core** — the Defender-for-Servers-on-non-Azure-VMs story lands without adding Arc infrastructure cost; incremental billing is Defender itself, not Arc.
- **Pay-as-you-go SQL Server on Arc** — customers with large on-prem SQL Server estates approaching SA renewal can evaluate moving to Arc-billed subscription licensing; typically more attractive than renewing SA for non-production or variable-utilization workloads.
- **Azure consumption commitment (MACC)** — Arc-billed services (Defender for Servers, Log Analytics ingestion, Update Manager premium) consume against an Azure MACC, so Arc adoption accelerates MACC burn for customers who over-committed.
- **No direct Reservations** — Arc control plane is free; Reservations apply to the underlying Azure services (Log Analytics capacity reservations, Sentinel commitment tiers) when consumed at volume.

### Sizing estimates

For a typical Arc-enabled-servers deployment with Defender for Servers P2 on a 500-server on-prem + AWS estate: Arc itself $0, Defender for Servers P2 at $15/server/month × 500 = $7,500/month, plus Azure Monitor log ingest (~1-3 GB/server/month × per-GB rate) + Update Manager premium if adopted. Arc-enabled SQL Server Pay-as-you-go pricing depends heavily on customer's existing SA posture — worth modeling case-by-case. **Arc cost discussions are really Defender / Monitor / Sentinel cost discussions**; quote accordingly.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure Arc** (this note) | Management plane that projects non-Azure resources into Azure | [[Azure Migrate]] | Arc **manages where they are**. Azure Migrate **moves them to Azure**. Complementary tools — Arc enables hybrid management today; Azure Migrate enables eventual cloud migration. Not interchangeable. |
| **[[Azure Local]] / Azure Stack HCI** | Azure-consistent hardware running Azure-native VMs + AKS on-prem | Azure Arc | Azure Local is **customer-owned hardware** running a Microsoft-operated platform; Arc is the **management plane** (Azure Local integrates with Arc for single-pane-of-glass management with the rest of the customer's Arc estate). Pair them: Azure Local hardware is Arc-connected by default. *Azure Local wikilink resolves as stub until Batch 10.* |
| **Azure Stack Hub** | Older Azure-consistent appliance (pre-Azure Local rebrand) | Azure Local / Arc | Stack Hub is the legacy Azure-consistent-cloud-in-a-box offering, being superseded by Azure Local. Not directly related to Arc (though Stack Hub resources can be Arc-connected). *Not in current ROADMAP scope.* |
| **Azure VMware Solution (AVS)** | VMware vSphere on dedicated Azure hardware | Arc-enabled VMware | AVS runs VMware in Microsoft's datacenters; Arc-enabled VMware manages the customer's existing on-prem VMware. Different answers to different questions — AVS when lifting VMware estates into cloud, Arc-enabled VMware when staying on-prem with unified management. |
| **AWS Systems Manager + Systems Manager Hybrid** | AWS's on-prem-management-from-AWS story | Azure Arc | Competitive — Systems Manager projects on-prem resources into AWS for management; Arc does the equivalent for Azure. The mental model is the same; the ecosystems differ. |
| **Google Anthos** | Google's hybrid / multi-cloud K8s + services platform | Arc-enabled Kubernetes | Anthos is closest to Arc-enabled Kubernetes in scope — multi-cloud K8s management from a cloud-vendor control plane. Narrower than Arc's breadth (Arc covers servers + SQL + data services + VMware beyond K8s). |
| **VMware Tanzu / VMware Aria (vRealize)** | VMware's hybrid-cloud management suite | Arc | Tanzu for K8s fleet management, Aria for multi-cloud operations. Competitive with Arc in VMware-shop accounts that aren't committed to the Azure control plane. |
| **[[Microsoft Defender for Cloud]] multicloud (without Arc)** | CSPM for AWS / GCP accounts via AWS-Connector / GCP-Connector | Arc | Defender for Cloud has a **direct** AWS/GCP connector (no per-resource agents required) for posture management. **Arc is required** for Defender for Servers *workload protection* on AWS EC2 / GCE instances — the CSPM surface is agentless, the workload protection surface needs Arc agents. Don't conflate the two. |

**Rule of thumb:** Arc = manage where it is. Azure Migrate = move it to Azure. Azure Local = run Azure-consistent workloads on customer hardware. For hybrid deals, customers often need all three — Arc for unified management now, Azure Migrate for eventual cloud moves, Azure Local for workloads that can never leave the customer's datacenter.

## Where it surfaces

- **Azure portal** → Azure Arc (Servers, Kubernetes clusters, Data Services, SQL Server, VMware vSphere, SCVMM). *GA.*
- **Azure CLI** — `az connectedmachine`, `az connectedk8s`, `az arcdata`, `az connectedvmware` command families. *GA.*
- **Azure Connected Machine Agent** — the on-prem / non-Azure server side; installs on Windows Server and Linux, registers the machine. *GA.*
- **Arc agents on Kubernetes** — deployed as pods in the `azure-arc` namespace when a cluster is connected. *GA.*
- **Azure Monitor** + Log Analytics — Arc resources surface as data sources alongside Azure-native resources. *GA.*
- **Microsoft Defender portal** — Arc-connected servers, clusters, SQL instances appear in Defender posture + alerts views. *GA.*
- **[[Microsoft Sentinel]]** — Arc-connected servers' logs flow through the AMA connector. *GA.*
- **Bicep / Terraform / ARM** — Arc resource definitions (less commonly used than native Azure resource types, but supported). *GA.*

## Recommended companions

- [[Microsoft Defender for Cloud]] + Defender for Servers P1/P2 — the primary Arc adoption driver; pair on day one.
- [[Microsoft Defender for Endpoint]] — deploys as an Arc extension for server workload protection.
- [[Azure Monitor]] Log Analytics + Azure Monitor Agent — observability on Arc-connected servers.
- Azure Update Manager — cross-cloud patching; single pane for Azure VMs + Arc-connected servers.
- [[Microsoft Sentinel]] — SIEM for Arc-connected security events.
- [[Azure Migrate]] — if the long-term plan includes moving some Arc-managed workloads to Azure-native.
- [[Azure Local]] — for hardware refresh decisions where on-prem Azure-consistency is valuable (AKS Arc, Azure-managed VMs, Arc-enabled data services all integrate natively).
- [[Microsoft Entra ID]] — Entra ID-based SSH authentication for Linux servers; group-based Azure RBAC on Arc resources.

## VAR positioning

- **Arc's single biggest deal driver is Defender for Servers on non-Azure estates.** Customers with hybrid footprints — on-prem Windows/Linux servers, AWS EC2 fleets, GCP Compute Engine instances — need Defender for Servers P1 or P2 to match their Azure-resident security posture. Arc is the free substrate that makes Defender for Servers work on those non-Azure resources. **When pitching Defender for Servers to hybrid customers, Arc is the on-ramp**; the Arc cost is zero, the Defender cost is the conversation. Position Arc as "turn on the management plane, then the security products light up across your whole estate."
- **Pay-as-you-go SQL Server is the 2024+ licensing-refresh lever.** Customers with large on-prem SQL Server deployments facing SA renewal can evaluate Arc-billed subscription licensing as an alternative. For variable-utilization SQL workloads (dev, test, seasonal apps, reporting environments), subscription billing can be materially cheaper than perpetual+SA. The math depends on current SA posture — model it before quoting. Perfect conversation at SA renewal time; generally the wrong conversation mid-term.
- **Hybrid management is the Microsoft-wins-on-breadth story.** Competing multi-cloud management offerings (AWS Systems Manager, Google Anthos, VMware Aria) each handle specific surfaces well but don't match Arc's breadth (servers + K8s + SQL Server + data services + VMware vSphere all in one control plane). For customers with genuinely mixed estates (on-prem + AWS + GCP + their VMware), Arc's surface breadth outperforms point-solution multi-cloud tooling.
- **AKS Arc is the hybrid-Kubernetes story.** For customers with data-residency or latency requirements blocking a pure-cloud K8s deployment, AKS Arc on Azure Local delivers the AKS management experience on customer hardware. Arc ties it back to the Azure control plane for unified governance across cloud AKS + on-prem AKS Arc clusters. Niche deal shape but growing in regulated industries (financial services, healthcare, government, manufacturing with ITAR-regulated workloads).
- **Free core plus paid extensions is the "land and expand" motion.** Customers can adopt Arc at zero cost (install agents, register servers, get into Azure portal) and then incrementally turn on paid services — Defender, Log Analytics, Update Manager premium, Sentinel. This reduces initial-decision friction and creates multiple expansion conversations post-adoption. Encourage pilot-scale Arc deployments explicitly; each one becomes an onboarding pipeline for paid attach.
- **Arc is NOT a workload-migration tool.** A common customer misconception: "Arc moves my on-prem servers to Azure." It doesn't. The workload runs where it ran; Arc projects it for management purposes only. Clarify this in early conversations to avoid expectation mismatches. For actual migration, [[Azure Migrate]] is the tool; Arc is often the intermediate management layer customers use while planning or deferring migrations.
- **Use Arc to unlock Microsoft security modernization without a cloud migration.** Customers with "can't move to the cloud yet" constraints still have security-modernization budget. Arc + Defender for Cloud + Defender for Servers + Sentinel delivers cloud-native SOC tooling on their existing estate. The pitch: "you don't have to move to Azure to modernize your security stack — Arc lets the tools work where your workloads already live." This is a strong angle with regulated-industry customers under regulator pressure to modernize security.
- **Competitive landscape:**
  - **AWS Systems Manager + AWS Outposts + AWS Anywhere** — AWS's hybrid story. Systems Manager handles the on-prem-projected-into-AWS management; Outposts + Anywhere are the hardware + K8s on-prem offerings. Wins in AWS-shop accounts. Loses on surface breadth (no managed-SQL equivalent for on-prem, weaker Kubernetes-fleet governance).
  - **Google Anthos** — Google's multi-cloud K8s + services platform. Technically mature; narrower in scope than Arc (K8s-focused). Wins in Google-data-platform accounts. Loses on Microsoft-stack integration and breadth.
  - **VMware Tanzu / VMware Aria (vRealize suite post-Broadcom)** — VMware's multi-cloud management suite. Strong in VMware-shop accounts. Tanzu covers K8s governance; Aria covers multi-cloud operations. Competitive with Arc where VMware is the incumbent management plane. Loses in accounts seeking consolidation to a single cloud control plane (especially accounts already Microsoft-heavy).
  - **Red Hat Advanced Cluster Management (ACM) / OpenShift Platform Plus** — OpenShift's multi-cluster-K8s management. Competitive with Arc-enabled Kubernetes specifically. Wins in OpenShift-shop accounts.
  - **Self-managed (Ansible + Terraform + Prometheus + etc.)** — many customers still manage hybrid estates with open-source tooling. Arc competes on the Azure-native integration story; self-managed wins on cost-transparency and tooling flexibility.
- **Positioning vs those competitors:** Azure's wins are **surface breadth** (six Arc-enabled resource types vs AWS/Google's narrower coverage), **free core plane** (no per-resource management fees where competitors often charge), **Microsoft-tenant integration** (Entra RBAC, Sentinel SIEM, Defender XDR — the consolidated Microsoft security-stack integration works seamlessly on Arc-connected resources), and **Pay-as-you-go SQL Server licensing** (no AWS / GCP equivalent). **Where Azure loses:** AWS-native customers who've standardized on Systems Manager for operations see minimal value in Arc; accounts where the dominant non-Azure estate is GCP with strong Anthos adoption already; VMware-shop accounts fully bought into Aria / Tanzu.
- **Don't quote Arc as a product sale — quote it as a enabler.** Arc itself is free. The deal is always Defender for Servers / Defender for SQL / Sentinel / Pay-as-you-go SQL / Update Manager premium. Position Arc as "the free layer that makes all this work," not as a priced product. Customers who expect Arc to have its own price tag will be confused; customers who understand Arc as infrastructure enabling paid services will correctly evaluate the full stack.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure Virtual Machines]] — Azure-native VM counterpart; Arc-enabled servers inherit the same Defender / Monitor / Update Manager experience
- [[Azure Kubernetes Service]] — Azure-native K8s counterpart; AKS Arc is the on-prem extension
- [[Azure Local]] — Azure-consistent on-prem hardware; paired with Arc for unified management
- [[Azure Migrate]] — migration tool; complementary to Arc (Arc manages in place, Migrate moves)
- [[Microsoft Defender for Cloud]] — the primary paid service layered on Arc-connected resources
- [[Microsoft Defender for Endpoint]] — Defender for Servers' MDE component, deployed as an Arc extension
- [[Azure Monitor]] — observability across Arc + Azure resources
- [[Microsoft Sentinel]] — SIEM for Arc-connected server logs
- [[Microsoft Entra ID]] — RBAC + Entra ID SSH for Arc-connected servers

## External links

- [Azure Arc documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/azure-arc/)
- [Azure Arc pricing](https://azure.microsoft.com/en-us/pricing/details/azure-arc/)
- [Arc-enabled servers overview](https://learn.microsoft.com/en-us/azure/azure-arc/servers/overview)
- [Arc-enabled Kubernetes overview](https://learn.microsoft.com/en-us/azure/azure-arc/kubernetes/overview)
- [Pay-as-you-go SQL Server licensing through Arc](https://learn.microsoft.com/en-us/azure/azure-arc/servers/pay-as-you-go-licensing)
