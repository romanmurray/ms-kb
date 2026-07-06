---
type: product
suite: Azure
category: migration
pillars: [Azure]
deployment-model: [cloud]
aliases: [Azure Migrate, Azure Migrate and Modernize, AMM]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure Virtual Machines]]"
  - "[[Azure SQL]]"
  - "[[Azure App Service]]"
  - "[[Azure Hybrid Benefit]]"
  - "[[Azure Reservations]]"
  - "[[Azure Local]]"
  - "[[Microsoft Defender for Cloud]]"
tags: [product, azure, migration]
url: https://learn.microsoft.com/en-us/azure/migrate/
---

# Azure Migrate

> **Microsoft's unified assessment-and-migration hub — free to use** for discovery, readiness analysis, cost estimation, and migration execution of servers, databases, web apps, and VDI into Azure. Umbrella over **discovery + assessment** (agentless VM scanning, dependency mapping, Azure-readiness analysis), **server migration** (agentless VMware / agent-based physical / Hyper-V lift-and-shift via the former Azure Site Recovery engine), **database migration** (SQL Server → Azure SQL, PostgreSQL → Azure Database for PostgreSQL, MySQL, MongoDB), **web app modernization** (on-prem .NET and PHP web apps → [[Azure App Service]] via App Service Migration Assistant; Java has separate containerization tooling), and **VDI migration** (to Azure Virtual Desktop). Rebranded "Azure Migrate and Modernize" in 2024. Partner funding program available for qualifying customer migrations. Competes with: CloudEndure (AWS), Rivermeadow, Carbonite Migrate, Zerto, Veeam.

## What it is

Azure Migrate is the Microsoft-provided control plane customers use to plan and execute migrations from on-prem (or other clouds) into Azure. The service itself is free; underlying execution may use other Azure services (Storage for replication, compute for target VMs) that bill normally.

### Phases it handles

- **Discover** — deploy lightweight appliances into vCenter / Hyper-V / physical-server environments to inventory workloads, collect performance baselines, and map dependencies between servers. Agentless for VMware and Hyper-V; agent-based for physical servers.
- **Assess** — analyze inventory for Azure readiness (OS/SQL version support, licensing implications), right-size to appropriate Azure SKUs based on performance data, estimate monthly Azure cost including [[Azure Hybrid Benefit]] + [[Azure Reservations]] scenarios, flag blockers (unsupported OS, extended support licenses needed, application-level dependencies).
- **Migrate** — orchestrate the actual workload move. Uses Azure Site Recovery's replication engine under the hood for VM migration (agentless on VMware; agent on physical and Hyper-V). For databases, invokes Azure Database Migration Service (DMS). For web apps, invokes App Service Migration Assistant.
- **Optimize** (post-migration) — Azure Advisor surfaces rightsizing and Reservations recommendations; Defender for Cloud posture takes over for security.

### Discovery scope

Can discover workloads running in:

- **VMware vCenter** (agentless) — the most common path; appliance connects to vCenter, enumerates VMs, collects performance.
- **Hyper-V** (agentless or agent) — SCVMM integration or direct host-level discovery.
- **Physical servers** (agent) — Windows and Linux.
- **AWS EC2** (agent-based, via the physical-server pathway) — lift-and-shift off AWS is a supported motion.
- **GCP Compute Engine** (agent-based) — same as AWS pathway.
- **Oracle VM Server, Nutanix AHV** — via the physical-server pathway with appliance deployment.

### Migration tools orchestrated

- **Server migration** — agentless VMware replication; agent-based physical / Hyper-V / cross-cloud replication.
- **[[Azure SQL]] migration** — in-place assessment + Azure Database Migration Service (DMS) execution for SQL Server → SQL DB, SQL MI, or SQL on VMs.
- **PostgreSQL / MySQL / MongoDB / Oracle** — DMS supports these migration paths into Azure Database for PostgreSQL / MySQL / Cosmos DB for MongoDB.
- **Web app modernization** — App Service Migration Assistant for **.NET and PHP** web apps; container-izes eligible workloads for [[Azure App Service]] or [[Azure Container Apps]]. Java workloads use the separate Azure Migrate App Containerization tool path.
- **AVD / VDI migration** — [[Azure Virtual Desktop]] migration paths from on-prem VDI (VMware Horizon, Citrix) or [[Windows 365]].

### Microsoft partner incentive programs

Microsoft operates **Azure Migrate and Modernize (AMM)** partner funding — financial incentives for qualified partners to deliver customer migrations. The program funds a portion of partner services on approved migration projects. Structure changes periodically; verify current program terms with the partner's Microsoft contact at deal time.

### Integrations (status-tagged)

- **[[Azure Virtual Machines]]** — migration target for lift-and-shift. *GA today.*
- **[[Azure SQL]]** — DMS integration for SQL migrations. *GA today.*
- **[[Azure App Service]]** — App Service Migration Assistant. *GA today.*
- **[[Azure Hybrid Benefit]] / [[Azure Reservations]]** — assessment cost models both, showing customer total Azure spend including these levers. *GA today.*
- **Azure Advisor** — post-migration rightsizing recommendations. *GA today.*
- **[[Microsoft Defender for Cloud]]** — Defender for Servers Plan 2 includes Azure Migrate at no additional cost. *GA today.*

## Pricing model

**The Azure Migrate service is free to use.** What costs money:

### What meters

- **Azure Migrate itself** — **$0**. Discovery, assessment, appliance-based inventory, dependency mapping, migration orchestration — all free.
- **Storage** — replication uses Azure Storage (for replicated VM images during migration). Bills as normal Storage.
- **Azure Site Recovery engine** — the underlying replication service. Azure Migrate gets a 180-day free trial on ASR per migrated server; beyond that, ASR bills per-VM-month (~$25/VM/month). Most migrations complete well within 180 days.
- **DMS** — Database Migration Service: Standard tier is free; Premium tier has a per-hour rate.
- **Target Azure resources** — once workloads are running in Azure, they bill as normal Azure consumption.
- **Network egress** — replication data transfer from on-prem to Azure is inbound to Azure (free); subsequent operation of the migrated workload bills normal egress when it serves clients.

### Commercial levers

- **Complete migrations within 180 days** to avoid ASR per-VM charges. Most customers do.
- **Apply [[Azure Hybrid Benefit]] at migration time** — Azure Migrate's cost estimator models Hybrid Benefit; configure it on the target VMs during migration to activate. Missing this means paying for Windows/SQL licenses the customer already owns via SA.
- **Purchase [[Azure Reservations]] after migration stabilizes** — typical pattern: migrate, run for 30-90 days to validate stable utilization, then reserve the predictable portion. Azure Advisor's post-migration Reservation recommendations are the input.
- **AMM partner funding** — qualified partners can apply for Microsoft funding that offsets customer services cost. Structure varies; partners apply through Microsoft Partner Center for approved workloads.
- **Dev/Test subscription for pre-migration testing** — spin up target architectures in Dev/Test subscriptions to validate performance and cost before committing to production migration.

### Sizing estimates

A 200-server VMware migration delivered over 4-6 months: Azure Migrate service = $0. ASR costs ~$0 if completed in <180 days. Storage replication staging ~$3k-$8k depending on aggregate disk size. Target Azure VM bill post-migration is the real spend (see [[Azure Virtual Machines]]); typically $50k-$300k/month for a 200-server fleet depending on SKU mix and Hybrid Benefit application. **The migration tooling is free; the expensive conversations are target-state sizing and discount-lever application.** TODO: reusable Azure Migrate project scoping worksheet.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure Migrate** (this note) | Unified migration hub (discovery + assessment + execution) | Azure Site Recovery / DMS individually | Azure Migrate orchestrates the pieces. ASR and DMS are the underlying execution engines Migrate invokes. Use Azure Migrate as the entry point; it decides which underlying tool applies. |
| **Azure Site Recovery (ASR)** | BCDR replication service | Azure Migrate | ASR is a DR product — ongoing replication for failover, not one-time migration. ASR is Azure Migrate's replication engine but also a standalone DR product. Customers confuse these constantly. |
| **Azure Database Migration Service (DMS)** | Database-specific migration service | Azure Migrate | DMS is the database-focused execution tool. Invoked by Azure Migrate for DB migrations; can also be used standalone. Standard tier free; Premium tier paid. |
| **App Service Migration Assistant** | Web-app-specific migration tool | Azure Migrate | Web-app-focused; invoked by Azure Migrate for .NET and PHP web apps (Java has separate containerization tooling). |
| **CloudEndure (AWS Application Migration Service)** | AWS's migration service | Azure Migrate | AWS's equivalent; competitive only when the customer is migrating TO AWS, not from. |
| **Carbonite Migrate / Rivermeadow / Zerto** | Third-party migration services | Azure Migrate | Third-party tools with advantages in specific scenarios (heterogeneous cutover, zero-downtime for specific DB engines, cross-hypervisor). Sometimes used when Azure Migrate's built-in flow doesn't fit a customer's constraint. |
| **Azure Arc** | Hybrid/multi-cloud management plane | Azure Migrate | Arc keeps workloads where they are (on-prem, AWS, GCP) and surfaces them in Azure for management. Migrate moves them INTO Azure. Arc is the "stay but manage centrally" story; Migrate is the "move to Azure" story. |

**Rule of thumb:** Start every Azure migration conversation in Azure Migrate's discovery + assessment phase. If the customer decides to stay on-prem or multi-cloud, pivot to [[Azure Local]] (on-prem Azure) or Azure Arc (manage-in-place). Migrate is always the first-phase tool.

## Where it surfaces

- **Azure portal** → Azure Migrate / Projects / Assessments / Migrations. *GA.*
- **Azure Migrate appliance** — downloadable VM image for VMware/Hyper-V; installer for physical servers. *GA.*
- **Azure CLI** — limited; most of Migrate is portal-driven. *GA.*
- **Azure Migrate mobile app** — status monitoring. *GA.*

## Recommended companions

- **[[Azure Hybrid Benefit]]** — assessment + migration cost estimator should always include AHB for Windows/SQL customers. Decisive cost lever.
- **[[Azure Reservations]]** — apply after migration stabilizes (30-90 days).
- **[[Microsoft Defender for Cloud]] Defender for Servers Plan 2** — includes Azure Migrate at no additional cost; security posture once workloads land.
- **Azure Advisor** — post-migration rightsizing and Reservation recommendations.
- **[[Azure SQL]] + Azure Database Migration Service** — for SQL Server migration path.
- **[[Azure App Service]]** — common web-app modernization destination.
- **[[Azure Local]]** — for customers who can't migrate to public cloud but want Azure management plane.

## VAR positioning

- **Azure Migrate is free — the partner value is in the services, not the tool.** Customers can run Azure Migrate themselves. They rarely do it well. Partner value is in the **assessment interpretation** (which workloads migrate cleanly, which need re-platforming, which should stay put), the **target-state architecture design** (networking, identity, security baseline), and the **cutover execution** (runbooks, change windows, dependency sequencing). Quote services, not the tool.
- **Start with discovery, not migration.** Customers often want to jump straight to migration. Push back — unknown dependencies are the #1 cause of failed cutovers. A 30-day discovery + dependency-mapping phase consistently pays for itself in avoided Day-1 surprises. Microsoft's partner funding often covers the assessment phase specifically to encourage this discipline.
- **Hybrid Benefit math is the decisive commercial conversation.** Customers with Windows Server + SQL Server Software Assurance see dramatically different post-migration cost depending on whether Hybrid Benefit is modeled and applied. Run the Migrate cost estimator BOTH WAYS (with and without Hybrid Benefit) and show the delta to finance stakeholders. This often tips the business case.
- **AMM partner funding is real money — apply for it.** Microsoft's Azure Migrate and Modernize funding can offset 25-75% of partner services on qualifying migrations (varies by workload, geography, and program cycle). Partners who don't apply leave money on the table. The approval process takes 2-6 weeks; build it into the deal timeline.
- **[[SQL Server]] migrations are the highest-value motion.** SQL workloads have the strongest economic case (Hybrid Benefit, Reservations, PaaS cost-efficiency) AND the highest services margin (SQL migration expertise is specialist work). Lead with SQL when the customer has 20+ SQL instances; the ROI story compounds.
- **Web-app modernization is where "migrate" becomes "modernize."** Lift-and-shift to VMs captures some value; containerizing to [[Azure App Service]] or [[Azure Container Apps]] captures much more (lower cost, better DevOps posture, auto-scale). App Service Migration Assistant is the first step; real modernization work (breaking monoliths, container-izing, adopting managed databases) is partner services territory.
- **Don't assume lift-and-shift is the best answer.** Many customers benefit from selective re-platforming during migration: SQL-on-VM → SQL MI, IIS web app → App Service, file shares → Azure Files, SharePoint on-prem → M365. The migration project is often the best window to make these decisions; post-migration re-platforming is harder because customers declare "done" and reallocate resources.
- **Cross-cloud migrations (AWS → Azure) are underquoted.** Azure Migrate supports AWS EC2 and GCP Compute Engine as source environments. Customers frustrated with AWS pricing, AWS outages, or multi-cloud-tax fatigue are a growing motion. The mechanics are solid; the commercial conversation (why Azure over AWS at THIS customer) is the harder sell.
- **Competitive landscape:**
  - **AWS Application Migration Service (CloudEndure)** — AWS's equivalent. Customer choice follows cloud.
  - **GCP Migrate to Virtual Machines** — GCP's equivalent.
  - **VMware HCX** — VMware's hypervisor-level migration tool; often used to migrate TO Azure VMware Solution specifically.
  - **Carbonite Migrate (Open Text)** — cross-platform migration; sometimes preferred for specific OS or DB-engine scenarios where Azure Migrate's replication has gaps.
  - **Rivermeadow** — specialty migration software; enterprise-services-heavy sales motion.
  - **Zerto / Veeam** — typically DR-focused but migration-capable; customers with existing Zerto/Veeam licenses sometimes use them for migration to avoid learning a new tool.
- **Positioning vs those competitors:** Azure Migrate's wins are **free** (AWS AMS has per-server costs; Azure Migrate doesn't), **tenant-native integration** (Entra, Defender for Cloud, Reservations, Hybrid Benefit modeling all built into assessments), **AMM partner funding** (Microsoft incentivizes partner delivery; AWS's equivalent is narrower), and **unified surface for servers + databases + web apps** (many alternatives handle one domain well and others poorly). **Where Azure loses:** VMware HCX's hypervisor-integrated motion is smoother for VMware-heavy shops moving to Azure VMware Solution; Zerto / Veeam incumbency if those tools are already operational; Carbonite for specific heterogeneous cutover patterns.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure Virtual Machines]] — primary migration target
- [[Azure SQL]] — DMS-orchestrated database migrations
- [[Azure App Service]] — web-app modernization destination
- [[Azure Hybrid Benefit]] — decisive cost lever modeled in assessments
- [[Azure Reservations]] — post-migration commitment lever
- [[Azure Local]] — alternative for workloads that can't move to public cloud
- [[Microsoft Defender for Cloud]] — Defender for Servers Plan 2 includes Migrate

## External links

- [Azure Migrate documentation](https://learn.microsoft.com/en-us/azure/migrate/)
- [Azure Database Migration Service](https://learn.microsoft.com/en-us/azure/dms/)
- [Azure Migrate pricing (free)](https://azure.microsoft.com/en-us/pricing/details/azure-migrate/)
- [Azure Migrate and Modernize partner program](https://partner.microsoft.com/en-us/partnership/azure-migrate-and-modernize)
- [App Service Migration Assistant](https://azure.microsoft.com/en-us/products/app-service/migration-assistant/)
