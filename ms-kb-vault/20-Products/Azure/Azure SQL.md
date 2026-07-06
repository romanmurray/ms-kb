---
type: product
suite: Azure
category: data
pillars: [Azure]
deployment-model: [cloud]
aliases: [Azure SQL Database, Azure SQL MI, Azure SQL Managed Instance, SQL Server on Azure VMs]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure Hybrid Benefit]]"
  - "[[Azure Reservations]]"
  - "[[Azure Virtual Machines]]"
  - "[[Microsoft Fabric]]"
  - "[[Azure Cosmos DB]]"
  - "[[Azure Database for PostgreSQL]]"
  - "[[Azure Synapse Analytics]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Microsoft Purview Data Loss Prevention]]"
  - "[[Microsoft Purview Data Governance]]"
  - "[[Azure Monitor]]"
  - "[[Microsoft Entra ID]]"
  - "[[Azure Migrate]]"
  - "[[Azure Virtual Network]]"
tags: [product, azure, database, data]
url: https://learn.microsoft.com/en-us/azure/azure-sql/
---

# Azure SQL

> **Microsoft's managed SQL Server family on Azure — three deployment models covering PaaS, near-100%-compat PaaS, and IaaS.** **Azure SQL Database** is pure PaaS (single database or elastic pool; Microsoft manages everything below the database engine); **Azure SQL Managed Instance (MI)** is PaaS with near-100% SQL Server surface-area compatibility for lift-and-shift of instance-level workloads (SQL Agent, cross-database queries, CLR, Service Broker); **SQL Server on Azure VMs** is IaaS — full SQL Server on a VM the customer owns. Modern pricing is **vCore-based** (General Purpose / Business Critical / Hyperscale service tiers); the older **DTU model** persists for Azure SQL Database only and is legacy for new workloads. **[[Azure Hybrid Benefit]] for SQL Server is the single largest cost lever** — customers with Software Assurance on SQL Server Enterprise / Standard can apply it to Azure SQL Database, MI, and SQL Server on VMs to cut license cost by 30-55%. Primary competitors: AWS RDS for SQL Server / Aurora, Google Cloud SQL / AlloyDB, Oracle Database.

## What it is

Azure SQL is a **family**, not a single product. The three deployment models share engine DNA (SQL Server code base) but differ in what Microsoft manages, what surface area the customer gets, and how they bill.

### Azure SQL Database (PaaS)

The modern PaaS SQL service. Microsoft manages OS, SQL Server engine, patching, HA, and backups; the customer gets a **database** (not an instance). No SQL Agent, no cross-database queries, no CLR, limited surface area versus a full SQL Server — but the lightest operational burden.

**Deployment options:**

- **Single database** — one database on a provisioned or serverless compute. Default choice.
- **Elastic pool** — share compute across many databases with variable load (SaaS multi-tenant apps with unpredictable per-tenant spikes).
- **Serverless compute tier** — auto-pause + per-second billing when idle; auto-scale within a vCore range. Best for intermittent workloads (dev/test, low-traffic apps, bursty LOB).
- **Hyperscale service tier** — decoupled storage (up to 128 TB per database), near-instant backups, **0–4 high-availability replicas** + **up to 30 named replicas** for read scale-out scenarios. **Up to 192 vCores** on Premium-series hardware (160- and 192-vCore options are preview). **Azure Hybrid Benefit not available for new Hyperscale databases** (since Dec 2023); existing Hyperscale single databases on provisioned compute keep AHB until Dec 2026 only. For very large databases, analytics-heavy OLTP, or when storage growth is the constraint.

### Azure SQL Managed Instance (MI)

PaaS with **near-100% SQL Server compatibility**. Microsoft manages the underlying infrastructure; the customer gets an **instance** (SQL Agent, cross-database queries, Service Broker, CLR, Database Mail, linked servers — the full instance surface area). Deployed into the customer's VNet.

**Service tiers:**

- **General Purpose** — decoupled compute + storage; remote Azure Premium Storage (page blob) backing. Up to 80 vCores, 16 TB storage, 100 databases per instance. Most workloads.
- **Next-gen General Purpose** — architectural upgrade of General Purpose, opt-in for eligible new and existing instances. **Elastic SAN backing** (replaces page blobs), faster IOPS / throughput / latency. **Up to 128 vCores, 32 TB storage, 500 databases per instance**. Includes **3 free IOPS per GB reserved storage**, with paid IOPS slider above the floor. **Flexible memory** (decouple memory from vCore selection) on locally redundant premium-series instances. **Same baseline cost as General Purpose**; billing line item still shows "General Purpose."
- **Business Critical** — local-SSD backed; ~1-2 ms IO latency; built-in read-only replica (at no extra compute cost) for read scale-out and HA. Up to 128 vCores, 16 TB storage. OLTP with strict latency SLAs.

MI is the **migration destination** for customers with on-prem SQL Server workloads that depend on instance-level features PaaS Azure SQL Database can't provide.

### SQL Server on Azure VMs (IaaS)

Full SQL Server on Windows Server or Linux running on an [[Azure Virtual Machines|Azure VM]]. Customer owns the OS + SQL Server patching, HA configuration (Always On Availability Groups, FCI), backup strategy, and performance tuning. **SQL IaaS Agent extension** automates patching, backup-to-blob, and Hybrid Benefit enforcement — strongly recommended on every SQL-on-VM deployment.

Use when the customer needs:
- A specific SQL Server version or edition feature not offered in PaaS (Linked Servers with certain providers, SSRS/SSAS/SSIS on the same instance, xp_cmdshell, full-text search configurations PaaS doesn't expose).
- OS-level control (specific Windows Server configuration, domain-join into on-prem AD, custom file-system layouts).
- A certified third-party ISV deployment model that only supports bare SQL Server on a VM.
- Existing SQL Server on Azure IaaS estate continuing to run while a PaaS migration is evaluated.

### Integrated features (status-tagged)

- **[[Microsoft Entra ID]] authentication** — replace SQL logins with Entra identities + MFA / Conditional Access. *GA today (all three flavors).*
- **Microsoft Entra-only authentication** — disable SQL authentication entirely for compliance. *GA today.*
- **Transparent Data Encryption (TDE)** — at-rest encryption, Microsoft-managed key by default, customer-managed key in Azure Key Vault optional. *GA today; on by default for new databases.*
- **Always Encrypted** — column-level encryption with the key never leaving the client; protects data even from DBAs. *GA today.*
- **Dynamic Data Masking + Row-Level Security** — SQL-engine features for limited data exposure. *GA today.*
- **[[Microsoft Defender for Cloud]] Defender for SQL** — vulnerability assessment, advanced threat protection, SQL injection detection. *GA today (Azure SQL DB, MI, and SQL on VMs — all three).*
- **[[Microsoft Purview Data Loss Prevention|Purview DLP]] / Information Protection sensitivity labeling** — column-level classification inside Azure SQL; labels flow into Purview for estate-wide DLP posture. *GA today.*
- **Auditing to Log Analytics / Storage / Event Hubs** — DML + DDL event logging. *GA today.*
- **[[Microsoft Fabric]] Mirroring** — near-real-time replication from Azure SQL DB / MI into Fabric OneLake for analytics without ETL. *GA today for Azure SQL DB; GA today for MI (added 2025).*
- **Link feature (MI ↔ on-prem SQL Server)** — distributed availability groups between on-prem SQL Server 2016+ and MI for migration or DR. *GA today.*
- **Geo-replication / auto-failover groups** — cross-region HA/DR for Azure SQL DB and MI. *GA today.*
- **Point-in-time restore** — default 7-day retention; extended up to 35 days (DB) or 35 days (MI). Long-term retention up to 10 years optional. *GA today.*

## Pricing model

**Consumption-based** with a **model choice (vCore or DTU)** × **service tier** × **hardware generation** × **compute size** — plus storage and backup.

### What meters

- **Compute** — billed per hour on a provisioned tier; per-second when using serverless (Azure SQL DB).
  - **vCore model** (recommended for new workloads) — pick a service tier (General Purpose / Business Critical / Hyperscale) and a hardware generation (Standard series Gen5, Premium series, Premium memory-optimized, DC-series for confidential compute). Compute scales independently from storage.
  - **DTU model** (Azure SQL DB only; legacy) — bundled compute + storage + IO in opaque "Database Transaction Units." Simpler but less transparent; Microsoft steers new workloads to vCore.
- **Storage** — per-GB-month; differs by tier (GP remote storage vs BC local SSD vs Hyperscale storage).
- **Backups** — 7 days of point-in-time restore included; beyond that bills per GB-month (GRS by default; LRS / ZRS / GRS / RA-GRS optional).
- **Long-term retention** — per-GB-month for retention beyond 35 days.
- **Outbound data transfer** — cross-region replication + cross-region restores meter egress.
- **Defender for SQL** — per-server / per-DB / month on protected instances (see [[Microsoft Defender for Cloud]]).

### Commercial levers

- **[[Azure Hybrid Benefit]] for SQL Server** — BYOL SQL Server Enterprise / Standard licenses with active Software Assurance or subscription. **The single largest Azure SQL cost lever.** Applies to Azure SQL Database (vCore tiers), MI, and SQL Server on VMs. Typical savings: 30-40% on Standard-edition workloads, 50-55% on Enterprise-edition workloads. Customers converting from on-prem SQL Server estates with EA + SA should always run the Hybrid Benefit math before quoting PAYG.
- **[[Azure Reservations]]** — 1-year or 3-year commitment on vCore capacity (Azure SQL DB + MI). Stacks with Hybrid Benefit. ~20-35% off PAYG compute cost. Hyperscale-tier reservations priced separately.
- **Azure Reserved Capacity for SQL Database Storage** — applies to Hyperscale storage; separate from compute reservations.
- **Serverless (Azure SQL DB only)** — pay-per-second compute with auto-pause when idle. Huge savings for intermittent workloads (dev/test, low-traffic LOB, bursty SaaS), but costs more per vCore-hour when active versus provisioned. Only makes sense when idle time dominates.
- **Elastic pools** — share vCore / DTU budget across many databases with uncorrelated spike patterns. Common SaaS-multi-tenant win.
- **Dev/Test pricing** — EA / MCA Dev/Test subscriptions get reduced SQL compute rates on non-production workloads. Same contract-violation risk as VMs — don't mix production into Dev/Test subscriptions.

### Sizing estimates

A small Azure SQL Database (GP, 2 vCores, ~50 GB) runs ~$370/month PAYG compute before Hybrid Benefit; with Hybrid Benefit on Standard edition, ~$200/month. A mid-size MI Business Critical (8 vCore, 500 GB) is ~$5,500/month PAYG, ~$2,800/month with Hybrid Benefit + 3-year Reservation. SQL Server on VMs dominated by the VM cost — see [[Azure Virtual Machines]]; SQL Server license surcharge on the VM can be removed with Hybrid Benefit. **Don't quote Azure SQL $/month without running the customer's workload through the Azure Pricing Calculator** with their specific Hybrid Benefit posture. TODO: reusable Azure SQL sizing worksheet capturing workload shape → vCore recommendation → Hybrid Benefit math.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure SQL Database** (PaaS, single DB) | Pure-PaaS SQL — a database, not an instance | Azure SQL Managed Instance | SQL DB manages a *database*: no SQL Agent, no cross-database queries, no instance-level features. MI manages an *instance*: full SQL Server surface area. SQL DB for greenfield; MI for lift-and-shift. |
| **Azure SQL Managed Instance** | PaaS with near-100% SQL Server surface area | Azure SQL Database | MI is the instance-level PaaS. Pricier per vCore than SQL DB, but the only PaaS option for workloads that depend on SQL Agent, Service Broker, linked servers, CLR, cross-database queries. Deployed into a VNet (SQL DB is public-endpoint by default with private-endpoint optional). |
| **SQL Server on Azure VMs** | IaaS SQL Server | Azure SQL Database / MI | Customer runs the OS + engine. Only deploy when PaaS can't meet a specific need (certain ISV deployment models, feature not in PaaS, OS-level customization). Priced as VM + SQL Server license (with Hybrid Benefit option). |
| **[[Microsoft Fabric]] SQL Database** *(GA 2025, Fabric workload)* | T-SQL database **inside Fabric**, billed per Fabric Capacity Unit | Azure SQL Database | Fabric SQL DB lives in the Fabric capacity model, not the Azure SQL pricing model. Targeted at **analytics-adjacent OLTP** — developers building apps alongside their Fabric analytics workloads, auto-mirroring into OneLake. Azure SQL DB remains the general-purpose OLTP PaaS; Fabric SQL DB is scoped to Fabric-estate workloads. |
| **SQL Server on-prem / non-Azure cloud** | Customer-run SQL Server (physical, Hyper-V, VMware, AWS EC2, GCP) | Azure SQL anything | All three Azure SQL flavors can be migration targets. Azure SQL DB = re-platform (app may need changes for feature gaps); MI = near-lift-and-shift (minimal app changes); SQL on VM = pure lift-and-shift (no app changes). Pick the flavor that matches the app's re-platforming tolerance. |
| **[[Azure Cosmos DB]]** | Globally distributed NoSQL multi-model DB | Azure SQL | Different data model (NoSQL document / key-value / graph / column-family). Use Cosmos for globally distributed low-latency writes, SQL for relational transactional workloads. Customers occasionally ask "which Azure database" without clarifying workload — always pin down relational vs document first. |
| **[[Azure Database for PostgreSQL]]** | Managed PostgreSQL (open-source, different engine) | Azure SQL | Different engine entirely. Customers on Postgres stay on Postgres (Azure Database for PostgreSQL); customers on SQL Server go to Azure SQL. Cross-engine migrations are re-platforming projects. |
| **Azure Database for MySQL / MariaDB** | Managed open-source relational DBs | Azure SQL | Separate product lines; distinct pricing and operational models. MariaDB was retired for new deployments in 2024. |
| **[[Azure Synapse Analytics]] dedicated SQL pool / Fabric Data Warehouse** | Analytics-optimized MPP SQL warehouses | Azure SQL | Different workload class — columnar MPP for analytics aggregation, not transactional OLTP. Don't use Azure SQL for petabyte-scale warehousing; don't use Synapse/Fabric DW for OLTP. |
| **AWS RDS for SQL Server / AWS Aurora** | Competing managed SQL services on AWS | Azure SQL | See VAR positioning. RDS for SQL Server is the direct comparable; Aurora is a re-platforming target (MySQL / PostgreSQL compatible, not SQL Server compatible). |

**Rule of thumb:** Azure SQL Database for greenfield relational workloads. Managed Instance for lift-and-shift of instance-level SQL Server workloads. SQL Server on VMs only when PaaS can't meet a specific requirement — document the reason. If the workload is analytics, not OLTP, it belongs in Fabric / Synapse, not Azure SQL.

## Where it surfaces

- **Azure portal** → SQL databases / SQL managed instances / SQL virtual machines. *GA.*
- **Azure CLI** — `az sql db`, `az sql mi`, `az sql vm` command families. *GA.*
- **Azure PowerShell** — `Az.Sql` module. *GA.*
- **SQL Server Management Studio (SSMS)** — full admin UI; connects to all three flavors. *GA.*
- **Azure Data Studio (ADS)** — cross-platform admin + query UI; notebooks for T-SQL. *GA.*
- **[[Visual Studio]] / VS Code** — SQL Server extensions, T-SQL IntelliSense, debugging. *GA.*
- **Bicep / ARM / Terraform** — declarative provisioning (`Microsoft.Sql/*` resource providers). *GA.*
- **[[Microsoft Defender for Cloud]] / Defender portal** — Defender for SQL alerts + posture. *GA.*
- **[[Microsoft Purview Data Governance|Purview Unified Catalog]]** — data discovery + classification of Azure SQL objects. *GA today.*
- **[[Azure Monitor]] / Log Analytics** — metrics, query store, audit logs. *GA.*
- **[[Microsoft Fabric]] Mirroring UI** — configure near-real-time replication into OneLake. *GA today for SQL DB and MI.*

## Recommended companions

- **[[Microsoft Defender for Cloud]] + Defender for SQL** — vulnerability assessment + advanced threat protection; catches SQL injection, anomalous access, credential-exfil patterns. Near-mandatory security attach on production databases.
- **[[Microsoft Purview Data Loss Prevention]] / Information Protection** — sensitivity labeling and column-level classification; estate-wide DLP policy coverage.
- **[[Microsoft Purview Data Governance]]** (Unified Catalog) — catalog Azure SQL objects + lineage into downstream analytics.
- **[[Microsoft Entra ID]] authentication** — Entra-only auth, MFA, Conditional Access on DBA access; replace SQL logins.
- **[[Azure Monitor]] + Log Analytics** — performance metrics, query-store insights, audit-log retention.
- **Azure Backup for SQL Server on Azure VMs** — managed backup orchestration for SQL-on-IaaS; PaaS flavors include built-in backups.
- **Azure Key Vault** — customer-managed keys for TDE, Always Encrypted key storage.
- **[[Microsoft Fabric]] Mirroring** — when the customer has both transactional Azure SQL and analytics ambitions, Mirroring replaces fragile ETL. *Positions Azure SQL as the OLTP source for a Fabric-centric analytics estate.*
- **[[Azure Hybrid Benefit]] + [[Azure Reservations]]** — on every SQL quote; both stack, and Hybrid Benefit is the dominant single lever.
- **[[Azure Migrate]]** — discovery + assessment + migration execution for on-prem SQL Server → Azure SQL anything. Pair on migration deals.

## VAR positioning

- **Hybrid Benefit for SQL Server is the decisive lever — run the math first.** Most Azure SQL deals into Microsoft-shop customers hinge on Hybrid Benefit. A customer with SQL Server Enterprise + SA sees 50-55% off the license portion of vCore pricing; Standard edition ~30-40%. PAYG-vs-Hybrid-Benefit is often the difference between Azure SQL looking expensive and looking cheaper than AWS RDS for SQL Server. **On every SQL quote for a customer with existing SQL Server + Software Assurance, present both PAYG and Hybrid Benefit line items** — the comparison sells itself. For customers without SA, surface the licensing conversation as part of the deal (subscription SQL Server licenses + SA are a precondition for the lever).
- **MI vs SQL DB is the most common sizing mistake.** Teams default to MI because "it's more like SQL Server," then pay 2-3× more per vCore than SQL DB for features they don't actually use. The honest discriminator: **does the app use SQL Agent, cross-database queries, Service Broker, CLR, linked servers, or instance-scoped features?** If yes, MI. If no, SQL DB is cheaper and lighter. Ask for the app's dependency list before quoting; don't let "managed instance" marketing push customers into the pricier flavor unnecessarily.
- **Hyperscale is the storage-growth answer.** For customers with databases that outgrow the standard GP/BC ceilings (4 TB on GP, ~4 TB on BC), **Hyperscale scales to 128 TB per database** with decoupled compute + storage, near-instant backups, and fast read replicas. Positioned against AWS Aurora on the "we need a cloud-native database that scales past legacy limits" conversation. For an SQL-Server-compatible Hyperscale workload, Azure has no peer — Aurora requires MySQL/Postgres re-platforming.
- **Serverless is the intermittent-workload lever.** For dev/test databases, low-traffic LOB apps, or bursty SaaS tenants, Azure SQL Database serverless auto-pause + per-second billing can be 60-90% cheaper than a provisioned tier with idle time. Position on apps where the database sits idle outside business hours — serverless billing during 16 idle hours/day is a compelling pitch. Don't use serverless for steady-state production; provisioned is cheaper when utilization is high.
- **Reservations on MI + SQL DB production capacity.** 3-year vCore Reservations stack with Hybrid Benefit; ~20-35% off compute on top of the license savings. **Production SQL vCores are reservation-eligible by default — if they're not reserved, the customer is overspending.** Same services motion as VM Reservations: identify steady-state capacity, model 1-yr vs 3-yr, quote the commitment alongside the database.
- **MI Link is the migration lever that actually works.** The Link feature (distributed availability groups between on-prem SQL Server 2016+ and MI) is the cleanest near-zero-downtime migration path for instance-level workloads. Pair with [[Azure Migrate]] assessment → Link bidirectional replication → cutover → decommission. For customers hesitant about PaaS lock-in, Link also works as a **DR target** — keep on-prem production, fail over to MI on disaster. The DR story buys confidence that often leads to full migration 6-12 months later.
- **Fabric Mirroring reframes the analytics conversation.** Traditional pitch: "stand up an ETL pipeline into Synapse/Fabric." New pitch: "turn on Mirroring — your OLTP data is in OneLake near-real-time with no pipeline." Removes the biggest integration pain in data-platform deals. For customers who are both on Azure SQL and evaluating a lakehouse, Mirroring dramatically improves Fabric's cost/benefit vs competing warehouses.
- **SQL Server on VMs is a migration-landing-pad, not a destination.** Common pattern: customer does lift-and-shift to SQL-on-VMs on day 1, then evaluates MI / SQL DB migration over 6-18 months. Quoting SQL-on-VMs by itself without an evaluation plan leaves the customer stuck in IaaS cost + ops burden indefinitely. **When quoting SQL-on-VMs, include the PaaS-assessment services line** — the margin on the migration project is where the real VAR value sits.
- **Defender for SQL is the production security attach.** SQL injection detection, anomalous-access alerts, vulnerability assessment (misconfigurations, missing patches, over-privileged accounts) — the standard SOC attach on database workloads. Per-server / per-DB pricing in the $15-35/month range; usually the cheapest line item on a SQL quote and the one customers regret omitting after a breach.
- **Data residency / sovereignty lives in region selection + CMK.** For regulated industries or EU customers, region choice drives data residency (Azure Germany, UK South/West, EU North/West, Switzerland North for sovereign workloads). Customer-managed keys in Azure Key Vault (BYOK) or Managed HSM satisfy most "Microsoft can't read our data at rest" compliance asks. For strict sovereignty (public-sector, defense), steer to **Microsoft Cloud for Sovereignty** or Azure Confidential Computing SKUs (DC-series hardware) — verify currently available regions and options at quote time.
- **Competitive landscape:**
  - **AWS RDS for SQL Server** — the direct comparable. Wins in AWS-shop accounts. **Loses badly when Hybrid Benefit applies** — AWS has no SQL Server license BYOL equivalent, so Azure SQL is 30-50% cheaper on SQL Server workloads for SA-licensed customers. Always lead with the Hybrid Benefit comparison in RDS-vs-Azure-SQL conversations.
  - **AWS Aurora** — not a SQL Server option; MySQL- or PostgreSQL-compatible. Positioned against Azure SQL Hyperscale for scale-out OLTP with cloud-native storage architecture. Aurora wins on AWS-native ecosystem integration; Hyperscale wins when the customer can't re-platform off SQL Server.
  - **AWS RDS for MySQL / PostgreSQL** — open-source alternatives; compare against Azure Database for MySQL / PostgreSQL (separate products), not Azure SQL.
  - **Google Cloud SQL for SQL Server** — functional but narrower feature set, smaller SQL-Server-shop presence. Rarely cross-quoted in Microsoft-channel deals.
  - **Oracle Database on Azure / OCI Autonomous Database** — different engine (Oracle, not SQL Server). Customers on Oracle stay on Oracle; rarely a cross-quote unless the customer is explicitly re-platforming off Oracle (major project, not a SQL decision).
  - **Self-managed SQL Server on any IaaS** — AWS EC2 + SQL Server, GCP Compute Engine + SQL Server, on-prem VMware + SQL Server. Hybrid Benefit for SQL Server only applies to **Azure Hybrid Benefit** on Azure IaaS (and a narrow "License Mobility through Software Assurance" allowance to authorized AWS outposts / shared tenancy — verify per contract). Position Azure's Hybrid Benefit as the standard path and flag that other clouds offer narrower BYOL terms.
- **Positioning vs those competitors:** Azure SQL wins on **Hybrid Benefit for SQL Server customers** (no AWS equivalent; decisive cost delta), **tenant-native Entra integration** (no federation complexity for SSO to DBs), **Fabric Mirroring** (near-zero-ETL analytics pipeline, no RDS equivalent), **MI's near-100% SQL Server compatibility** (RDS for SQL Server has multiple compatibility gaps), and **Hyperscale's 128 TB ceiling** (Aurora requires re-platforming; RDS for SQL Server tops out much lower). **Where Azure loses:** AWS-shop customers with strong data gravity on AWS, Aurora-ideal workloads where the customer is willing to re-platform off SQL Server, pure Postgres/MySQL shops, and accounts where the customer's SQL expertise + ops tooling is AWS-native and migration friction outweighs the Hybrid Benefit savings.
- **Don't quote SQL Server on VMs when PaaS fits — and don't quote MI when SQL DB fits.** The two most common over-quotes on Azure SQL deals. Always ask: "what SQL Server surface area does the app actually use?" Answer determines the flavor. Document the reason when quoting the pricier flavor — customers re-evaluate database spend annually.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure Hybrid Benefit]] — decisive cost lever for SQL Server customers with Software Assurance
- [[Azure Reservations]] — 1-yr / 3-yr vCore commitments; stacks with Hybrid Benefit
- [[Azure Virtual Machines]] — underlying IaaS for SQL Server on VMs
- [[Microsoft Fabric]] — Mirroring replicates Azure SQL DB / MI into OneLake; Fabric SQL Database is a distinct analytics-adjacent SKU
- [[Azure Cosmos DB]] — NoSQL sibling; different data model, same Azure subscription
- [[Azure Database for PostgreSQL]] — open-source relational sibling
- [[Azure Synapse Analytics]] — legacy analytics; absorbed into Fabric
- [[Microsoft Defender for Cloud]] — Defender for SQL threat protection + vulnerability assessment
- [[Microsoft Purview Data Loss Prevention]] — DLP + sensitivity labeling on Azure SQL columns
- [[Microsoft Purview Data Governance]] — Unified Catalog + lineage for Azure SQL estate
- [[Azure Monitor]] — metrics, query store, audit-log destination
- [[Microsoft Entra ID]] — authentication + Entra-only auth + Conditional Access
- [[Azure Migrate]] — on-prem SQL Server → Azure SQL migration execution
- [[Azure Virtual Network]] — MI VNet integration; SQL DB private-endpoint integration

## External links

- [Azure SQL documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/azure-sql/)
- [Azure SQL Database pricing](https://azure.microsoft.com/en-us/pricing/details/azure-sql-database/)
- [Azure SQL Managed Instance pricing](https://azure.microsoft.com/en-us/pricing/details/azure-sql-managed-instance/)
- [Azure Hybrid Benefit for SQL Server](https://azure.microsoft.com/en-us/pricing/hybrid-benefit/)
- [Fabric Mirroring for Azure SQL Database](https://learn.microsoft.com/en-us/fabric/database/mirrored-database/azure-sql-database)
- [MI Link feature overview](https://learn.microsoft.com/en-us/azure/azure-sql/managed-instance/link-feature)
