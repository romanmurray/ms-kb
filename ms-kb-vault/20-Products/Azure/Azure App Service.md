---
type: product
suite: Azure
category: compute
pillars: [Azure]
deployment-model: [cloud]
aliases: [App Service, Azure App Service, Web Apps, Web App for Containers, Azure Web Apps]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure Virtual Machines]]"
  - "[[Azure Container Apps]]"
  - "[[Azure Kubernetes Service]]"
  - "[[Azure Functions]]"
  - "[[Azure Reservations]]"
  - "[[Azure Savings Plan for Compute]]"
  - "[[Azure Monitor]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Microsoft Entra ID]]"
tags: [product, azure, paas, web, compute]
url: https://learn.microsoft.com/en-us/azure/app-service/
---

# Azure App Service

> **Microsoft's PaaS for web apps, APIs, and mobile backends.** The "deploy code to a URL without touching an OS" answer — Microsoft manages the OS, runtime, patching, load balancer, TLS certificates, and scale-out; the customer brings source code or a container image. Supports .NET, Node.js, Python, Java, PHP, Ruby natively, plus any runtime via **Web App for Containers**. Plan tiers from **Free / Shared** (dev/test) through **Basic / Standard / Premium v3** (production) to **App Service Environment (ASE)** (isolated dedicated-tenant deployment for regulated customers). The first-choice compute for long-running web workloads on Azure when the customer doesn't need OS-level control. Competitive vs AWS Elastic Beanstalk / App Runner, Google App Engine / Cloud Run, Heroku, and modern PaaS players (Vercel, Netlify, Fly.io, Render).

## What it is

App Service is the **always-running web-app host** of the Azure compute portfolio. Where [[Azure Functions]] runs event-triggered short-lived code and [[Azure Container Apps]] runs containerized microservices with scale-to-zero, App Service runs **long-lived web servers** — a .NET web app, a Node.js Express API, a Python Flask app, a Java Spring Boot service, a WordPress deployment — on always-on instances billed per-hour.

### Application models

- **Web Apps (native runtimes)** — the customer pushes source code (git, ZIP deploy, FTP) or a published build; App Service runs it on managed Windows or Linux instances with the chosen runtime. No Dockerfile required.
- **Web App for Containers** — the customer pushes a Docker image (Linux or Windows container) to a registry; App Service runs it. Use when the native-runtime support doesn't match requirements (unusual Python version, non-standard runtime dependencies, Go / Rust / custom stacks).
- **API Apps / Mobile Apps** — legacy subcategories of App Service; the underlying compute is identical to Web Apps. "API App" and "Mobile App" exist mostly as portal categorizations; most new deployments are simply Web Apps.

### App Service plan tiers

An App Service plan is a **reserved pool of compute** that hosts one or more Web Apps. Plan tier dictates features and pricing:

- **Free / Shared (F1, D1)** — no SLA, shared compute, no custom domains on Free, limited compute quota. Dev/test and learning.
- **Basic (B1, B2, B3)** — single-tenant dedicated instances, custom domains + SSL, no autoscale, no staging slots. Small production workloads, internal apps.
- **Standard (S1, S2, S3)** — dedicated instances, autoscale, 5 staging/deployment slots, daily backups, VNet integration. Most small-to-mid production deployments land here.
- **Premium v3 (P0v3, P1v3, P2v3, P3v3, P4mv3, P5mv3)** — faster CPUs, more memory, more slots (20), improved autoscale, zone redundancy. The **modern default** for production workloads as of 2026. Premium v4 (Pv4 / Pmv4) is also published with newer hardware and underpins the Managed Instance preview; Premium v2 still publishes but is on the deprecation path.
- **Isolated v2 (I1v2, I2v2, I3v2)** — runs in an **App Service Environment (ASE v3)** — dedicated single-tenant deployment inside the customer's VNet. For regulated industries (financial services, government, healthcare) with network-isolation requirements. ASE v3 is the supported generation (v1/v2 retired).

### Deployment slots

A **slot** is an independent deployment environment on the same plan — `staging`, `prod`, `canary`, etc. Customers deploy to a slot, test, and **swap** into production with zero downtime (the swap is a VIP rotation, not a redeploy). Swap-with-warmup eliminates cold-start visibility to end users. Available on Standard+ tiers.

### Integrated features

- **Easy Auth** (App Service Authentication / Authorization) — built-in integration with [[Microsoft Entra ID]], Google, Facebook, Twitter, GitHub, Apple without code. Handles token validation, session management. *GA.*
- **Managed Certificates** — free TLS certs on custom domains; Microsoft-managed renewal. *GA.*
- **Custom domains + SNI SSL / IP SSL** — map the app to customer domains with DNS CNAME / TXT validation. *GA.*
- **VNet integration** — outbound calls to resources inside a customer VNet without exposing the app publicly; inbound via Private Endpoint. *GA on Standard+.*
- **Hybrid Connections** — outbound-only connectivity to on-prem resources via Service Bus relay; predates VNet integration, still useful for narrow hybrid scenarios. *GA.*
- **Managed Identity** — system-assigned or user-assigned Entra identity for accessing Azure resources (Key Vault, SQL, Storage). *GA today.*
- **App Service diagnostic tools** — Diagnose and solve problems blade, live logs, remote debugging, Kudu console (SCM site), performance baselines. *GA.*
- **Autoscale** — rule-based and schedule-based scale-out; scale-in/out driven by metrics (CPU, memory, HTTP queue length) or time of day. *GA on Standard+.*
- **Staging slots with percentage-based traffic routing** — A/B tests or canary releases. *GA.*

### Governance integrations (status-tagged)

- **[[Microsoft Defender for Cloud]] Defender for App Service plan** — threat detection for App Service (malicious tool uploads, dangling DNS, suspicious binaries). *GA today.*
- **[[Azure Monitor]] + Application Insights** — full APM: request tracing, dependency maps, live metrics, failures drill-down. *GA today.*
- **[[Microsoft Entra ID]] Easy Auth + Managed Identity** — SSO and credential-free Azure-resource access. *GA today.*
- **Azure Key Vault references in app settings** — app settings read from Key Vault via Managed Identity; no secrets in config. *GA today.*
- **[[Azure Front Door]] / Application Gateway integration** — CDN + WAF in front of App Service endpoints. *GA today.*

## Pricing model

Plan-based — the customer pays for the **App Service plan** (the compute pool), not per-app. A single plan can host dozens of apps sharing the same compute.

### What meters

- **App Service plan compute** — per-hour rate by tier × SKU × instance count × region. Apps on the plan don't add marginal compute cost.
- **Per-app features** — certain add-ons bill separately (IP SSL certs, advanced diagnostics, Azure SQL / Cosmos DB connections billed to those services).
- **Bandwidth** — outbound egress per-GB, standard Azure rates.
- **Storage** — deployment package + uploaded file content, per-GB.
- **Application Insights** — log ingestion and retention per-GB.
- **App Service Environment (ASE)** — stamp fee (hourly) + Isolated v2 instance rate. ASE is significantly more expensive than shared-tenant plans; only justified by isolation requirements.

### Commercial levers

- **[[Azure Reservations]]** — 1-yr / 3-yr reservations on **Premium v3** plans; ~30-55% off PAYG depending on term and region. The primary production-workload lever.
- **[[Azure Savings Plan for Compute]]** — hourly-commitment discount across Premium v3 / Isolated v2 instances plus [[Azure Functions]] Premium / Flex, [[Azure Container Apps]], VMs. More flexible than Reservations, smaller discount.
- **Free tier + Shared tier** — dev/test environments cost nothing (Free) or near-nothing (Shared). Common pattern: Free for dev, Standard/Premium v3 for staging + prod.
- **Dev/Test EA subscriptions** — reduced Windows-container pricing on dev/test subscription types.
- **Autoscale** — right-sizing during off-peak hours is the largest lever on workloads with diurnal traffic. Customers who leave Standard plans at 5 instances 24/7 when traffic only needs 1-2 overnight are overspending 3-4x.
- **Swap Windows plans to Linux plans where possible** — Windows App Service plans cost more than Linux for the same tier. Languages that run on both (Node, Python, Java, .NET Core / .NET 6+) are candidates for a Linux migration.
- **No Hybrid Benefit** — the App Service Windows-plan price includes Windows Server licensing; there is no BYOL lever comparable to Azure VMs' Hybrid Benefit.

### Sizing estimates

App Service plan cost scales by tier × instance count × region. A Premium v3 P1v3 single-instance runs ~$120/month PAYG in most regions; autoscaled to 4 instances during business hours runs ~$350/month. ASE deployments start ~$1,300/month (stamp fee) before instance charges. **Don't quote $/month without a right-sized plan decision** — customers commonly over-quote Premium when Standard suffices, or under-quote by forgetting ASE's stamp fee. TODO: capture right-sizing worksheet once deal-patterns stabilize.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure App Service** (this note) | PaaS for long-running web apps | [[Azure Container Apps]] | App Service runs **apps** (native runtime or single Docker container); Container Apps runs **containerized microservices** with Dapr + KEDA scale-to-zero. For a monolithic web app → App Service. For a containerized microservices architecture → Container Apps. Container Apps is newer (GA 2022) and increasingly chosen for greenfield containerized workloads; App Service still wins on native-runtime web-app simplicity. |
| **[[Azure Functions]]** | Event-driven serverless FaaS | App Service | Functions runs **short-lived** event handlers (webhooks, queue processors, scheduled jobs). App Service runs **always-on** web servers serving continuous traffic. Dedicated Functions hosting does run on an App Service plan, but the programming models differ — don't cross-port. |
| **[[Azure Kubernetes Service]]** | Managed Kubernetes | App Service | AKS is for customers who want Kubernetes — full orchestration control, CRDs, operator ecosystem, multi-service deployments with service mesh. App Service is for customers who don't want Kubernetes. Don't push App Service onto a team committed to K8s; don't push AKS onto a team that wants to deploy a web app and stop thinking about infrastructure. |
| **[[Azure Virtual Machines]]** | IaaS | App Service | VMs when the customer needs OS-level control; App Service when they don't. See VM note for the full decision framework. |
| **Azure Static Web Apps** | Static site hosting + integrated serverless APIs for JAMstack | App Service | Static Web Apps is **frontend-first** — optimized for React / Vue / Svelte / Next.js / Blazor WASM builds with a GitHub Actions / [[Azure DevOps]] build pipeline. App Service hosts server-rendered or server-side apps. Static Web Apps + Functions is the JAMstack pattern; App Service is the traditional web-app pattern. *Wikilink resolves as stub until later batch.* |
| **Web App for Containers** | Container-based App Service deployment | Azure App Service (standalone) | **Same product** — Web App for Containers is a deployment *mode* within App Service, not a separate SKU. Customers see "Web App for Containers" in the Azure portal as a creation flow; the resulting resource is a regular Web App with a container image as the deployment target. |
| **App Service Environment (ASE v3)** | Isolated single-tenant App Service deployment inside a VNet | App Service (shared-tenant) | ASE is a **deployment topology** of App Service, not a different product. Shared-tenant App Service (Standard, Premium v3) is multi-tenant by default; ASE v3 gives single-tenant isolation at significantly higher cost. For customers whose security review blocks multi-tenant PaaS, ASE. For everyone else, Premium v3 with VNet integration is equivalent functionally and dramatically cheaper. |
| **AWS Elastic Beanstalk / AWS App Runner / Google App Engine / Google Cloud Run / Heroku / Vercel / Netlify / Fly.io / Render** | Competing PaaS offerings | App Service | See VAR positioning. Each has a different sweet spot (Lambda-style, container-style, frontend-first). |

**Rule of thumb:** if the customer's workload is "a web app or REST API that runs continuously," App Service is the default Azure answer. If the answer needs to be more sophisticated (containerized microservices, Kubernetes, event-driven, OS-level access), climb or drop the abstraction ladder accordingly.

## Where it surfaces

- **Azure portal** → App Services / App Service plans. *GA.*
- **Azure CLI** — `az webapp`, `az appservice plan` command families. *GA.*
- **[[Visual Studio]] + VS Code Azure App Service extension** — right-click publish, streaming logs, remote debugging. *GA.*
- **Kudu / SCM site** (`<app>.scm.azurewebsites.net`) — deployment internals, file system access, process explorer, WebSSH. *GA.*
- **GitHub Actions / [[Azure DevOps]] pipelines** — CI/CD via `azure/webapps-deploy` action or ADO tasks. *GA.*
- **Bicep / Terraform / ARM** — declarative provisioning. *GA.*
- **Azure Mobile app** — iOS/Android basic ops. *GA.*

## Recommended companions

- [[Azure Monitor]] + Application Insights — default APM; attach on every production plan.
- [[Microsoft Defender for Cloud]] + Defender for App Service plan — threat detection; quote on production-tier deployments.
- [[Microsoft Entra ID]] — Easy Auth for SSO, Managed Identity for Azure-resource access.
- [[Azure Key Vault]] — secrets referenced from app settings via Managed Identity.
- [[Azure Front Door]] — CDN + WAF in front of App Service; global HTTP load-balancing + cache.
- Application Gateway — WAF + regional load-balancing if not using Front Door.
- [[Azure Reservations]] / [[Azure Savings Plan for Compute]] — commitment levers for Premium v3 / Isolated v2.
- Azure Bastion — if ASE v3, RDP/SSH to the dedicated infrastructure.

## VAR positioning

- **App Service is the greenfield default for web workloads on Azure.** When a customer asks "where do I deploy this web app on Azure," App Service is the right first answer 80% of the time — cheaper and simpler than VMs, more mature than Container Apps, less ops overhead than AKS, and a better fit than Functions for continuous-traffic apps. Quote a Standard or Premium v3 plan from the start; let the customer grow into higher tiers or out to Container Apps / AKS as complexity demands.
- **Premium v3 is the production default.** Premium v2 is retired; Standard works for small production but lacks zone redundancy. For any customer with SLA requirements, a Premium v3 plan in 2+ zones is the minimum recommended shape. Stack [[Azure Reservations]] (1-yr or 3-yr) on top for 30-55% off PAYG on the committed baseline.
- **Autoscale is where customer savings hide.** Most customers leave App Service plans at fixed instance counts, over-provisioning for peak. Rule-based autoscale (scale out on CPU > 60% for 5min, scale in on < 30% for 10min) on workloads with diurnal traffic routinely saves 40-60% on plan cost. This is a services deliverable with immediate ROI — perfect discovery-to-engagement wedge for existing App Service customers.
- **Linux plans beat Windows plans on cost where the runtime supports it.** Windows App Service plans bundle Windows Server licensing into the hourly rate; Linux plans don't. For .NET Core / .NET 6+, Node.js, Python, Java, PHP workloads — all of which run natively on Linux — migrating a Windows plan to Linux is a ~20-35% cost reduction with no functional trade-off. Check customer plans in health-check engagements.
- **ASE v3 only when justified.** Customers whose security teams block multi-tenant PaaS need ASE; everyone else should use Premium v3 with Private Endpoint inbound + VNet integration outbound, which gets VNet-isolated networking at a fraction of ASE's cost. When asked about ASE, ask what specific requirement it satisfies — often the real answer is VNet-integrated Premium v3.
- **Slots + swap-with-warmup is the zero-downtime deploy story.** Customers rolling out complex deployments via "take the app down, redeploy, bring it back up" can eliminate downtime entirely with slots — deploy to staging, warm up, swap. This is a free-on-Standard-tier capability most customers under-exploit. Small services enhancement.
- **Web App for Containers is a migration-from-on-prem unlock.** Customers with legacy Dockerized apps not committed to Kubernetes can migrate to Web App for Containers without learning AKS or Container Apps. Single-image deployments, no K8s admin, preserves existing Docker workflows. Sell as a "container modernization without the Kubernetes learning curve" story.
- **Easy Auth is the identity-without-code pitch.** Developers shipping web apps often skip authentication (or homegrow it badly). Easy Auth delivers [[Microsoft Entra ID]] SSO (plus Google/Facebook/etc.) with no code — configure in the portal, done. For B2B apps, pair with Entra External ID. For quick-wins conversations with customer dev leads, this is a concrete small-but-valuable feature to demo.
- **Competitive landscape:**
  - **AWS Elastic Beanstalk** — AWS's older PaaS offering; broadly equivalent to App Service in scope but deployed via a different model (CloudFormation templates, EC2 underlying). Wins in AWS-shop accounts. Loses on simplicity — Beanstalk exposes more AWS primitives than App Service exposes Azure primitives.
  - **AWS App Runner** — AWS's newer containerized-app service; closer to Container Apps than App Service. Narrower scope than Beanstalk.
  - **Google App Engine / Google Cloud Run** — Google's PaaS (App Engine legacy, Cloud Run modern). Cloud Run for containers is architecturally excellent but pulls customers into GCP-data-platform tie-ins. Loses in Microsoft-shop accounts on Entra integration.
  - **Heroku** — legacy developer-favorite PaaS, now Salesforce-owned. Wins in startup / indie-dev / Ruby-heavy accounts with strong developer-experience focus. Loses on enterprise features, VNet integration, price at scale.
  - **Vercel, Netlify** — frontend-PaaS for JAMstack (Next.js / React / Vue). Win for web frontend teams focused on DX. Complement App Service more than compete — frontend on Vercel + API backend on App Service is a common pattern.
  - **Fly.io, Render, Railway** — modern developer-focused PaaS; strong DX, simple pricing, global-region presence. Win on developer delight in smaller teams. Lose on enterprise governance, compliance, tenant-native integration.
  - **Self-hosted Kubernetes (OpenShift, Rancher, vanilla)** — for customers already committed to Kubernetes-as-the-platform. Not directly competitive with App Service; a different architectural choice.
- **Positioning vs those competitors:** Azure's wins are **tenant-native Entra integration via Easy Auth + Managed Identity** (minimal-code SSO is dramatically cleaner than alternatives), **deep Azure-service bindings** (SQL, Cosmos DB, Storage, Key Vault integrate with less friction than third-party PaaS equivalents), **Reservations + Savings Plan economics** at scale (production workloads are cheaper on committed Premium v3 than on Heroku / Render at comparable capacity), and **ASE v3 for regulated customers** (no clean AWS / GCP equivalent for multi-tenant-isolation at the PaaS layer). **Where Azure loses:** frontend-framework-native flows (Vercel is engineered for Next.js in ways App Service isn't), developer-experience polish for small teams (Heroku and Render are optimized for dev-lead purchase decisions; App Service is optimized for IT-led purchase decisions), and accounts where the customer's team explicitly wants Kubernetes-as-the-platform — AKS is the honest answer there, not App Service.
- **Don't oversell ASE.** ASE v3 starts at ~$1,300/month stamp fee before instance costs — that's a $15k/year floor before a single app runs. For customers who ask about ASE, verify the real requirement (usually VNet isolation, sometimes compliance attestation) and compare Premium v3 + Private Endpoint. Premium v3 + Private Endpoint satisfies most VNet-isolation requirements at a fraction of the cost.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure Virtual Machines]] — IaaS alternative when OS-level control is required
- [[Azure Container Apps]] — containerized microservices alternative
- [[Azure Kubernetes Service]] — managed Kubernetes alternative
- [[Azure Functions]] — event-driven FaaS sibling; Dedicated Functions hosting runs on App Service plans
- [[Azure Reservations]] — 1-yr / 3-yr commitment for Premium v3 / Isolated v2
- [[Azure Savings Plan for Compute]] — flexible compute commitment across App Service + VMs + Functions + Container Apps
- [[Azure Monitor]] — operational telemetry via Application Insights
- [[Microsoft Defender for Cloud]] — threat detection via Defender for App Service plan
- [[Microsoft Entra ID]] — Easy Auth + Managed Identity

## External links

- [App Service documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/app-service/)
- [App Service pricing](https://azure.microsoft.com/en-us/pricing/details/app-service/)
- [App Service plans overview](https://learn.microsoft.com/en-us/azure/app-service/overview-hosting-plans)
- [App Service Environment v3](https://learn.microsoft.com/en-us/azure/app-service/environment/overview)
