---
type: product
suite: Azure
category: compute
pillars: [Azure]
deployment-model: [cloud]
aliases: [AKS, Azure Kubernetes]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure Virtual Machines]]"
  - "[[Azure Container Apps]]"
  - "[[Azure App Service]]"
  - "[[Azure Functions]]"
  - "[[Azure Arc]]"
  - "[[Azure Reservations]]"
  - "[[Azure Savings Plan for Compute]]"
  - "[[Azure Hybrid Benefit]]"
  - "[[Azure Monitor]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Microsoft Entra ID]]"
tags: [product, azure, kubernetes, containers, compute]
url: https://learn.microsoft.com/en-us/azure/aks/
---

# Azure Kubernetes Service

> **Microsoft's managed Kubernetes.** Microsoft operates the control plane (API server, scheduler, etcd); the customer runs worker-node pools on Azure VMs and deploys workloads using standard Kubernetes manifests, Helm, GitOps, and the rest of the CNCF toolchain. Three service tiers — **Free** (no SLA; learning / dev), **Standard** (99.95% SLA, the production default), **Premium** (99.99% multi-zone SLA + Long-Term Support for older Kubernetes versions). Two flavors — **AKS (standard)** for full cluster-admin control, and **AKS Automatic** (GA 2024) for opinionated Microsoft-managed defaults with Microsoft owning upgrades, security baselines, and scale decisions. Worker nodes bill like [[Azure Virtual Machines]], so [[Azure Reservations]], [[Azure Savings Plan for Compute]], [[Azure Hybrid Benefit]] (Windows containers on Windows Server nodes), and Spot node pools all apply. For customers who actively want Kubernetes — if they don't, [[Azure Container Apps]] or [[Azure App Service]] deliver faster time-to-value.

## What it is

AKS delivers **Kubernetes without the control-plane operations work**. Microsoft runs the API server, etcd, scheduler, and controller manager; the customer runs worker nodes (system pool + user pools) and everything above — workloads, ingress, secrets, GitOps, observability.

### Control plane vs node pools

- **Control plane** — Microsoft-managed. Free on Free tier (no SLA); $0.10/cluster-hour on Standard (99.95% SLA); $0.60/cluster-hour on Premium (99.99% multi-zone SLA + Kubernetes Long-Term Support — can run on versions beyond Microsoft's standard upstream-support window).
- **Node pools** — customer-provisioned VMs organized into pools. System pool (runs AKS add-ons, minimum 1 node) + any number of user pools. Mix Linux and Windows pools, size families, Spot pools, and zones within a cluster. Each pool uses a [[Azure Virtual Machines|VM]] SKU and bills as VMs.

### Integrated Azure features (status-tagged)

AKS is differentiated from vanilla upstream Kubernetes by a set of Azure integrations Microsoft maintains as managed add-ons:

- **Microsoft Entra ID integration** — cluster RBAC tied to Entra groups; kubectl auth via `az` CLI or kubelogin. *GA today.*
- **Azure RBAC for Kubernetes** — optionally use Azure RBAC instead of (or alongside) native Kubernetes RBAC. *GA today.*
- **Managed Identity / Workload Identity** — pods authenticate to Azure services (Key Vault, SQL, Storage) with no stored credentials. Workload Identity replaces the deprecated Azure AD Pod Identity. *GA today.*
- **Managed ingress + Application Gateway Ingress Controller (AGIC)** — Microsoft-maintained NGINX ingress add-on; or use Application Gateway as managed ingress. *GA today.*
- **Container Storage Interface (CSI) drivers** — Azure Disk, Azure File, Azure Blob as Kubernetes persistent volumes. *GA today.*
- **Cluster autoscaler + KEDA** — node-level + pod-level autoscaling driven by metrics or event counts. *GA today.*
- **GitOps via Flux v2** — managed Flux add-on; deploy applications by committing to Git, no CI pipeline required for the delivery step. *GA today.*
- **Azure Policy for Kubernetes** — Gatekeeper-based policy enforcement via Azure Policy. *GA today.*
- **Azure Monitor Container Insights** — cluster + node + pod metrics, Prometheus-compatible scrape, log ingestion to Log Analytics. *GA today.*
- **Managed Prometheus + managed Grafana** — Azure-hosted Prometheus-compatible metrics store + Grafana dashboards; Microsoft operates both. *GA today.*
- **[[Microsoft Defender for Cloud]] Defender for Containers** — runtime threat detection for AKS workloads; image-vulnerability scanning; posture management. *GA today.*
- **Confidential Containers** — AMD SEV-SNP / Intel TDX isolation for pods where even the node OS shouldn't see pod memory. *GA today on supported node SKUs.*
- **Virtual Nodes (ACI)** — burst to serverless containers on Azure Container Instances for spike traffic; limited feature support, narrow use case. *GA today, narrower adoption.*

### AKS Automatic

Released 2024, **AKS Automatic** is a different operational contract: Microsoft sets sensible defaults (node pool sizing, node auto-upgrade, Azure Policy baselines, network policies, image scanning, RBAC integration) and manages upgrades end-to-end. The customer hands over cluster-admin-level decisions in exchange for dramatically less ops work. Positioned as the starting point for customers adopting AKS who don't have a platform-engineering team — closer to a managed-service contract than a managed-control-plane service.

**Pod-readiness financial SLA (AKS Automatic exclusive):** financially-backed guarantee that **99.9% of qualifying pod-readiness operations complete within 5 minutes** — covers pod scheduling and node provisioning together. The only AKS tier with a workload-level (not control-plane-level) SLA; meaningful for spike-scaling web/API workloads, event-driven consumers, and CI/CD batch jobs where unpredictable pod-startup time breaks SLOs. No configuration required.

### AKS Arc (AKS on Azure Local)

AKS can also be deployed **on-prem** on [[Azure Local]] / Azure Stack HCI hardware as the hybrid / edge flavor. Worker nodes run on customer-owned hypervisors; the cluster projects into Azure via [[Azure Arc]] for policy, monitoring, and GitOps. Separate product story from AKS-on-Azure; referenced here for cross-linking.

## Pricing model

Two-part billing: **control plane** (by tier) + **node pools** (by VM SKU × hours).

### What meters

- **Control plane tier** — Free ($0/hour; no SLA), Standard ($0.10/cluster-hour — ~$72/month), Premium ($0.60/cluster-hour — ~$432/month, includes Long-Term Support for older K8s versions).
- **Node pools** — each node bills as a VM at its SKU rate in the region. Windows containers on Windows Server nodes incur the Windows license surcharge (see Hybrid Benefit below).
- **Attached resources** — Azure Disks / Files / Blobs for persistent volumes, Azure Load Balancer for services, Public IPs, Private Endpoints, etc.
- **Observability** — Azure Monitor Container Insights log ingestion, managed Prometheus metrics, managed Grafana.
- **Defender for Containers** — per-core (vCPU) / month on protected nodes.
- **AKS Automatic** — Standard control plane tier pricing + a per-cluster Automatic fee (verify current Microsoft pricing before quoting).

### Commercial levers

- **[[Azure Reservations]]** — apply to node pool VMs exactly like standalone VMs; 1-yr or 3-yr commitments cut node cost 30-70%. **Primary cost lever on steady-state AKS workloads.**
- **[[Azure Savings Plan for Compute]]** — hourly-commitment discount flexing across AKS node pools + VMs + App Service + Functions Premium + Container Apps. More flexible than Reservations when workloads shift between services.
- **[[Azure Hybrid Benefit]]** — applies to **Windows Server containers on Windows Server node pools**. Customers running .NET Framework workloads on Windows nodes can BYOL Windows Server licenses for significant node savings. Doesn't apply to Linux node pools.
- **Spot node pools** — up to 90% off PAYG for interruptible workloads (batch, CI/CD, stateless processing). Mix Spot and on-demand user pools within a cluster; taints + tolerations route workloads appropriately.
- **Cluster autoscaler + scale-to-zero user pools** — non-production pools can scale to zero overnight; autoscaler adds capacity when workload demand spikes. Large savings on dev/test clusters.
- **Free control plane on non-SLA workloads** — dev / test / sandbox clusters can use Free tier; production uses Standard or Premium.

### Sizing estimates

AKS cost is dominated by **node pool cost**, not control plane. A small production cluster (3 × D4s v5 nodes + Standard control plane) runs ~$600/month PAYG; mid-size (12 × D8s v5) ~$3,000/month; large (30+ nodes with mix of pools + GPUs for ML) $15,000-50,000+/month. Defender for Containers adds ~$7/vCPU/month. **Don't quote AKS $/month without a capacity exercise** — cluster sizing is an engineering conversation, not a catalog lookup. TODO: reusable AKS sizing worksheet.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure Kubernetes Service** (this note) | Managed Kubernetes — customer owns cluster-admin decisions above the control plane | [[Azure Container Apps]] | Container Apps is **Kubernetes-as-a-hidden-implementation-detail** — Dapr + KEDA + managed runtime with no cluster to admin. AKS is **Kubernetes-in-the-open** — every K8s primitive, CRD, operator, GitOps pipeline available. Container Apps for customers who want containers without Kubernetes; AKS for customers who want Kubernetes. |
| **[[Azure App Service]]** | PaaS for long-running web apps | AKS | App Service if the customer's answer to "where do I deploy this web app" is "a URL, handle the rest for me." AKS if the answer is "a Kubernetes cluster I control." Very different operating models; both valid. |
| **[[Azure Functions]]** | Event-driven FaaS | AKS | Functions for short-lived event handlers. AKS for long-running orchestrated workloads. Functions-on-Kubernetes is supported but rare — typically hosted in AKS only when the customer has standardized their whole stack on K8s. |
| **[[Azure Virtual Machines]]** | IaaS | AKS | AKS worker nodes **are** VMs underneath. The abstraction is the point — AKS gives you Kubernetes; standalone VMs give you OS access. If the customer is considering "build K8s on VMs vs. AKS" — always AKS, unless there's a specific reason to self-manage (near-never). |
| **Azure Container Instances (ACI)** | Single-container serverless — run a container without a cluster | AKS | ACI is for one-off containers (CI job, short task, API demo). No scheduler, no orchestration, no services. Virtual Nodes surface ACI into AKS for burst scenarios. For anything that needs orchestration, AKS; for a disposable container, ACI. *ACI wikilink as stub until later batch.* |
| **Azure Service Fabric** | Microsoft's older microservices orchestration platform | AKS | Service Fabric predates Kubernetes adoption at Microsoft and remains used for specific legacy workloads (Azure SQL DB is built on it). New customer deployments should default to AKS; Service Fabric is maintenance-mode from a net-new-deal perspective. *Stub not planned in current ROADMAP.* |
| **Azure Red Hat OpenShift (ARO)** | Red Hat OpenShift managed on Azure, jointly operated by Microsoft + Red Hat | AKS | ARO is the Red Hat enterprise-K8s distribution with OpenShift's developer portal, integrated CI/CD, built-in ingress, and 9-year support contract. Wins where the customer is already committed to OpenShift — typical Red Hat shops. Loses on pricing and agility. *ARO not in current ROADMAP scope.* |
| **AKS Arc / AKS on Azure Local** | AKS deployed on customer-owned Azure Local hardware | AKS | Same product family, different deployment topology. AKS Arc for on-prem / edge / sovereign deployments; AKS (this note) for Azure-region deployment. |
| **AWS EKS / Google GKE / DigitalOcean Kubernetes / Linode LKE / Oracle OKE** | Competing managed Kubernetes services | AKS | See VAR positioning. GKE is the oldest and most opinionated; EKS is the broadest ecosystem; AKS wins on Microsoft-stack integration. |

**Rule of thumb:** AKS when the customer has committed to Kubernetes as their platform and has (or is building) a platform-engineering team. AKS Automatic when they want K8s but don't want to run it. Container Apps when they want containers without K8s. App Service when they want web apps without containers.

## Where it surfaces

- **Azure portal** → Kubernetes services. *GA.*
- **Azure CLI** — `az aks` command family; `az aks get-credentials` writes kubeconfig. *GA.*
- **kubectl** — standard Kubernetes CLI against the AKS API server. *GA.*
- **Helm + Flux + Argo CD + Kustomize** — standard CNCF tooling; nothing AKS-specific. *GA.*
- **Visual Studio Code Kubernetes extension** — cluster browser, log streaming, exec. *GA.*
- **GitHub Actions / [[Azure DevOps]] pipelines** — `azure/k8s-*` actions and ADO tasks. *GA.*
- **Azure Monitor Container Insights** — metrics + logs + alerts. *GA.*
- **Microsoft Defender portal** — Defender for Containers alerts + recommendations. *GA.*
- **Managed Grafana** — cluster dashboards. *GA.*
- **Bicep / Terraform (AzureRM + Kubernetes providers)** — declarative provisioning of cluster + workloads. *GA.*

## Recommended companions

- [[Azure Monitor]] + Container Insights + managed Prometheus + managed Grafana — observability baseline; attach on every production cluster.
- [[Microsoft Defender for Cloud]] + Defender for Containers — runtime threat detection + image scanning + posture; near-mandatory for production.
- [[Microsoft Entra ID]] — cluster RBAC + Workload Identity for pod-to-Azure-service auth.
- Azure Key Vault + CSI driver — secrets mounted into pods without env-var storage.
- [[Azure Container Registry]] (ACR) — registry integration for image pulls with managed identity; scanning via Defender for Containers. *Wikilink resolves as stub until later batch.*
- Azure Policy for Kubernetes — compliance guardrails (require resource limits, block privileged pods, enforce image sources).
- Flux v2 GitOps — deploy by committing to Git; eliminates "kubectl apply from laptop" anti-patterns.
- [[Azure Reservations]] / [[Azure Savings Plan for Compute]] — commitment levers on node pools.
- [[Azure Hybrid Benefit]] — Windows Server license BYOL on Windows node pools.
- [[Azure Arc]] — for multi-cluster / hybrid scenarios; AKS clusters can be Arc-enabled for unified management with AKS Arc + EKS + GKE clusters.

## VAR positioning

- **AKS is the "customer wants Kubernetes" conversation, not the "we need a container platform" conversation.** When the customer asks "which container runtime should we use on Azure," the first question is "do you want Kubernetes?" If yes — platform engineering team, GitOps workflows, CNCF ecosystem, multi-service orchestration — AKS. If no — they want containers but not K8s — Container Apps. If they haven't thought about it and just want to deploy a web app — App Service. **Misquoting AKS to an un-ready team is the most common AKS deal failure mode** — clusters under-used, platform-team burden never materializes, customer churns.
- **AKS Automatic is the answer for "we want K8s but don't want to run it."** For customers who've landed on Kubernetes-as-the-platform but lack a platform-engineering team, Automatic reduces the ops load dramatically — Microsoft owns upgrades, security baselines, policy enforcement. Position as the "K8s without the platform team" flavor; standard AKS is for customers who want the full cluster-admin surface.
- **Reservations + Hybrid Benefit are the dominant cost levers.** AKS cost is node-pool cost; node pools are VMs. Everything in the VM cost-lever conversation applies: 1-yr / 3-yr Reservations for baseline capacity, Hybrid Benefit on Windows Server node pools, Spot pools for interruptible workloads. **Reservation sales on AKS clusters drive most VAR margin on steady-state K8s deployments** — same motion as VM Reservations.
- **Spot pools for dev/test and batch.** Customers running CI/CD build agents, batch data processing, ML training experimentation on AKS should use Spot node pools — 90% discount. Mix Spot and on-demand pools within the cluster; taint Spot pools and tolerate on interruptible workloads. A services deliverable with immediate ROI on existing AKS deployments.
- **Defender for Containers is the security attach.** For production AKS clusters, Defender for Containers is near-mandatory — runtime threat detection (crypto-miner detection, command-injection detection), image-vulnerability scanning pre-deploy, posture management (misconfigurations, overly permissive RBAC). Per-vCPU-month pricing; usually $50-500/month on a typical production cluster. Quote alongside the cluster from day one — retrofitting security after a breach is expensive.
- **The AKS Arc story unlocks hybrid deals.** For customers with on-prem Kubernetes ambitions (data sovereignty, edge / retail / manufacturing locations, regulated industries), AKS Arc on [[Azure Local]] hardware extends the AKS experience to customer-owned datacenters. Arc-enabled AKS clusters inherit policy, monitoring, Defender, and GitOps from Azure. This is the honest "Microsoft's hybrid K8s story" — pair with [[Azure Arc]] governance for mixed on-prem + cloud K8s estates.
- **GitOps is the operational-maturity pitch.** Customers deploying to AKS via `kubectl apply` from developer laptops have predictable problems (drift, no audit trail, disaster recovery anxiety). Flux v2 managed add-on delivers GitOps in 15 minutes of config — repos become the source of truth, deployments are commits, rollback is `git revert`. Pair with [[Azure DevOps]] or GitHub for the full Microsoft-channel CI/CD story.
- **The Long-Term Support lever for Premium tier.** Customers pinned to an older Kubernetes version (legacy operator incompatibility, regulated-change-management, slow upgrade cycles) used to be forced off Kubernetes support by Microsoft's upstream-alignment policy. Premium tier's LTS extends version support significantly. For customers who ask "we're on K8s 1.28, when do we have to upgrade" — Premium tier buys breathing room.
- **Competitive landscape:**
  - **AWS EKS** — the market share leader in managed K8s; larger third-party ecosystem on AWS (marketplace operators, ISV integrations). Wins in AWS-shop accounts and greenfield K8s deployments where the team defaults to AWS. Loses in Microsoft-shop accounts on Entra integration, Hybrid Benefit for Windows containers, and Azure-data-stack integration depth.
  - **Google GKE** — the oldest managed K8s, most opinionated, strongest upstream-Kubernetes expertise (Google invented Kubernetes). Wins in Google-data-platform accounts and for teams that value Google's operational maturity. Loses in Microsoft-shop accounts.
  - **Red Hat OpenShift on Azure (ARO)** — jointly operated by Microsoft + Red Hat; OpenShift developer portal, integrated CI/CD (Tekton pipelines), strong enterprise support (9-year contracts). Wins in Red-Hat-shop accounts already committed to OpenShift. Loses on pricing and agility for greenfield deployments.
  - **DigitalOcean Kubernetes / Linode LKE / Oracle OKE / Civo** — smaller-scale / developer-focused managed K8s. Win on pricing in small deployments; lose on enterprise governance and integration depth.
  - **Self-managed on [[Azure Virtual Machines]] (kubeadm, Rancher, Tanzu Kubernetes Grid)** — customers who want complete control over the control plane. Near-always the wrong answer vs AKS — the operational burden of running etcd and upgrading the control plane rarely justifies the cost savings.
- **Positioning vs those competitors:** Azure wins on **Entra integration + Workload Identity** (cleaner pod-to-service auth than EKS IRSA for many customers), **Hybrid Benefit on Windows containers** (EKS has no equivalent — Windows container pods on AKS can be dramatically cheaper for .NET Framework workloads), **AKS Arc for hybrid** (EKS Anywhere exists but has narrower Microsoft-integration), and **tenant-native Defender for Containers** (the Microsoft Defender XDR integration pulls cluster signals into the broader SOC surface, hard to replicate on EKS without third-party tooling). **Where Azure loses:** pure-AWS customers with data gravity on AWS, teams that value GKE's upstream-Kubernetes leadership, and customers with deep OpenShift commitments where ARO's managed-OpenShift story wins over AKS.
- **Don't quote AKS to a team without Kubernetes experience.** Kubernetes has real learning-curve costs — a small team running AKS without platform-engineering maturity ends up with under-utilized clusters and ongoing ops burden that outweighs the benefits vs App Service or Container Apps. Ask: "does the customer have someone who knows Kubernetes?" If no, quote AKS Automatic or step back to Container Apps. If yes, AKS standard.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure Virtual Machines]] — node pools are VMs; all VM-tier pricing levers apply
- [[Azure Container Apps]] — Kubernetes-without-the-Kubernetes alternative
- [[Azure App Service]] — non-containerized alternative for long-running web apps
- [[Azure Functions]] — FaaS sibling for event-driven workloads
- [[Azure Arc]] — management plane for on-prem AKS (AKS Arc) and multi-cloud Kubernetes governance
- [[Azure Reservations]] — node-pool reservation discounts
- [[Azure Savings Plan for Compute]] — flexible commitment across compute services
- [[Azure Hybrid Benefit]] — Windows Server BYOL on Windows node pools
- [[Azure Monitor]] — Container Insights, managed Prometheus, managed Grafana
- [[Microsoft Defender for Cloud]] — Defender for Containers runtime + posture
- [[Microsoft Entra ID]] — cluster RBAC + Workload Identity

## External links

- [AKS documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/aks/)
- [AKS pricing](https://azure.microsoft.com/en-us/pricing/details/kubernetes-service/)
- [AKS Automatic overview](https://learn.microsoft.com/en-us/azure/aks/intro-aks-automatic)
- [AKS Long-Term Support](https://learn.microsoft.com/en-us/azure/aks/long-term-support)
- [Kubernetes versions and upgrade policy](https://learn.microsoft.com/en-us/azure/aks/supported-kubernetes-versions)
