---
type: product
suite: Azure
category: compute
pillars: [Azure]
deployment-model: [cloud]
aliases: [ACA, Container Apps, Azure Container Apps]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure Kubernetes Service]]"
  - "[[Azure App Service]]"
  - "[[Azure Functions]]"
  - "[[Azure Virtual Machines]]"
  - "[[Azure Savings Plan for Compute]]"
  - "[[Azure Monitor]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Microsoft Entra ID]]"
tags: [product, azure, containers, serverless, compute]
url: https://learn.microsoft.com/en-us/azure/container-apps/
---

# Azure Container Apps

> **Serverless containers built on Kubernetes + KEDA + Dapr — without the Kubernetes.** The "I want to run containers but don't want to run a cluster" answer in Azure's compute portfolio. Deploy a container image, get automatic scale (including scale-to-zero), managed ingress, revision-based rollouts with traffic splitting, optional Dapr sidecars for service-invocation / pub-sub / state, and KEDA-based event-driven autoscale. Three workload profile types — **Consumption** (shared, per-second billing, scale-to-zero, including serverless GPU SKUs), **Dedicated** (customer-reserved capacity, per-node billing, general-purpose / memory-optimized / confidential / GPU form factors), and **Flex** (preview, blends Consumption-style billing with single-tenant compute and larger replica sizes). Competitive vs AWS Fargate / App Runner, Google Cloud Run, Fly.io. Often the **right answer** for containerized workloads on Azure when the customer doesn't need [[Azure Kubernetes Service|AKS]]' full cluster-admin surface.

## What it is

Container Apps is built on **AKS + KEDA + Dapr + Envoy**, but Microsoft owns all the Kubernetes operations — the customer never sees a node, scheduler, or `kubectl`. The customer provides a container image and declarative configuration (ingress, scale rules, env vars, secrets, probes, revisions); Container Apps handles everything below.

### Core concepts

- **Environment** — the deployment boundary that groups Container Apps sharing VNet, Log Analytics, Dapr configuration, and workload profile capacity. One environment per application-set (dev, staging, prod typically get separate environments).
- **Container App (the resource)** — a single deployable unit; can have multiple container *instances* (replicas) based on scale rules. Supports one or more sidecar containers per replica (for Dapr, for custom proxies).
- **Revisions** — immutable snapshots of a Container App's configuration. New deployments create a new revision; traffic can be split across revisions (A/B tests, blue-green, canary). Active revision management is built-in — no add-on controller, no manual YAML.
- **Jobs** (separate resource type) — one-off or scheduled container runs; for batch workloads, CI agents, data-processing jobs that aren't continuously running. Manual, scheduled (cron), or event-triggered.
- **Workload profiles** — Container Apps' way of mixing shared and dedicated capacity within an environment. Consumption profile = shared, per-second billing, scale-to-zero (with serverless GPU SKUs available in select regions). Dedicated profiles = customer-reserved per-node capacity in general-purpose, memory-optimized, confidential-compute (preview), or GPU form factors. Flex profile (preview) = single-tenant compute pool with Consumption-style billing plus a dedicated management fee, larger replica sizes, planned-maintenance windows; can't scale to zero. Each environment includes a default Consumption profile by default.

### KEDA-based autoscale

Container Apps uses **KEDA (Kubernetes Event-Driven Autoscaling)** as its scaling primitive — scale rules can be driven by any KEDA-supported event source: HTTP concurrency, CPU, memory, queue depth (Service Bus, Storage queues), Kafka lag, Cosmos DB change feed, Redis streams, custom metrics, or scheduled. This is a substantial upgrade over App Service's CPU/memory-only autoscale — Container Apps can scale on *work to be done*, not just server load.

Scale-to-zero on Consumption profile means idle apps pay nothing for compute (storage + logs still meter). This is the **primary differentiator vs App Service** for workloads with bursty or infrequent traffic.

### Dapr integration

**Dapr (Distributed Application Runtime)** is first-class in Container Apps — enable per app, get sidecar-delivered service-invocation, pub-sub, state management, secrets, bindings to ~80 external systems without SDKs. Useful for microservices architectures that don't want to hand-roll the plumbing. Optional; most Container Apps workloads don't use Dapr.

### Managed ingress + Envoy

Container Apps ships with **managed Envoy ingress** — HTTPS terminated at the environment edge, TLS certs auto-provisioned, custom domains, session affinity, per-app ingress configured declaratively. No ingress controller to install.

### Functions on Container Apps

[[Azure Functions]] can be deployed as a container into a Container Apps environment — the Functions programming model with Container Apps' scale semantics. Useful when the customer wants the Functions bindings model but needs custom runtime deps or full containerization.

### GPU workload profiles (GA 2024)

Two GPU paths today: **Dedicated GPU profiles** (NC24-A100 / NC48-A100 / NC96-A100 — A100 only; West US 3 + North Europe regions; per-node billing; capacity by support-ticket request), and **Consumption GPU profiles** (Consumption-GPU-NC24-A100 + Consumption-GPU-NC8as-T4 — A100 or T4; serverless-style scale-to-zero; billed per replica). H100 / MI300X / ND-family SKUs are not in Container Apps GPU profiles today — those run on AKS GPU node pools or Azure VMs directly. Growing use case as customer AI inference moves out of experimentation into production.

### Integrations (status-tagged)

- **[[Microsoft Entra ID]]** — Easy Auth-style managed authentication; Managed Identity for Azure-resource access. *GA today.*
- **[[Microsoft Defender for Cloud]] Defender for Containers** — runtime threat detection + image scanning for Container Apps. *GA today.*
- **[[Azure Monitor]] + Log Analytics + Application Insights** — metrics, logs, distributed tracing. *GA today.*
- **[[Azure Container Registry]]** — image source with Managed Identity-authenticated pulls. *GA today.*
- **GitHub Actions / [[Azure DevOps]] pipelines** — `azure/container-apps-deploy` action / ADO task. *GA today.*
- **VNet integration + Private Endpoints** — deploy in customer VNet; internal ingress. *GA today.*

## Pricing model

Mixed model — per-second on Consumption, per-hour on Dedicated, with free grants.

### What meters

- **Consumption workload profile:**
  - **vCPU-seconds** — per-second billing on active replica vCPUs (~$0.000024 / vCPU-second, verify current rate).
  - **Memory-GB-seconds** — per-second billing on allocated memory.
  - **Requests** — per million HTTP requests after a monthly free grant (2 million free/month).
  - **Free grant** — 180,000 vCPU-seconds + 360,000 GB-seconds + 2M requests per subscription per month; typical small dev workloads fit inside.
  - **Scale-to-zero** — idle apps pay $0 for compute (storage + Log Analytics + any Dapr state stores still meter).
- **Dedicated workload profile:**
  - **Per-vCPU-hour + per-memory-hour** on profile-reserved capacity — always billing whether apps use the capacity or not.
  - Supported on Premium v3-class SKUs (D-family), memory-optimized SKUs (E-family), Confidential Compute (DC-family, UAE North only), and GPU SKUs (A100 only — NC24/48/96-A100; T4 in Consumption GPU only).
- **Environment-level meters:**
  - **Log Analytics ingestion** — per-GB.
  - **Storage** — per container app revisions, file share mounts, etc.
  - **Outbound networking** — standard Azure egress rates.

### Commercial levers

- **[[Azure Savings Plan for Compute]]** — applies to Dedicated workload profiles; flexible hourly commitment across Container Apps + VMs + App Service + Functions. **The primary commitment lever on steady-baseline Container Apps workloads.**
- **Free monthly grant** — 180,000 vCPU-seconds + 360,000 GB-seconds per subscription per month is generous — fits small dev/test workloads and lightly-used internal tools.
- **Scale-to-zero** — Consumption profile idle apps pay nothing; right-sizing min-replicas is the single largest cost optimization on Consumption workloads.
- **No Reservations** for Container Apps (unlike VMs / AKS node pools); Savings Plan is the commitment path.
- **No Hybrid Benefit** — Linux containers (the default) don't carry OS license charges; Windows container support on Container Apps is newer / narrower than App Service.
- **Dev/Test subscriptions** — Container Apps usage on Dev/Test subs bills at the same rate as Production; no special discount tier.

### Sizing estimates

Consumption workload cost depends entirely on active replica-seconds. A lightly-used webhook app running on average 0.1 vCPU + 0.25GB for 30 seconds per hour costs cents per month. A continuously-running microservice at 1 vCPU + 2GB runs ~$90/month on Consumption. Dedicated profile pricing resembles VM pricing — profile size × hours × region. **Don't quote without profiling actual replica-hours** — Consumption Container Apps cost varies by three orders of magnitude between "webhook" and "API gateway." TODO: reusable Container Apps sizing worksheet.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure Container Apps** (this note) | Serverless containers with managed K8s + KEDA + Dapr | [[Azure Kubernetes Service]] | **This is the key decision.** Container Apps abstracts Kubernetes entirely; AKS exposes it. Container Apps for customers who want containers but not cluster-admin responsibilities. AKS for customers with platform-engineering teams who want the full K8s surface. Mis-quoting Container Apps to a team already committed to Kubernetes frustrates them; mis-quoting AKS to a team that doesn't want K8s over-scopes the project. |
| **[[Azure App Service]]** | PaaS for long-running web apps (native runtimes or single containers) | Container Apps | App Service runs **single-image apps** (native runtime or one Docker container) on always-running instances. Container Apps runs **containerized microservices** with scale-to-zero, revision management, KEDA autoscale, optional Dapr. For a monolithic web app → App Service. For multi-service architectures or apps with bursty traffic that benefit from scale-to-zero → Container Apps. |
| **[[Azure Functions]]** | Event-driven FaaS | Container Apps | Functions runs **individual functions** (upload code matching a signature); Container Apps runs **containers** (bring a Dockerfile). Functions on Container Apps is the hybrid — Functions programming model deployed as a container. For event-driven glue code in a supported language → Functions. For containerized apps → Container Apps. |
| **[[Azure Virtual Machines]]** | IaaS | Container Apps | VMs when OS-level control is required; Container Apps when the customer wants to run a container and stop thinking about infrastructure. |
| **Azure Container Instances (ACI)** | Single-container serverless with no orchestration | Container Apps | ACI runs **one container** without scale rules, ingress, or service composition. Container Apps adds the orchestration, scale, ingress, and revision management ACI lacks. ACI for one-off tasks (CI jobs, disposable demos); Container Apps for applications. Virtual Nodes in AKS surface ACI into AKS; that's different from Container Apps. *ACI wikilink resolves as stub until later batch.* |
| **AWS Fargate (ECS) / AWS App Runner / Google Cloud Run / Fly.io / Koyeb / Railway** | Competing serverless-container services | Container Apps | See VAR positioning. Cloud Run is the closest architectural analog; Fargate is broader-scoped via ECS/EKS integration; App Runner is narrower. |

**Rule of thumb:** Container Apps for containerized workloads that want scale-to-zero and managed ingress without Kubernetes ops. AKS for Kubernetes-committed teams. App Service for non-containerized web apps. Functions for event-driven short-lived code.

## Where it surfaces

- **Azure portal** → Container Apps / Container App Environments. *GA.*
- **Azure CLI** — `az containerapp` command family. *GA.*
- **Bicep / Terraform / ARM** — declarative provisioning. *GA.*
- **GitHub Actions / [[Azure DevOps]] pipelines** — `azure/container-apps-deploy` / ADO tasks. *GA.*
- **Azure Monitor + Log Analytics + Application Insights** — operational telemetry. *GA.*
- **Microsoft Defender portal** — Defender for Containers alerts. *GA.*
- **VS Code Azure extension** — browse environments, view revisions, stream logs. *GA.*
- **Dapr CLI / SDKs** — for Dapr-enabled apps. *GA.*

## Recommended companions

- [[Azure Monitor]] + Application Insights — always-on APM and distributed tracing; environment-level Log Analytics workspace shared across apps.
- [[Microsoft Defender for Cloud]] + Defender for Containers — runtime threat detection + image scanning; important on Internet-facing Container Apps.
- [[Microsoft Entra ID]] — managed auth + Managed Identity for Azure-resource access without stored credentials.
- [[Azure Container Registry]] — image source with RBAC-bound pulls; vulnerability scanning integrates with Defender for Containers.
- Azure Key Vault — secrets mounted via references; no secrets in app config.
- [[Azure Savings Plan for Compute]] — Dedicated workload profile commitment.
- [[Azure Front Door]] / Application Gateway — CDN + WAF + global load balancing in front of Container Apps ingress.

## VAR positioning

- **Container Apps is the "serverless containers" default on Azure.** When a customer asks "how do I run my container on Azure," and they don't want Kubernetes, Container Apps is the right first answer. It's the middle ground between App Service (too constrained for containerized microservices) and AKS (too much ops load for teams without platform engineering). For greenfield containerized workloads in 2026, Container Apps is increasingly the first recommendation even where App Service used to be the default.
- **Scale-to-zero is the deal-shaping cost lever.** Workloads with bursty or infrequent traffic pay nothing when idle on Consumption profile — a real structural cost advantage vs always-on App Service plans or AKS node pools. Demo a scale-to-zero workload for a customer running App Service or AKS for low-traffic services; the cost delta is usually dramatic and drives the conversation.
- **KEDA autoscale unlocks scale-on-work-to-be-done.** App Service autoscales on CPU / memory / HTTP queue; Container Apps autoscales on Service Bus queue depth, Kafka lag, Redis stream lag, Cosmos DB change feed, custom metrics — anything KEDA supports. For event-processing workloads where CPU-based autoscale lags demand, KEDA is the right primitive. Lead with this for data-pipeline-heavy deals.
- **Functions-on-Container-Apps is the "Functions with custom runtime" unlock.** Customers who love the Functions programming model but can't fit their workload into the supported language list can deploy Functions as a container into Container Apps. They get Functions bindings + Container Apps scale + custom runtime. Narrow use case but valuable when it fits.
- **GPU workload profiles serve AI inference demand.** Customers moving AI inference out of experimentation into production need GPU-backed runtime infrastructure. Container Apps Dedicated GPU profiles (NC-A100 only, A100 GPU) and Consumption GPU profiles (A100 + T4) give serverless-style autoscaling on GPU containers — no AKS cluster needed. Growing demand in 2025-2026 as organizations deploy open-weight models (Llama, Mistral, Phi) alongside [[Azure OpenAI Service]].
- **The Kubernetes question should be asked explicitly.** For containerized-workload deals, the first question to the customer's technical lead should be: "do you want Kubernetes?" If yes → AKS conversation. If no → Container Apps conversation. If "we're not sure yet" → start on Container Apps; customers can migrate to AKS later more easily than the reverse. Teams that start on AKS without K8s expertise end up under-utilizing clusters and resenting the ops load.
- **Dapr is optional — don't force it.** Container Apps has first-class Dapr support, but most customers don't need Dapr. Dapr is the right answer for polyglot microservices architectures where teams want uniform pub/sub, state, and secret-access primitives across languages. For a simple containerized web app, Dapr is over-scoped. Don't sell Dapr as a Container Apps requirement; surface it only when the customer's architecture benefits.
- **Competitive landscape:**
  - **AWS Fargate (ECS / EKS)** — AWS's serverless-containers offering; ECS Fargate for ECS workloads, EKS Fargate for K8s workloads. Broader AWS-ecosystem integration. Wins in AWS-shop accounts. Loses on Entra integration and Azure-data-stack binding depth.
  - **AWS App Runner** — AWS's closer analog to Container Apps; simpler than Fargate, narrower scope. Wins in AWS-shop accounts with simple web-app deployment needs.
  - **Google Cloud Run** — the closest architectural analog to Container Apps; serverless-container runtime with scale-to-zero, revision management, concurrency-based autoscale. Wins in Google-shop accounts and with teams that value Google's Kubernetes lineage (Cloud Run is built on Knative, Google's upstream serverless-container project). Loses on Microsoft-tenant integration.
  - **Fly.io, Koyeb, Railway, Render** — developer-focused global-region container runtimes. Win on developer experience for small teams and latency-sensitive global deployments. Lose on enterprise governance and Azure integration.
  - **Self-hosted on AKS** — customers already committed to K8s will run the same workloads on AKS directly. Container Apps and AKS are complements in a portfolio, not usually competitors for the same team's budget.
- **Positioning vs those competitors:** Azure's wins are **tenant-native Entra + Managed Identity** (simpler than Fargate's IAM story for Azure-resource access), **Dapr integration out-of-box** (not a separate install; Cloud Run requires Knative + Istio-equivalent manual wiring for similar patterns), **Functions on Container Apps** (hybrid Functions-plus-container story; Cloud Run Functions is comparable but less mature), and **AKS escape hatch** (customers can graduate to AKS Arc-enabled management when complexity demands). **Where Azure loses:** Cloud Run has architectural parity and Google's deeper Kubernetes credibility in K8s-skeptical accounts; Fly.io / Koyeb / Railway win on developer-experience polish for small teams.
- **Don't quote Container Apps for monolithic web apps.** Customers with a single web app (no microservices, no event-driven patterns) are often better served by App Service — simpler pricing, more mature deployment slots, less container-image management overhead. Container Apps shines when the customer has multiple services, needs scale-to-zero, or has event-driven workloads. For "deploy one web app to a URL," App Service is cleaner.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure Kubernetes Service]] — the "I want Kubernetes" alternative; Container Apps abstracts the cluster away
- [[Azure App Service]] — non-containerized PaaS sibling
- [[Azure Functions]] — FaaS sibling; can deploy as containers into Container Apps
- [[Azure Virtual Machines]] — IaaS last-resort when serverless options don't fit
- [[Azure Savings Plan for Compute]] — Dedicated workload profile commitment lever
- [[Azure Monitor]] — operational telemetry via Application Insights
- [[Microsoft Defender for Cloud]] — Defender for Containers runtime + posture
- [[Microsoft Entra ID]] — managed auth + Managed Identity

## External links

- [Container Apps documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Container Apps pricing](https://azure.microsoft.com/en-us/pricing/details/container-apps/)
- [Container Apps workload profiles](https://learn.microsoft.com/en-us/azure/container-apps/workload-profiles-overview)
- [KEDA scalers for Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/scale-app)
- [Dapr on Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/dapr-overview)
