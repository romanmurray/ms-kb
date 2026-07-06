---
type: product
suite: Server
category: database
status: ga
pillars: [Server]
deployment-model: [on-prem, hybrid, cloud]
in-skus: [SQL-Server-Enterprise, SQL-Server-Standard]
aliases: [SQL Server 2025, SQL Server 2022, SQL Server 2019, SQL Server 2017, SQL Server 2016, SQL2022, SQL2019, MSSQL, Microsoft SQL Server]
related:
  - "[[Windows Server]]"
  - "[[Active Directory]]"
  - "[[Azure Hybrid Benefit]]"
  - "[[Azure Arc]]"
  - "[[Azure Local]]"
  - "[[Azure Migrate]]"
  - "[[Azure Virtual Machines]]"
  - "[[Azure SQL]]"
  - "[[Microsoft Fabric]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Microsoft Purview Data Loss Prevention]]"
  - "[[Microsoft Purview Data Governance]]"
  - "[[Azure Monitor]]"
  - "[[Microsoft Entra ID]]"
tags: [product, server, on-prem, sql-server, database]
url: https://learn.microsoft.com/en-us/sql/sql-server/
---

# SQL Server

> **Microsoft's flagship relational database engine** — runs on Windows, Linux, and containers; powers OLTP, mixed-workload, and embedded analytics across enterprise, mid-market, and ISV deployments. Sold in two paid editions (**Standard** and **Enterprise**) plus the free **Developer** (full Enterprise feature set, non-production only) and **Express** (capped at 50 GB / 4 cores / 1.4 GB buffer pool on SQL Server 2025; 10 GB on prior versions) tiers. The hosting-only **Web** edition was retired in SQL Server 2025 — hosters move to Standard or Enterprise. Licensing is **Per-Core** (4-core minimum per processor, 2-core packs) for both editions; Standard also offers an alternative **Server + CAL** model. **SQL Server 2025 is the current GA release** (Build 17.0.1000.7, GA November 18, 2025); SQL Server 2022 (mainstream support through January 2028), 2019, 2017, 2016, and 2014 are still widely deployed under various lifecycle states. Optional Software Assurance unlocks Enterprise's **unlimited virtualization** entitlement, the **License by vCore** option, and [[Azure Hybrid Benefit]] mobility into [[Azure SQL]] and [[Azure Virtual Machines|Azure VMs]].

## What it is

SQL Server is a **multi-component data platform**, not just a relational engine. The Database Engine is the core; SSAS (Analysis Services), SSRS (Reporting Services), and SSIS (Integration Services) are companion components that share the SQL Server SKU and licensing. Master Data Services and Machine Learning Services round out the platform. Microsoft ships a major LTSC release roughly every two to three years, with **5 years mainstream support** and **5 years extended support**, plus paid ESU for eligible customers beyond that.

### Editions

| Edition | License model | Best for | Notes |
|---|---|---|---|
| **Enterprise** | Per-Core only (Server+CAL retired for Enterprise after SQL 2012) | Mission-critical OLTP, BI, in-memory, HA at scale | Full feature set. **Unlimited virtualization with Software Assurance** — license all physical cores on a host and run unlimited SQL VMs on it. Always On Availability Groups (up to 8 secondaries, 5 sync), Resource Governor, partitioned-table parallelism, in-memory hybrid buffer pool with direct write, memory-optimized TempDB metadata, advanced R/Python, AVX-512, hardware acceleration. |
| **Standard** | Per-Core **or** Server+CAL | Departmental and mid-market OLTP, basic BI | **SQL Server 2025 caps: lesser of 4 sockets or 32 cores per instance, 256 GB buffer pool. SQL Server 2022 and earlier caps: 24 cores / 128 GB buffer pool.** **32 GB columnstore segment cache**, **32 GB memory-optimized data per DB** (both releases). Failover Cluster Instances limited to 2 nodes. **Basic Availability Groups only** (2 replicas, 1 database) — no full Always On AGs. Backup compression, encrypted backups, TDE, Always Encrypted, ledger, and Microsoft Entra auth all included. |
| **Developer** | Free; non-production only | Dev / test / training | Same feature set as Enterprise, restricted by license to non-production use. The reference SKU for development workstations and CI environments — never run a production workload on Developer. |
| **Express** | Free | Embedded, learning, very small DBs | **Hard caps:** 10 GB max database size, lesser of 1 socket / 4 cores, 1.4 GB buffer pool. No SQL Agent. Suitable for small-app embedded scenarios; not a production DB engine for anything that grows. **LocalDB** is a smaller variant for developer-tools use only. |
| **Web** | SPLA / hosting providers only | Public-facing web hosting | Available only to hosters under the Service Provider License Agreement; not orderable through volume licensing or CSP. **Retired in SQL Server 2025** — hosters move to Standard or Enterprise from that release forward. |

**Evaluation edition** — full Enterprise feature set, 180-day time-limited install. Used for proof-of-concept and pre-purchase trials.

### SQL Server 2025 — what changed

SQL Server 2025 (17.x) **GA'd November 18, 2025** (Build 17.0.1000.7). Key shifts: **Web edition is removed**, **Standard edition caps raised** (32 cores from 24, 256 GB buffer pool from 128), and Microsoft has invested heavily in vector / AI-data capabilities (native vector type, integrated AI Builder workflows, deeper [[Microsoft Fabric]] mirroring). The `PREVIEW_FEATURES` database-scoped configuration lets DBAs opt into preview features that will become GA in subsequent cumulative updates.

### Lifecycle and supported versions

| Release | GA | Mainstream end | Extended end | ESU available | Notes |
|---|---|---|---|---|---|
| **SQL Server 2025** | Nov 18 2025 | TBD (verify Microsoft Lifecycle) | TBD (verify Microsoft Lifecycle) | TBD | Current GA. Vector type, AI integration, Web edition removed, Standard caps raised to 32 cores / 256 GB buffer pool. |
| **SQL Server 2022** | Nov 2022 | Jan 2028 | Jan 2033 | Through ~2036 | Current LTSC. Azure Arc-connected features (PAYG, Entra auth, Defender for SQL, Purview policies), link feature for Azure SQL MI, ledger for SQL Server, T-SQL improvements. |
| **SQL Server 2019** | Nov 2019 | Feb 2025 | Jan 2030 | Yes (paid) | In extended support; security updates only. Still very widely deployed. |
| **SQL Server 2017** | Oct 2017 | Oct 2022 | Oct 2027 | Yes (paid) | First release with Linux + container support. Final year of extended support starting late 2026. |
| **SQL Server 2016** | Jun 2016 | Jul 2021 | Jul 2026 | Yes (paid) | **Extended support ends July 2026** — major lifecycle event in the 2026 calendar. Customers running 2016 face the same migrate / upgrade / pay-ESU choice as 2012/R2. |
| **SQL Server 2014** | Jun 2014 | Jul 2019 | Jul 2024 | Yes (paid; **free on Azure VMs**) | Past extended support. Free ESU when migrated to Azure VMs — strongest commercial migration lever for end-of-life SQL Server. |
| **SQL Server 2012** | Apr 2012 | Jul 2017 | Jul 2022 | Yes (paid; **free on Azure VMs**) | Past extended support. Same Azure-free-ESU lever as 2014. |
| **SQL Server 2008 / 2008 R2** | retired | retired | Jul 2019 | Ended Jul 2023 (was free on Azure VMs) | Effectively retired; any deployment is unsupported. |

Paid ESU on-prem follows the standard escalating-price pattern (Year 1 baseline, Year 2 ~2×, Year 3 ~3×). **SQL Server 2014 / 2012 free ESU when running on Azure VMs through their respective ESU windows** is the most economically attractive end-of-life path — it pairs lifecycle relief with [[Azure Hybrid Benefit]] savings on the Azure compute.

### Components

- **Database Engine** — the OLTP / mixed-workload core. T-SQL, query optimizer, storage engine, in-memory OLTP, columnstore.
- **Analysis Services (SSAS)** — OLAP cubes, tabular models. Tabular dominates new deployments; multidimensional is legacy.
- **Reporting Services (SSRS)** — pixel-perfect reporting; paginated reports, subscriptions, shared datasets. Power BI Report Server is the SSRS-derived sibling for [[Power BI]] customers.
- **Integration Services (SSIS)** — ETL / data movement. Azure Data Factory is the cloud successor for greenfield; SSIS lift-and-shift via SSIS Integration Runtime in ADF is the migration path.
- **Master Data Services (MDS)** — master data management; smaller install base, broadly maintenance-mode.
- **Machine Learning Services (In-Database)** — R and Python execution inside the engine. Limited to 2 cores on Standard; full parallelism on Enterprise.
- **Data Quality Services (DQS)** — data cleansing and matching; companion to MDS / SSIS.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **SQL Server** (this note) | On-prem / IaaS relational database engine — perpetual or subscription license, runs on customer hardware, VMs, containers, or Azure VMs | [[Azure SQL]] family | Azure SQL is **the managed (PaaS) family** — SQL Database (pure PaaS), Managed Instance (near-100% SQL Server compatibility, PaaS), and SQL Server on Azure VMs (IaaS). SQL Server is the **product**; Azure SQL is what Microsoft sells when they manage it for the customer. Same engine DNA across all flavors. |
| **[[Azure SQL|Azure SQL Database]]** | Pure PaaS — Microsoft manages OS + engine + HA + backups | SQL Server | SQL DB exposes a **database**, not an instance. No SQL Agent, no cross-database queries, no CLR. The lightest operational burden but smaller surface area. SQL Server on customer hardware exposes the **full instance**. Pick SQL DB for greenfield; pick SQL Server for instance-level workloads. |
| **[[Azure SQL|Azure SQL Managed Instance]]** | PaaS with near-100% SQL Server surface area | SQL Server | MI gives the **full instance** in PaaS form (SQL Agent, cross-DB queries, Service Broker, CLR). Pricier per vCore than SQL DB. The standard lift-and-shift PaaS target for on-prem SQL Server workloads with instance-level dependencies. |
| **[[Microsoft Fabric]] SQL Database** | T-SQL database inside Fabric, billed per Fabric Capacity Unit | SQL Server / Azure SQL DB | A Fabric workload — analytics-adjacent OLTP for developers building apps alongside their Fabric estate. Different pricing model (Fabric capacity, not vCore). Not the answer for general-purpose OLTP. |
| **[[Microsoft Access]]** | Desktop database / forms tool with Jet/ACE engine | SQL Server | Access is a **desktop tool**, not a server DB. Customers running Access apps that have outgrown a single user can promote the back-end to SQL Server (or Azure SQL DB) with [[Microsoft Access]] retained as the front-end. |
| **MSDE / SQL Server Express** | Free, capped SQL Server engine for embedded apps | SQL Server (paid editions) | Express is **the same engine** with hard caps (10 GB DB, 1 socket / 4 cores, 1.4 GB buffer pool). Suitable for embedded ISV apps and small workloads; outgrows itself fast. MSDE was the pre-2005 name; Express is current. |
| **Azure Synapse / Fabric Data Warehouse** | MPP analytical SQL warehouses | SQL Server | Different workload class — columnar MPP for analytics aggregation, not transactional OLTP. Don't run analytics on SQL Server LTSC and don't run OLTP on Synapse / Fabric DW. |
| **PostgreSQL / MySQL / MariaDB** (Azure or otherwise) | Open-source relational engines | SQL Server | Different engines, different SQL dialects, different operational tooling. Customers on Postgres stay on Postgres; cross-engine moves are re-platforming projects, not migrations. |
| **Oracle Database** | Oracle's commercial RDBMS | SQL Server | Direct competitor. Migrations between the two are major projects (T-SQL ↔ PL/SQL, different optimizer behavior, different HA stacks). Microsoft's [[Azure Migrate]] and SQL Server Migration Assistant (SSMA) for Oracle are the standard tooling. |
| **NoSQL stores ([[Azure Cosmos DB]], MongoDB, DynamoDB)** | Document / key-value / graph DBs | SQL Server | Different data model. Customers asking "which database" without specifying workload need a relational-vs-document conversation first. SQL Server is the relational answer; Cosmos / Mongo / Dynamo are the NoSQL options. |

**Rule of thumb:** SQL Server is the **on-prem / IaaS engine**; Azure SQL is the **managed family** that wraps it. Pick SQL Server when the customer runs the host (physical, VM, container, Azure VM with full OS control). Pick an Azure SQL flavor when Microsoft can manage the substrate. Document the reason for picking SQL Server on Azure VMs over a PaaS flavor — that decision is the single most-second-guessed line item on Azure SQL deals.

## Architecture and deployment

- **Operating systems** — Windows Server is the dominant host OS (Standard or Datacenter; both work with both SQL editions). **Linux support since SQL Server 2017** — RHEL, Ubuntu, SUSE; same engine binaries, same T-SQL, same management tools. **Container support** — official Microsoft images for Linux containers; Windows containers are deprecated for SQL Server.
- **High availability** — **Always On Failover Cluster Instances (FCI)** for instance-level HA on shared storage (Standard up to 2 nodes; Enterprise up to 16). **Always On Availability Groups (AGs)** for database-level HA + read scale-out (Enterprise: 8 secondaries, 5 sync; Standard: Basic AGs only — 2 replicas, 1 DB). **Distributed AGs** (Enterprise only) span clusters or data centers. **Clusterless AGs** for read-scale topologies without Windows Failover Clustering.
- **Disaster recovery** — Log shipping (all paid editions), database mirroring (deprecated; planned removal), AG asynchronous replicas, **Link feature for Azure SQL MI** (distributed AGs between on-prem SQL Server 2016+ and Azure SQL MI for migration or DR; Enterprise + SA, or Standard with caveats).
- **Backup** — Full / differential / log backups; backup compression on all paid editions; encrypted backups on Enterprise + Standard. **Backup to Azure Blob over REST** is native; **Snapshot backup** for fast file-level point-in-time on storage that supports it.
- **Patching** — Cumulative Updates (CUs) every ~2 months during mainstream; security-only updates after mainstream end. **SQL Server enabled by Azure Arc** projects on-prem SQL Server into Azure for vulnerability assessment, automatic patching coordination, and PAYG billing.
- **Domain join** — production SQL Server typically runs on a domain-joined [[Active Directory]] member host. SQL authentication is supported as a fallback; **Microsoft Entra authentication** (formerly Azure AD auth) requires SQL Server 2022 + Azure Arc enrollment.
- **Containers / Kubernetes** — official Linux container images for dev/test and modernized deployments. **SQL Server Big Data Clusters** (Kubernetes-orchestrated SQL + Spark + HDFS) was deprecated in Feb 2025 and removed in SQL Server 2022 cumulative updates — not a migration target.

## Licensing and prerequisites

SQL Server uses the **Per-Core licensing model** as the default for both editions, with **Server + CAL** as an alternative for Standard only. Distinct from [[Windows Server]]'s Core+CAL (where customer must buy both): SQL Server's Server+CAL replaces Per-Core, doesn't stack on top.

- **Per-Core licensing** — license by **physical cores** on the host (or **vCores** on a VM if licensing per VM). **4-core minimum per processor** (or per VM). 2-core packs at the price points published in [[SQL Server Standard]] and [[SQL Server Enterprise]]. **Enterprise + Software Assurance grants unlimited virtualization** — license all physical cores on a host and run unlimited SQL VMs / instances on that host.
- **Server + CAL (Standard only)** — server license + per-user or per-device CALs. Cheaper for small user counts; expensive at scale. **Enterprise CAL agreements are no longer available for new purchases** (retired post-SQL 2012). Existing Enterprise + CAL customers under SA can renew, but cap at 20 cores per instance.
- **License by vCore (new SA benefit)** — Software Assurance customers can elect **virtual OSE-based** licensing as an alternative to Per-Core. Useful for densely-virtualized environments where Per-Core math on the physical host is uneconomical.
- **License Mobility through Software Assurance** — move licenses between servers / data centers within 90 days. The basis for [[Azure Hybrid Benefit]] for SQL Server.
- **[[Azure Hybrid Benefit]] for SQL Server** — apply on-prem Enterprise / Standard licenses with active SA to Azure SQL Database (vCore tiers), Azure SQL Managed Instance, and SQL Server on Azure VMs. **The single largest cost lever on Microsoft-stack Azure SQL deals.** Standard licenses translate roughly 1:1 vCore (or 1 SQL core ≈ 4 General Purpose vCores); Enterprise licenses get broader exchange rights (1:1 to Business Critical or 1:4 to General Purpose, plus access to Hyperscale tiers). Verify current exchange rates at quote time — Microsoft updates them.
- **Pay-as-you-go via [[Azure Arc]]** — newer cloud-style subscription path. **$73 / core / month** Standard, **$274 / core / month** Enterprise (April 2026 list). Per-core monthly billing through Azure for Arc-enrolled SQL Server 2022 instances. No SA needed. Best fit for short-term workloads, OPEX-mandate customers, or customers without active SA. Check the Azure pricing calculator at quote time.
- **Software Assurance** — optional on perpetual licenses; required for **AHB**, **License Mobility**, **License by vCore**, **Enterprise unlimited virtualization**, **failover rights** (free passive replica entitlement), **new-version upgrade rights**, and **License Mobility** between data centers. **Standard practice on enterprise SQL deployments.** SA also unlocks Step-up SKUs (Standard → Enterprise) and the SQL-on-Azure-Arc benefits.
- **Failover rights with SA** — customers with active SA get a **free passive secondary** for HA (Always On AG, FCI, or log shipping) without a separate license. The passive replica must remain truly passive — no read queries, no backups, no reporting workloads. **Standard-without-SA customers must license the passive secondary separately.**
- **CALs (Standard + Server+CAL only)** — User CAL or Device CAL; ~$230 list each. Not interchangeable post-purchase. CALs from a higher SQL version cover lower versions; the reverse is not true. **Standard SQL CALs are distinct from Windows Server CALs** — both required if the customer accesses SQL on a Windows Server host.
- **License notes** — see [[SQL Server Standard]] and [[SQL Server Enterprise]] for SKU-specific pricing, edition-selection logic, and CAL math. Edition / virtualization details live there.

## Where it surfaces

- **SQL Server Management Studio (SSMS)** — the production admin GUI for Database Engine, SSAS, SSRS, SSIS. Free download. The daily driver for DBAs.
- **Azure Data Studio (ADS)** — cross-platform admin + query UI; T-SQL notebooks; Jupyter integration. Strong on Linux / macOS DBA workflows.
- **[[Visual Studio]] + SQL Server Data Tools (SSDT)** — schema projects, BI projects (SSAS, SSRS, SSIS); offline schema compare and deployment.
- **VS Code + mssql extension** — lightweight T-SQL editor, IntelliSense, debugging.
- **PowerShell (`SqlServer` module)** — scripting and automation; the production CI/CD scripting surface.
- **`sqlcmd` utility** — command-line query and script execution.
- **SQL Server Configuration Manager** — Windows-only service / network protocol / instance config tool.
- **SQL Server Agent** — built-in scheduler for jobs, backups, alerts. Standard + Enterprise; not in Express.
- **[[Azure Arc]]** — projects on-prem / multi-cloud SQL Server 2022 into Azure for unified management, vulnerability assessment, Defender for SQL, Microsoft Entra auth, Microsoft Purview policies, and PAYG billing. Free management tier; paid features billed via Azure subscription.
- **[[Microsoft Defender for Cloud]] / Defender for SQL** — vulnerability assessment, advanced threat protection, anomalous-access detection. Per-instance / per-DB pricing. The standard SOC attach on production SQL deployments.
- **[[Microsoft Purview Data Loss Prevention]] / [[Microsoft Purview Data Governance|Purview Unified Catalog]]** — sensitivity labeling, classification, lineage. SQL Server 2022 + Azure Arc surfaces Purview policies in-engine.
- **[[Azure Monitor]] / Log Analytics** — perf counters, query store, audit logs (via the Azure Monitor Agent on Arc-enrolled or Azure VM SQL hosts).

## Recommended companions

- **[[Windows Server]]** — the dominant host OS for SQL Server. Standard or Datacenter both work; Datacenter unlocks unlimited virtual OSEs for dense SQL VM hosts (pairs nicely with SQL Enterprise + SA's unlimited virtualization).
- **[[Active Directory]]** — domain-joined SQL Server is the standard production posture; Windows authentication is preferred over SQL authentication.
- **[[Azure Hybrid Benefit]]** — apply on-prem SQL Server SA to Azure SQL Database, Managed Instance, or SQL Server on Azure VMs. **The single largest cost lever on Azure SQL deals**; quote on every SQL migration.
- **[[Azure Arc]]** — Arc-enable SQL Server 2022 for unified management, Defender for SQL, Microsoft Entra auth, Purview policies, vulnerability assessment, and PAYG billing across on-prem / multi-cloud estates.
- **[[Microsoft Defender for Cloud]] + Defender for SQL** — production threat detection and vulnerability assessment; near-mandatory security attach.
- **[[Microsoft Purview Data Loss Prevention]] / [[Microsoft Purview Data Governance]]** — DLP, sensitivity labeling, lineage, Unified Catalog coverage of SQL Server objects.
- **[[Azure Migrate]]** — assessment + replication for on-prem SQL Server → [[Azure SQL]] (any flavor) migrations. Standard tooling for modernization deals.
- **[[Microsoft Fabric]] Mirroring** — when the customer has both transactional SQL Server and analytics ambitions, Mirroring replicates SQL Server (via the Azure SQL DB / MI bridge or Arc) into OneLake near-real-time. Removes ETL pain.
- **[[Azure SQL]]** — the modernization destination family. Most production on-prem SQL Server estates eventually evaluate a PaaS migration.

## VAR positioning

- **Lifecycle pressure is the #1 conversation driver in 2026.** SQL Server 2016 extended support ends **July 2026** — a major event in the year's lifecycle calendar. SQL Server 2014 and 2012 are past extended; ESU is paid (and escalates), free only if migrated to Azure VMs through their ESU windows. **Always raise lifecycle in any conversation with a customer running 2017 or older** — there's a quote in it. The Azure-VM-with-AHB-and-free-ESU path is consistently the most commercially attractive option for customers willing to move.
- **AHB for SQL Server is the decisive lever.** Customers with active Software Assurance on SQL Server can apply licenses to **Azure SQL Database (vCore), Azure SQL Managed Instance, and SQL Server on Azure VMs** — typically 30-40% off Standard vCore costs and 50-55% off Enterprise. **Always present both PAYG and AHB line items** on any Azure SQL quote into a SA-licensed customer; the comparison sells itself. AWS RDS for SQL Server has no equivalent — the AHB delta is the sharpest competitive edge Azure has on SQL Server workloads.
- **Edition selection is real money.** Enterprise lists at ~$15,123 / 2-core pack — roughly **3.8× Standard's $3,945 / 2-core pack**. The break-even is workload-driven, not host-density-driven (unlike Windows Server). Push to Enterprise when the customer needs **Always On Availability Groups (full, not Basic)**, **Resource Governor**, **partitioned-table parallelism**, **in-memory OLTP without Standard's 32 GB cap**, **online indexing / online schema change**, **>128 GB buffer pool**, **>24 cores per instance**, or **unlimited virtualization with SA**. Standard wins everywhere else — and reflexively quoting Enterprise for HA when Basic AGs or FCI would suffice burns customer budget.
- **Standard's Basic Availability Groups are usually enough.** Many customers think "Always On = Enterprise"; in practice, Standard's Basic AGs (2 replicas, 1 DB) plus a 2-node FCI cover most mid-market HA / read-scale needs. Verify the customer actually needs full Always On (multi-DB AGs, >2 replicas, sync replication beyond 1 secondary, distributed AGs) before committing Enterprise dollars. **The "we need Enterprise for HA" reflex is the most common Standard-vs-Enterprise over-quote.**
- **Enterprise + SA's unlimited virtualization is the densely-virtualized SQL play.** License all physical cores on a host with Enterprise + SA, and run unlimited SQL VMs on that host. For VMware-conversion or Hyper-V-consolidation projects with many SQL workloads, **Enterprise + SA + unlimited virtualization + [[Windows Server Datacenter]] is the canonical dense-SQL stack**. Pair with [[Azure Local]] when the customer wants Microsoft-operated HCI.
- **Server+CAL is a Standard niche, not a default.** Server+CAL ($989/server + $230/CAL) is cheaper than Per-Core for small user counts on small-core hosts (e.g., a department app with 25 named users on a 4-core box). At any meaningful core count or user count, Per-Core wins. **Reflexive Server+CAL quotes leave money on the table at scale**; reflexive Per-Core quotes overcharge small-user departmental apps. Run both math options on Standard quotes and pick the cheaper one.
- **PAYG via Azure Arc is the modern OPEX lever.** Per-core monthly billing — $73 Standard, $274 Enterprise — without SA. Best for customers running short-term SQL workloads, OPEX-mandate environments, or customers without active Software Assurance. Doesn't replace perpetual + SA for long-lived production estates, but it's a credible answer for the "I want to spin up SQL temporarily and not buy a license" conversation.
- **Linux SQL Server is real and growing.** Customers running production SQL Server on RHEL or Ubuntu is no longer a curiosity — same engine, same T-SQL, same SSMS / ADS connectivity, same Always On AGs (clustering via Pacemaker on Linux instead of Windows Failover Clustering). Linux SQL on cheaper-OS hosts is a TCO win for greenfield SQL deployments where the customer doesn't need Windows Server-specific roles. Doesn't change the SQL Server licensing math; the Windows Server CAL is what disappears.
- **Don't quote SQL Server for analytics.** SQL Server LTSC handles columnar with columnstore indexes, but at petabyte scale, **[[Microsoft Fabric]] / Azure Synapse** are the right answers. Mixing OLTP and warehousing on a single SQL Server instance is the most common architectural mistake in mid-market SQL deployments. Push analytics to Fabric, keep OLTP on SQL Server, use **[[Microsoft Fabric]] Mirroring** to bridge them without ETL.
- **The migration motion: SQL on VM → Managed Instance → SQL DB.** Customers rarely jump straight to PaaS. Standard sequence: lift-and-shift to **SQL Server on Azure VMs** (with AHB applied), evaluate **MI** for instance-level workloads, evaluate **SQL DB** for re-platformable DBs. **Quote SQL-on-VMs without a PaaS-evaluation services line item and the customer stays in IaaS forever** — the margin is in the migration project, not the IaaS subscription. See [[Azure Migrate]] for the standard tooling.
- **Defender for SQL is the production security attach.** SQL injection detection, anomalous-access alerts, vulnerability assessment (misconfigurations, missing patches, over-privileged accounts) — the standard SOC attach on production SQL deployments. Per-server / per-DB pricing in the $15-35/month range. Cheap enough that it's the lowest-friction security upsell on every SQL Server quote.
- **Competitive landscape:**
  - **Oracle Database** — the long-standing enterprise RDBMS competitor. Migrations between Oracle and SQL Server are major projects, not casual decisions. SQL Server wins on TCO (license + support), Microsoft-stack integration, and AHB economics on Azure; Oracle retains share in legacy enterprise (financial services, telco, government) and in Oracle-app-bound shops (E-Business Suite, PeopleSoft, JDE on Oracle DB). SSMA for Oracle is the standard tooling.
  - **PostgreSQL (open source / Aurora-compatible / Azure Database for PostgreSQL)** — the dominant open-source relational DB. Greenfield app teams increasingly default to Postgres. SQL Server retains share with .NET stacks, Microsoft-shop customers, and customers with existing SQL Server expertise + tooling.
  - **MySQL / MariaDB** — open-source web-app DBs. Smaller competitive overlap; rarely a head-to-head with SQL Server in enterprise. MariaDB managed services are largely deprecated across the major clouds.
  - **AWS RDS for SQL Server** — the direct PaaS competitor. Loses badly when AHB applies — AWS has no SQL Server BYOL equivalent at parity. Always lead with the AHB comparison in RDS-vs-Azure-SQL conversations.
  - **AWS Aurora / Google Cloud Spanner** — cloud-native scale-out alternatives, MySQL or PostgreSQL-flavored. Re-platforming targets when the customer is willing to move off SQL Server entirely; not a like-for-like comparison.
  - **MongoDB / [[Azure Cosmos DB]] / DynamoDB** — NoSQL alternatives for document workloads. Different data model; not a direct SQL Server competitor unless the customer is making a relational-vs-NoSQL architecture decision.
- **Position vs Postgres:** for greenfield apps without a SQL Server skills bench or .NET / Microsoft-stack tie-in, Postgres is often the right answer. For Microsoft-shop customers, .NET apps, BI estates with SSAS / SSRS / Power BI dependencies, or workloads with heavy stored-procedure logic, SQL Server retains its edge. **Diagnose what the workload depends on before recommending the engine.**

## Related

- [[Windows Server]] — dominant host OS for SQL Server; pairs with SQL Standard or SQL Enterprise depending on density / HA needs
- [[Active Directory]] — domain authentication and identity; Windows-auth is the standard production posture
- [[Azure Hybrid Benefit]] — apply SA-covered SQL Server licenses to Azure SQL DB, MI, and SQL on Azure VMs; the largest commercial lever on Azure SQL deals
- [[Azure Arc]] — Arc-enable SQL Server 2022 for unified management, Defender for SQL, Microsoft Entra auth, Purview policies, PAYG billing
- [[Azure Local]] — Microsoft-operated HCI; pairs with Enterprise + SA + Datacenter for densely-virtualized SQL workloads
- [[Azure Migrate]] — on-prem SQL Server → Azure SQL migration assessment and execution
- [[Azure Virtual Machines]] — Azure-hosted VMs running SQL Server (with AHB applied)
- [[Azure SQL]] — the modernization destination family (Database, Managed Instance, SQL Server on Azure VMs)
- [[Microsoft Fabric]] — analytics destination; Mirroring replicates SQL Server data into OneLake without ETL
- [[Microsoft Defender for Cloud]] — Defender for SQL covers Azure SQL, Arc-enrolled SQL Server, and SQL Server on Azure VMs
- [[Microsoft Purview Data Loss Prevention]] — sensitivity labeling and DLP for SQL Server columns
- [[Microsoft Purview Data Governance]] — Unified Catalog and lineage for SQL Server objects
- [[Azure Monitor]] — perf counters, query store, audit logs from SQL Server hosts (Azure VM, Arc, or AMA)
- [[Microsoft Entra ID]] — Microsoft Entra authentication for SQL Server 2022 + Azure Arc

## External links

- [SQL Server documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/sql/sql-server/)
- [SQL Server 2022 — what's new (Microsoft Learn)](https://learn.microsoft.com/en-us/sql/sql-server/what-s-new-in-sql-server-2022)
- [Editions and supported features of SQL Server 2022 (Microsoft Learn)](https://learn.microsoft.com/en-us/sql/sql-server/editions-and-components-of-sql-server-2022)
- [SQL Server pricing (Microsoft)](https://www.microsoft.com/en-us/sql-server/sql-server-2022-pricing)
- [SQL Server 2022 lifecycle (Microsoft Learn)](https://learn.microsoft.com/en-us/lifecycle/products/sql-server-2022)
- [SQL Server licensing data sheet (Microsoft)](https://www.microsoft.com/licensing/docs/view/SQL-Server)
- [Azure Hybrid Benefit for SQL Server (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/azure-sql/azure-hybrid-benefit)
- [SQL Server enabled by Azure Arc (Microsoft Learn)](https://learn.microsoft.com/en-us/sql/sql-server/azure-arc/overview)
