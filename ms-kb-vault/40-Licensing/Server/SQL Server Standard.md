---
type: license
suite: Server
sku-family: SQL Server
price-usd: 3945.00
billing: per-2-core-pack
seat-cap: 4-core minimum per processor or per VM
aliases: [SQL Server 2025 Standard, SQL Server 2022 Standard, SQL Server 2019 Standard, SQL Standard, MSSQL Standard]
includes-products:
  - "[[SQL Server]]"
compatible-addons:
  - "[[Azure Hybrid Benefit]]"
  - "[[Microsoft Defender for Cloud]]"
step-up:
  - "[[SQL Server Enterprise]]"
best-for-roles:
  - "[[IT Administrator]]"
  - "[[Developer]]"
tags: [license, server, on-prem, sql-server, database]
url: https://www.microsoft.com/en-us/sql-server/sql-server-2022-pricing
---

# SQL Server Standard

> The Standard edition of [[SQL Server]] — the right answer for departmental and mid-market OLTP, basic BI, and HA up to 2-node Failover Cluster Instances or Basic Availability Groups. Per-Core licensing with a **4-core-per-processor minimum** sold in 2-core packs (~$3,945 MSRP per pack), or **Server + CAL** as an alternative ($989 server + $230/CAL) for small user counts. Capped at 24 cores / 128 GB buffer pool / 32 GB columnstore segment cache per instance — Enterprise step-up needed above those ceilings or for full Always On Availability Groups. Optional Software Assurance unlocks [[Azure Hybrid Benefit]] mobility, License by vCore, and free passive failover replicas.

**Price:** $3,945 USD MSRP per 2-core pack — Open NL ERP reference; actual pricing varies by program (EA, MCA-E, CSP, Open Value, SPLA).
**Per-core math:** ~$1,972 list per core × 4-core minimum per processor or per VM = $7,890 floor per host or per licensed VM. Add 2-core packs above 4 cores. **License the higher of physical cores on the host (per-host model) or vCores on the VM (per-VM model)** — customers pick the cheaper model at quote time.
**Server + CAL alternative:** $989 USD MSRP per server license + $230 per User CAL or Device CAL. Cheaper than Per-Core for small user counts on small-core hosts (e.g., a 4-core departmental box with ≤25 named users); Per-Core wins above that. Run both math options at quote time.
**PAYG via [[Azure Arc]]:** **$73 / core / month** for SQL Server Standard on Arc-enrolled hosts (April 2026 list). No Software Assurance needed; check the Azure pricing calculator for current rates and reservation tiers.
**Channels:** CSP/NCE, MPSA, EA (+EAS, SCE), MCA-E, OVOVS, SPLA (hosters), Web Direct (PAYG via [[Azure Arc]] only). Per Product Terms April 2026 — Windows Server / SQL Server Subscription Product Terms were consolidated April 1, 2026 to grant subscription customers AHB rights equivalent to SA-covered perpetual customers.
**Editions of SQL Server Standard in support:** **2025 (current LTSC, GA Nov 2025)**, 2022 (LTSC, mainstream support through Jan 2028), 2019 (extended support through Jan 2030, security-only), 2017 (extended through Oct 2027), 2016 (**extended ends Jul 2026** — major lifecycle event in the 2026 calendar), 2014 (past extended; paid ESU; free on Azure VMs), 2012 (past extended; paid ESU; free on Azure VMs).

## VAR positioning

- **Standard wins for most departmental and mid-market workloads.** OLTP up to ~24 cores, ~128 GB buffer pool, 2-node FCI HA or Basic Availability Groups (2 replicas, 1 DB), backup compression, encrypted backups, TDE, Always Encrypted, ledger, [[Microsoft Entra ID|Microsoft Entra]] auth — all in Standard. **The push to [[SQL Server Enterprise|Enterprise]] should be evidence-based, not reflexive.** Customers asking for "Always On" rarely need full Always On AGs; Standard's Basic AGs + 2-node FCI cover most mid-market HA needs. Verify the actual requirement before quoting Enterprise.
- **Lifecycle pressure is the #1 conversation driver in 2026.** SQL Server 2016 extended support ends **July 2026**; 2014 and 2012 are past extended. Customers running 2017 or older face the migrate / upgrade / pay-ESU choice. **Free ESU on Azure VMs through Oct 2026 (2014) and through their respective ESU windows for 2012** is the strongest commercial migration lever — it pairs lifecycle relief with [[Azure Hybrid Benefit]] savings on the Azure compute. Always raise lifecycle on customers running 2017 or older.
- **[[Azure Hybrid Benefit]] for SQL Standard.** Customers with active Software Assurance on Standard can apply licenses to **Azure SQL Database (vCore), Azure SQL Managed Instance, and SQL Server on Azure VMs**. Typical savings: 30-40% off Standard vCore costs. Exchange rate: roughly **1 SQL Standard core ≈ 1 General Purpose vCore** on Azure SQL DB / MI; verify current published exchange rates at quote time. **Always present both PAYG and AHB line items** on Azure SQL quotes for SA-licensed customers — the comparison sells itself.
- **Per-Core vs Server+CAL — run both math options.** Per-Core is the default; Server+CAL is the niche win for small departmental apps with few named users on small-core hosts. Break-even is workload-shaped: a 4-core box with 10-25 named users typically wins on Server+CAL ($989 + 25×$230 = ~$6,739 vs Per-Core $7,890); a 4-core box with 100+ users wins on Per-Core; an 8-core box almost always wins on Per-Core. **Reflexive Per-Core quotes overcharge small-user departmental apps; reflexive Server+CAL quotes leave money on the table at scale.** Ask the user count.
- **What [[SQL Server Enterprise|Enterprise]] gets you (vs Standard).** Push to Enterprise when the customer needs **full Always On Availability Groups** (multi-DB AGs, up to 8 secondaries with 5 sync, distributed AGs, contained AGs, automatic read-write rerouting), **>24 cores per instance**, **>128 GB buffer pool**, **unlimited columnstore segment cache**, **unlimited memory-optimized data per DB**, **Resource Governor**, **online indexing / online schema change**, **partitioned-table parallelism**, **in-memory hybrid buffer pool with direct write**, **memory-optimized TempDB metadata**, **advanced R / Python integration**, **AVX-512**, **hardware acceleration**, or **unlimited virtualization with Software Assurance**. If the customer doesn't need any of those, Standard is the right answer.
- **Standard's Basic Availability Groups are usually enough.** Basic AGs (2 replicas, 1 database per AG) plus 2-node FCI cover most mid-market HA / read-scale needs. Multi-DB AGs, distributed AGs, and >2 replicas are the discriminators that genuinely require Enterprise. **Verify the requirement before committing Enterprise dollars** — "we need HA" doesn't equal "we need Enterprise."
- **Software Assurance attach is near-mandatory on production Standard.** SA unlocks: **AHB**, **License Mobility through SA** (move licenses between data centers within 90 days), **License by vCore**, **failover rights** (free passive secondary for HA without a separate license), **new-version upgrade rights**, and **Step-up SKU** to Enterprise without repurchase. Standard-without-SA leaves real money on the table over a 3-year horizon. **Quote SA on every new Standard purchase** unless the customer has explicit reasons not to.
- **PAYG via [[Azure Arc]] is the modern OPEX path.** Per-core monthly billing — $73 / core / month for SQL Server 2022 Standard on Arc-enrolled hosts. No SA needed. Best for customers running short-term SQL workloads, OPEX-mandate environments, or customers without active Software Assurance. **Doesn't replace perpetual + SA** for long-lived production estates; the math rarely beats perpetual + SA over 3+ years on stable workloads.
- **Linux Standard is real and growing.** SQL Server Standard runs on RHEL, Ubuntu, and SUSE with the same engine, T-SQL, and management tools. Same licensing math (Per-Core or Server+CAL); the **Windows Server CAL is what disappears**. For greenfield Standard deployments on cheaper-OS hosts, Linux SQL is a TCO win. For customers heavily invested in [[Windows Server]] roles or Active Directory-integrated authentication, Windows hosting remains the default.
- **Don't quote Standard for analytics workloads.** Standard's columnar capabilities (columnstore indexes) work, but the 128 GB buffer pool cap and 32 GB columnstore segment cache make it a poor fit for warehousing. **Push analytics to [[Microsoft Fabric]] or Azure Synapse**; keep OLTP on Standard. Use Mirroring or [[Azure Migrate]] to bridge them without ETL.
- **Competitive landscape:**
  - **PostgreSQL (open source / Azure Database for PostgreSQL)** — the dominant open-source competitor. Greenfield app teams increasingly default to Postgres on TCO and ecosystem grounds. Standard wins where the customer has Microsoft-stack expertise, .NET app stacks, BI estates with SSAS / SSRS / Power BI dependencies, or stored-procedure-heavy LOB apps.
  - **MySQL / MariaDB** — smaller competitive overlap; rarely a head-to-head with SQL Standard in enterprise mid-market.
  - **Oracle Database Standard Edition 2** — the direct enterprise competitor. SQL Standard typically wins on TCO and Microsoft-stack integration; Oracle SE2 retains share in legacy enterprise and Oracle-app-bound shops.
  - **AWS RDS for SQL Server / Google Cloud SQL for SQL Server** — managed-PaaS competitors. Loses badly when AHB applies; lead with the AHB cost comparison.
  - **SQL Server Express** — the free, capped sibling. 10 GB DB max, 1 socket / 4 cores, 1.4 GB buffer pool. Suitable for embedded ISV apps and small workloads; outgrows itself fast — Standard is the natural step-up.

## Step-up paths

- ⬆ [[SQL Server Enterprise]] — when the customer needs full Always On Availability Groups (multi-DB, >2 replicas, distributed / contained AGs), >24 cores per instance, >128 GB buffer pool, Resource Governor, online indexing / schema change, in-memory hybrid buffer pool with direct write, memory-optimized TempDB metadata, advanced R / Python parallelism, AVX-512 / hardware acceleration, or unlimited virtualization with SA. With active Software Assurance the move is a Step-up SKU; without SA it's a repurchase at the Enterprise price.

## Compatible add-ons

- 🎫 [[Azure Hybrid Benefit]] — apply on-prem Standard licenses with active Software Assurance to Azure SQL Database (vCore), Managed Instance, and SQL Server on Azure VMs. **Not a separate SKU**; a benefit unlocked by SA. Typical savings: 30-40% off Standard vCore costs on Azure SQL.
- 🎫 Software Assurance — optional on perpetual licenses; enables AHB, License Mobility, License by vCore, free passive failover replica, new-version upgrade rights, and Step-up to Enterprise without repurchase. **Standard practice on production deployments.** (Concept note coming in Batch S8.)
- 🎫 SQL Server User CAL / Device CAL — required only under the Server+CAL model. Per-user or per-device, not interchangeable post-purchase. CALs from a higher SQL version cover lower versions; reverse is not true. Distinct from Windows Server CALs (both required when SQL Server runs on a Windows Server host accessed by users).
- 🎫 [[Microsoft Defender for Cloud]] / Defender for SQL — vulnerability assessment, advanced threat protection, anomalous-access detection. Per-instance / per-DB pricing in the $15-35/month range. The standard SOC attach on production SQL deployments — cheap enough to be the lowest-friction security upsell on every quote.

## Includes (products)

- [[SQL Server]] — the engine itself, including Database Engine, SSAS (Standard tier), SSRS (Standard tier), SSIS (Standard tier), MDS, ML Services (in-database, basic R / Python integration only), Data Quality Services.

## Includes (key features)

- **Database Engine** — full T-SQL, query optimizer, storage engine, in-memory OLTP (capped at 32 GB memory-optimized data per database).
- **Failover Cluster Instances (FCI)** — instance-level HA on shared storage; **2-node maximum** on Standard.
- **Basic Availability Groups** — 2 replicas, 1 database per AG. Read scale-out within those limits.
- **Backup compression and encrypted backups** — both included on Standard.
- **Transparent Data Encryption (TDE)** — at-rest encryption with Microsoft-managed or customer-managed keys (via EKM).
- **Always Encrypted (including secure enclaves)** — column-level encryption with the key never leaving the client.
- **Ledger for SQL Server** — tamper-evident audit trail for compliance scenarios.
- **Microsoft Entra ID authentication** — SQL Server 2022 + Azure Arc enrollment.
- **Dynamic Data Masking, Row-Level Security, Server Audit, Database Audit, Data classification and auditing** — full security feature set.
- **Columnstore indexes** — disk-based + clustered + nonclustered; **batch mode parallelism limited to DOP 2** on Standard.
- **Buffer pool extension** — extend buffer pool to local SSD.
- **Backup and restore to S3-compatible object storage over REST API** — included.
- **Snapshot backup, encryption for backups, accelerated database recovery (ADR)** — included.
- **Microsoft Purview access policies, Azure Synapse Link, Failover servers for DR in Azure, Pay-as-you-go billing via Azure Arc** — Azure-connected feature set.
- **PolyBase, JSON, Query Store, Temporal tables, FileTable, Service Broker, Spatial, Full-text and semantic search, Graph, UTF-8** — programmability surface.
- **Linux + container support** — same engine, same T-SQL, same management tools.

### Standard-only ceilings (vs [[SQL Server Enterprise|Enterprise]])

- **Compute:** lesser of 4 sockets or 24 cores per instance (Enterprise: OS maximum).
- **Buffer pool:** 128 GB per instance (Enterprise: unlimited).
- **Columnstore segment cache:** 32 GB per instance (Enterprise: unlimited).
- **Memory-optimized data per DB:** 32 GB (Enterprise: unlimited).
- **Failover Cluster Instances:** 2 nodes maximum (Enterprise: 16).
- **Availability Groups:** Basic AGs only — 2 replicas, 1 database (Enterprise: full AGs with up to 8 secondaries, 5 sync; distributed AGs, contained AGs).
- **No Resource Governor, no I/O resource governance, no online index rebuild, no online schema change, no partitioned-table parallelism (advanced), no NUMA aware large-page memory, no batch mode adaptive joins, no automatic tuning, no AVX-512, no hardware acceleration, no advanced R / Python integration, no peer-to-peer replication, no Oracle publishing, no mirrored backups, no hot add memory / CPU.**

## Best for

- Roles: [[IT Administrator]], [[Developer]]
- Workload patterns: departmental and mid-market OLTP, .NET LOB apps with stored-procedure-heavy logic, basic BI (SSAS Tabular up to 16 GB on Standard, SSRS), 2-node Failover Cluster Instances, Basic Availability Groups for HA / read-scale, single-database AGs, [[Microsoft Access]] back-end migrations, [[Microsoft Configuration Manager]] site databases, Dynamics on-prem and [[SharePoint Server]] back-ends, embedded ISV deployments above the Express ceiling.
- Customer profiles: SMB / mid-market with Microsoft-stack workloads; departmental apps within enterprise; cost-conscious greenfield SQL on Linux; AHB-eligible Azure SQL migrations where the workload fits within Standard's compute / memory ceilings; customers without HA or with HA needs covered by Basic AGs / 2-node FCI.

## External links

- [SQL Server pricing (Microsoft)](https://www.microsoft.com/en-us/sql-server/sql-server-2022-pricing)
- [Editions and supported features of SQL Server 2022 (Microsoft Learn)](https://learn.microsoft.com/en-us/sql/sql-server/editions-and-components-of-sql-server-2022)
- [Compute capacity limits by edition of SQL Server (Microsoft Learn)](https://learn.microsoft.com/en-us/sql/sql-server/compute-capacity-limits-by-edition-of-sql-server)
- [SQL Server 2022 lifecycle (Microsoft Learn)](https://learn.microsoft.com/en-us/lifecycle/products/sql-server-2022)
- [SQL Server licensing data sheet (Microsoft)](https://www.microsoft.com/licensing/docs/view/SQL-Server)
- [Azure Hybrid Benefit for SQL Server (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/azure-sql/azure-hybrid-benefit)
- [SQL Server enabled by Azure Arc (Microsoft Learn)](https://learn.microsoft.com/en-us/sql/sql-server/azure-arc/overview)
