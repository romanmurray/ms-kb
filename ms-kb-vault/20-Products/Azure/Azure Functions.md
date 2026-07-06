---
type: product
suite: Azure
category: compute
pillars: [Azure]
deployment-model: [cloud]
aliases: [Azure Functions, Functions, Functions App]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure App Service]]"
  - "[[Azure Container Apps]]"
  - "[[Azure Kubernetes Service]]"
  - "[[Azure Virtual Machines]]"
  - "[[Azure Savings Plan for Compute]]"
  - "[[Azure Monitor]]"
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Defender for Cloud]]"
tags: [product, azure, serverless, compute, faas]
url: https://learn.microsoft.com/en-us/azure/azure-functions/
---

# Azure Functions

> **Microsoft's Function-as-a-Service (FaaS) — event-driven, short-duration serverless compute, billed per-execution.** The modern answer for webhooks, queue processors, scheduled jobs, and glue code connecting Azure services without standing up infrastructure. Five hosting plans — **Consumption**, **Flex Consumption**, **Premium**, **Dedicated (App Service Plan)**, and **Container Apps hosting** — each trading cost model for cold-start latency, VNet integration, and maximum execution duration. Languages: C# / .NET, JavaScript, TypeScript, Python, Java, PowerShell, with custom-handlers support for Go / Rust / others. Competitive vs AWS Lambda, Google Cloud Functions, Cloudflare Workers, and Vercel Functions — Azure wins on tenant-native identity (Managed Identity for Azure resource access), deep integration with the Microsoft data + messaging stack, and bundling with [[Azure Savings Plan for Compute]] on Premium/Flex.

## What it is

Azure Functions runs **individual functions** — not full applications — in response to events. The customer uploads code that matches a function signature (an HTTP handler, a queue-message processor, a timer-fired job), configures a **trigger** (what starts it) and optional **bindings** (inputs/outputs — a blob to read, a queue to write), and Azure handles scale-out, infrastructure, and patching. A function app can host many individual functions sharing config, deployment, and runtime.

### Triggers and bindings

The programming model is **trigger + bindings** — declarative integration with dozens of Azure services without boilerplate connection code:

- **HTTP trigger** — webhook / REST endpoint
- **Timer trigger** — cron-scheduled jobs
- **Blob trigger** — new/changed blobs in [[Azure Storage]]
- **Queue trigger** — Azure Queue Storage messages
- **Service Bus trigger** — Service Bus queues / topics
- **Event Grid trigger** — any Event Grid event source
- **Event Hub trigger** — high-throughput event streams
- **Cosmos DB change feed trigger** — new/changed documents in [[Azure Cosmos DB]]
- **SignalR trigger** — real-time app events
- **Kafka trigger** — confluent Kafka compatible
- **Dapr bindings** — when hosted in Container Apps

Bindings abstract auth and connection management — a blob input binding reads the blob into a function parameter; a queue output binding writes a returned value to a queue. Custom bindings are rare; the built-in set covers most integration patterns.

### Hosting plans

Each plan trades a different axis of cost, latency, duration, and networking.

- **Consumption** — the original serverless plan. Pay only for execution time (GB-seconds) + invocation count. 10-minute max per execution. **Cold starts** (100ms-few-seconds) on idle functions; no VNet integration (legacy limitation). Best for sporadic event-driven work.
- **Flex Consumption** (GA 2024) — modernized Consumption. Per-execution billing + **always-ready** pre-warmed instances configurable by the customer; VNet integration included; faster scale-out. Microsoft's recommended default for most new event-driven workloads as of 2026.
- **Premium (EP plans)** — always-warm instances, no cold starts, VNet integration, 60-minute execution cap, per-vCPU-second billing. For customer-facing APIs where latency matters, or workloads needing VNet access (though Flex Consumption now covers most of those cases).
- **Dedicated (App Service Plan)** — runs on an existing [[Azure App Service]] plan. No per-execution charges; the App Service plan pays regardless of invocation volume. Fits when the customer already has spare capacity on an App Service plan.
- **Container Apps hosting** — Functions deployed as containers into [[Azure Container Apps]]. Combines Functions programming model with Container Apps scale-to-zero + Dapr + KEDA. For customers standardizing on Container Apps as their runtime.

### Durable Functions

**Durable Functions** is a stateful-orchestration layer on top of Functions — the customer writes `async/await` code that looks like a long-running workflow (chains of activities, fan-out/fan-in, human-approval waits, timers spanning days), and the runtime persists state transparently using Azure Storage or a stateful backend. The durable extension is how Functions handles workflows that classic FaaS can't express (anything needing more than one execution's worth of state). Common patterns: sequential orchestration, fan-out/fan-in parallelism, async HTTP-APIs (long-poll pattern), eternal orchestrations (monitors, recurring workflows), human-interaction (email-approval) flows. *GA.*

### Integrations (status-tagged)

- **[[Azure Monitor]] + Application Insights** — tracing, distributed-trace correlation, live metrics. *GA today.*
- **[[Microsoft Entra ID]] Managed Identity** — functions authenticate to other Azure resources (Storage, Key Vault, SQL) without stored credentials. *GA today.*
- **[[Microsoft Defender for Cloud]]** — posture checks for function apps (HTTPS-only, managed identity use, secrets exposure). *GA today via Defender for App Service plan.*
- **GitHub Actions / [[Azure DevOps]] pipelines** — CI/CD via `azure/functions-action`. *GA today.*
- **[[Azure API Management]]** — fronts function HTTP endpoints for rate-limiting, auth, and developer portal. *GA today.* *Wikilink resolves as stub until APIM batch.*

## Pricing model

Consumption-based — per-invocation and per-execution-time — with plan-specific meters.

### What meters

- **Consumption plan** — execution count ($0.20 per million after 1M free/month, verify current rate) + resource consumption in GB-seconds (memory × execution duration). First 400,000 GB-seconds/month free.
- **Flex Consumption** — per-execution + pre-warmed instance-time (always-ready instances charged per vCPU-hour and memory-hour regardless of invocations).
- **Premium (EP plans)** — per-vCPU-second + per-GB-second of allocated instance time. Billed continuously because instances are always warm.
- **Dedicated (App Service Plan)** — whatever the App Service plan costs; Functions add no extra charge.
- **Storage** — every Function App needs an [[Azure Storage]] account for runtime state + deployment package; metered separately.
- **Application Insights** — log ingestion + retention per-GB.

### Commercial levers

- **[[Azure Savings Plan for Compute]]** — applies to Premium and Flex Consumption instances; 1-yr or 3-yr hourly commitment flexes across Functions + [[Azure Container Apps]] + [[Azure App Service]] + VMs. The primary commitment lever on any Function-workload with steady baseline.
- **Free grants** — 1M executions + 400,000 GB-s/month on Consumption; the typical "sporadic webhook / small dev project" workload fits inside the free grant.
- **Reserved capacity** — not applicable to Functions directly (Reservations cover VMs, SQL DB, Cosmos DB, not FaaS).
- **No Hybrid Benefit** — Windows Server / SQL Server BYOL doesn't apply to managed serverless runtimes.

### Sizing estimates

Function cost varies over three orders of magnitude between "small webhook, fits in free tier" and "high-throughput stream processor." **Don't quote $/month without profiling.** For deal-sizing, model: invocations/month × average duration × average memory, plus always-ready instance count (Flex) or EP plan size (Premium), plus storage + Application Insights ingest. TODO: add reusable sizing ranges once a few production workloads have validated inputs.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure Functions** (this note) | Event-driven FaaS — code triggered by events, per-execution billing | [[Azure Container Apps]] | Functions is **code-first** (upload a function, the runtime handles everything). Container Apps is **container-first** (bring a Dockerfile). Functions-on-Container-Apps is a hybrid — Functions programming model deployed as a container. For custom runtimes / complex dependencies, Container Apps. For glue code in supported languages, Functions. |
| **[[Azure App Service]]** | PaaS for long-running web apps and APIs | Functions | App Service hosts **always-running** applications (a Node.js / .NET web server that serves requests continuously). Functions runs **short-lived** event handlers. App Service pays per-instance-hour; Functions Consumption pays per-execution. For customer-facing web apps with continuous traffic → App Service. For webhooks, queue workers, scheduled jobs → Functions. |
| **[[Azure Kubernetes Service]]** | Managed Kubernetes | Functions | AKS is for customers who want Kubernetes. Functions abstracts away infrastructure. Don't force Functions into a K8s-heavy architecture; don't force AKS onto a team that wants to write handlers and ignore infrastructure. |
| **[[Azure Virtual Machines]]** | IaaS — full OS control | Functions | See VM note. If the customer's code can fit Functions' programming model and execution limits, Functions is dramatically cheaper and lower-ops than VMs. VMs for OS-level control, Functions for event-driven compute. |
| **Azure Logic Apps** | Low-code/no-code workflow automation with 1,000+ connectors | Functions | Logic Apps is a **visual workflow designer** aimed at business / integration analysts. Functions is **code** aimed at developers. Both handle integration glue, but the audience and operating model differ. Logic Apps for "drag-drop-this-connector-to-that-connector"; Functions for "write the transformation logic in code." Often deployed together — Logic Apps orchestrates, Functions runs custom logic in the middle. |
| **Durable Task Framework (DTFx)** | In-process stateful orchestration library (C# / Java) | Durable Functions | DTFx is the library **underneath** Durable Functions. Customers writing stateful orchestrations outside Functions can use DTFx directly; most shouldn't — Durable Functions handles the runtime for you. |
| **AWS Lambda / Google Cloud Functions / Cloudflare Workers / Vercel Functions** | Competing FaaS offerings | Azure Functions | See VAR positioning. Lambda is market leader; Cloudflare Workers and Vercel Functions win on edge / dev-UX for web-frontend use cases. |

**Rule of thumb:** Functions for event-driven, short-lived work with supported languages. Container Apps for containerized microservices or custom runtimes. App Service for long-running web apps. AKS only when you actually want Kubernetes. VMs as the last resort.

## Where it surfaces

- **Azure portal** → Function App. *GA.*
- **Azure CLI** — `az functionapp` command family. *GA.*
- **[[Visual Studio]] + VS Code Azure Functions extension** — local development + debug + deploy. *GA.*
- **Azure Functions Core Tools** — cross-platform CLI for local runtime, `func start`, `func deploy`. *GA.*
- **GitHub Actions / [[Azure DevOps]] pipelines** — CI/CD publishing. *GA.*
- **Azure Monitor / Application Insights** — operational telemetry, live metrics, distributed tracing. *GA.*
- **Microsoft Defender portal** — Defender for Cloud posture alerts for function apps. *GA.*
- **Bicep / Terraform / ARM** — declarative provisioning. *GA.*

## Recommended companions

- [[Azure Storage]] — required for Function App runtime state; customer's own storage usually co-located.
- [[Azure Monitor]] + Application Insights — always attach; ungoverned function apps are the most common source of silent failures.
- [[Microsoft Entra ID]] Managed Identity — eliminates stored credentials for accessing Key Vault, Storage, SQL, Cosmos.
- [[Azure Key Vault]] — secrets and connection strings referenced from Managed Identity. *Wikilink resolves as stub until security batch.*
- [[Microsoft Defender for Cloud]] — posture checks for function apps; quote Defender for App Service plan alongside.
- [[Azure API Management]] — fronts HTTP-triggered functions for rate-limiting, auth, and developer portal.
- [[Azure Savings Plan for Compute]] — on Premium / Flex baselines.

## VAR positioning

- **Functions is the "glue" story, not the app-platform story.** Most customers don't buy Functions as a primary workload — they buy it as the invisible infrastructure between services. Webhooks from SaaS (Stripe, SendGrid, GitHub) into Microsoft systems; scheduled jobs that used to be Windows Task Scheduler; lightweight transformation logic between messaging systems. Size the conversation accordingly — Functions rarely anchors a deal, but it attaches to most.
- **Flex Consumption is the modern default.** Before Flex Consumption GA'd (2024), customers faced a painful choice — Consumption (cheap but cold-starts + no VNet) or Premium (no cold-starts + VNet but always-paying). Flex Consumption resolves both tensions: configurable always-ready instances (pay only for what you pre-warm) + VNet included + per-execution billing for bursts. **For net-new Functions deployments today, Flex Consumption is the right first recommendation.** Customers still on Consumption for VNet-requiring workloads should migrate.
- **Durable Functions is the "don't build this yourself" pitch.** Every customer eventually hits a workflow that spans multiple executions — a long approval process, a saga across microservices, a batch job with fan-out. Engineering teams often reach for a homegrown state machine backed by a database and a job queue. Durable Functions delivers the same outcome declaratively with runtime-managed state. For architects evaluating "should we build a workflow engine," Durable Functions is the should-we-buy answer for Azure-native workloads.
- **Managed Identity is the Azure-wins-on-security differentiator.** In AWS Lambda, accessing AWS resources requires IAM role configuration and key rotation story; in Azure Functions, Managed Identity means the function app has an Entra identity that accesses Storage / Key Vault / SQL with no credentials stored anywhere. For security-conscious customers this is the honest "Azure simplifies the most-common serverless-security problem" pitch.
- **Watch for Functions anti-patterns.** Customers sometimes use Functions as a makeshift application platform — long-running processes, stateful request handling, sustained high throughput. These workloads belong on App Service or Container Apps; Functions costs more and performs worse when misused. When a customer tells you their Functions app runs for hours, or has a warm pool of 50+ instances all day, check whether App Service or Container Apps would be cheaper and faster.
- **Competitive landscape:**
  - **AWS Lambda** — the FaaS market leader; larger feature surface, deeper developer tooling ecosystem (SAM, Serverless Framework), mature event-source library. Wins in AWS-shop accounts and where greenfield architects default to Lambda out of familiarity. Loses in Microsoft-shop accounts on the Managed Identity + Microsoft-data-stack integration story.
  - **Google Cloud Functions / Cloud Run Functions** — Google's FaaS offering, recently consolidated under Cloud Run. Wins in Google-data-platform-heavy accounts (BigQuery, Pub/Sub). Narrow footprint in Microsoft-channel deals.
  - **Cloudflare Workers** — edge-compute; executes globally distributed, millisecond cold-starts. Wins on latency-sensitive edge workloads (web frontend logic, API gateway, auth tokens at the edge). Loses on tight Azure-service integration; different buyer (web platform team, not Azure data platform team).
  - **Vercel Functions / Netlify Functions** — developer-experience-forward for JAMstack frontend workloads; often deployed alongside Next.js / React apps. Wins on frontend-team ergonomics. Loses on enterprise-scale workloads or deep cloud integration.
  - **OpenFaaS / Knative** — self-hosted FaaS on Kubernetes. Competitive with Functions in customers who want FaaS-on-our-own-K8s.
- **Positioning vs those competitors:** Azure's wins are **tenant-native identity via Managed Identity** (significantly cleaner secret management than Lambda's IAM-role story), **deep bindings with the Microsoft data + messaging stack** (Cosmos DB change feed, Service Bus, Event Grid, SignalR bindings are first-class and more polished than Lambda's equivalents in several cases), and **Durable Functions maturity** (Lambda's Step Functions is comparable but Durable Functions is often simpler for .NET / Python workloads). **Where Azure loses:** edge-compute use cases (Cloudflare Workers is architecturally superior), frontend-framework-coupled workloads (Vercel Functions wins on DX), and accounts where the customer's data gravity is AWS (Lambda + AWS services will always outperform Functions + AWS services on networking / egress).
- **Don't oversell Functions' VNet story pre-Flex-Consumption.** Customers with VNet requirements on the old Consumption plan needed Premium (~$180/month minimum for the smallest EP plan); post-Flex-Consumption GA, VNet integration is available on pay-per-execution pricing. If a customer quote references "Functions needs Premium for VNet" — update the quote to Flex Consumption.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure App Service]] — PaaS sibling for long-running web apps; shares App Service plan infrastructure with Dedicated Functions hosting
- [[Azure Container Apps]] — hosts Functions in containerized form; alternative for custom runtimes
- [[Azure Kubernetes Service]] — for customers who want Kubernetes instead of FaaS
- [[Azure Virtual Machines]] — IaaS last-resort when Functions and all PaaS options don't fit
- [[Azure Savings Plan for Compute]] — commitment lever for Premium / Flex Consumption baselines
- [[Azure Monitor]] — operational telemetry via Application Insights
- [[Microsoft Entra ID]] — Managed Identity for Azure resource access without credentials
- [[Microsoft Defender for Cloud]] — posture management for function apps

## External links

- [Azure Functions documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/azure-functions/)
- [Azure Functions pricing](https://azure.microsoft.com/en-us/pricing/details/functions/)
- [Flex Consumption plan overview](https://learn.microsoft.com/en-us/azure/azure-functions/flex-consumption-plan)
- [Durable Functions overview](https://learn.microsoft.com/en-us/azure/azure-functions/durable/durable-functions-overview)
