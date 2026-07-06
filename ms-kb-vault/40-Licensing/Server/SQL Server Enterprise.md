---
type: license
suite: Server
sku-family: SQL Server
price-usd: 15123.00
billing: per-2-core-pack
seat-cap: 4-core minimum per processor or per VM
aliases: [SQL Server 2025 Enterprise, SQL Server 2022 Enterprise, SQL Server 2019 Enterprise, SQL Enterprise, MSSQL Enterprise]
includes-products:
  - "[[SQL Server]]"
compatible-addons:
  - "[[Azure Hybrid Benefit]]"
  - "[[Microsoft Defender for Cloud]]"
step-up:
  - "[[Azure SQL]]"
best-for-roles:
  - "[[IT Administrator]]"
  - "[[Developer]]"
tags: [license, server, on-prem, sql-server, database]
url: https://www.microsoft.com/en-us/sql-server/sql-server-2022-pricing
---

# SQL Server Enterprise

> The Enterprise edition of [[SQL Server]] — for mission-critical OLTP, demanding BI, and HA at scale. **Per-Core licensing only** (Server+CAL retired for Enterprise after SQL 2012; existing Enterprise CAL agreements cap at 20 cores per instance and accept no new customers). 2-core packs at ~$15,123 MSRP — roughly **3.8× the [[SQL Server Standard|Standard]] price per core**. Removes Standard's 24-core / 128 GB ceilings, unlocks **full Always On Availability Groups** (up to 8 secondaries, 5 sync; distributed AGs, contained AGs), Resource Governor, online indexing, partitioned-table parallelism, in-memory hybrid buffer pool with direct write, advanced R / Python, AVX-512, and hardware acceleration. Software Assurance attach unlocks **unlimited virtualization** — license all physical cores on a host and run unlimited SQL VMs on it — plus [[Azure Hybrid Benefit]] mobility into the full [[Azure SQL]] family.

**Price:** $15,123 USD MSRP per 2-core pack — Open NL ERP reference; actual pricing varies by program (EA, MCA-E, CSP, Open Value, SPLA).
**Per-core math:** ~$7,562 list per core × 4-core minimum per processor or per VM = $30,246 floor per host or per licensed VM. Add 2-core packs above 4 cores. **License the higher of physical cores on the host (per-host model) or vCores on the VM (per-VM model)** — customers pick the cheaper model at quote time.
**No Server + CAL on Enterprise.** Enterprise was Per-Core-or-Server+CAL through SQL 2012; **Server+CAL retired for Enterprise after that release**. Existing Enterprise CAL agreements under SA can renew at 20-cores-per-instance cap; **no new Enterprise CAL agreements are sold**. Renewal customers should evaluate the Per-Core economics — at any reasonable core count, Per-Core wins.
**PAYG via [[Azure Arc]]:** **$274 / core / month** for SQL Server Enterprise on Arc-enrolled hosts (April 2026 list). No Software Assurance needed; check the Azure pricing calculator for current rates and reservation tiers.
**Channels:** CSP/NCE, MPSA, EA (+EAS, SCE), MCA-E, OVOVS, SPLA (hosters), Web Direct (PAYG via [[Azure Arc]] only). Per Product Terms April 2026 — Windows Server / SQL Server Subscription Product Terms were consolidated April 1, 2026 to grant subscription customers AHB rights equivalent to SA-covered perpetual customers.
**Editions of SQL Server Enterprise in support:** **2025 (current LTSC, GA Nov 2025)**, 2022 (LTSC, mainstream support through Jan 2028), 2019 (extended support through Jan 2030, security-only), 2017 (extended through Oct 2027), 2016 (**extended ends Jul 2026** — major lifecycle event in the 2026 calendar), 2014 (past extended; paid ESU; free on Azure VMs), 2012 (past extended; paid ESU; free on Azure VMs).

## VAR positioning

- **Enterprise wins on workload requirements, not host density.** Push to Enterprise when the customer needs **full Always On Availability Groups** (multi-DB AGs, up to 8 secondaries with 5 synchronous, distributed AGs across clusters / regions, contained AGs, automatic read-write rerouting), **>24 cores per instance**, **>128 GB buffer pool**, **unlimited columnstore segment cache or memory-optimized data per DB**, **Resource Governor**, **online index rebuild / online schema change**, **partitioned-table parallelism (advanced)**, **in-memory hybrid buffer pool with direct write**, **memory-optimized TempDB metadata**, **advanced R / Python integration with full parallelism**, **AVX-512**, **hardware-acceleration features**, **batch mode adaptive joins**, **automatic tuning**, or **unlimited virtualization with Software Assurance**. **If the customer doesn't need any of those, [[SQL Server Standard|Standard]] is the right answer.** The "we need Enterprise for HA" reflex is the most common over-quote — Standard's Basic AGs + 2-node FCI cover most mid-market HA needs.
- **Enterprise + SA's unlimited virtualization is the densely-virtualized SQL play.** With active Software Assurance, license all physical cores on a host with Enterprise and run **unlimited SQL VMs** on that host. For VMware-conversion projects, Hyper-V consolidation projects, and any customer running >4-5 SQL VMs per host, **Enterprise + SA + unlimited virtualization + [[Windows Server Datacenter]] is the canonical dense-SQL stack**. Pair with [[Azure Local]] when the customer wants Microsoft-operated HCI, or with bare [[Windows Server Datacenter]] when they want to self-operate.
- **[[Azure Hybrid Benefit]] for SQL Enterprise is the largest cost lever in Azure SQL.** Customers with active Software Assurance on Enterprise can apply licenses to **Azure SQL Database (vCore — including Business Critical and Hyperscale tiers), Azure SQL Managed Instance, and SQL Server on Azure VMs**. Typical savings: **50-55% off Enterprise vCore costs**. Exchange rate: **1 SQL Enterprise core ≈ 1 Business Critical vCore or ≈ 4 General Purpose vCores** on Azure SQL DB / MI; verify current published exchange rates at quote time. **Always present both PAYG and AHB line items** on Azure SQL quotes for SA-licensed customers — the comparison sells itself. AWS RDS for SQL Server has no equivalent BYOL path at parity; AHB is the sharpest competitive edge Azure has on Enterprise SQL workloads.
- **Lifecycle pressure applies equally on both editions.** SQL Server 2016 extended support ends **July 2026**; 2014 and 2012 are past extended. Enterprise customers running 2017 or older face the same migrate / upgrade / pay-ESU choice as Standard customers. The Azure-VM-with-AHB-and-free-ESU path is consistently the most commercially attractive option — it pairs lifecycle relief with deep AHB savings on the Azure compute. **Always raise lifecycle on Enterprise customers running 2017 or older.**
- **Software Assurance attach is mandatory in practice on Enterprise.** SA unlocks: **AHB**, **License Mobility through SA**, **License by vCore**, **unlimited virtualization** (the Enterprise headline entitlement), **failover rights** (free passive secondary for HA without a separate license), **new-version upgrade rights**, and **Step-up SKU rights**. **Enterprise-without-SA leaves the entire unlimited-virtualization story on the table** — the single largest Enterprise-vs-Standard-on-density value prop. Quote SA on every new Enterprise purchase. The customer who buys Enterprise without SA is paying Enterprise prices for Standard-shaped entitlements.
- **PAYG via [[Azure Arc]] for Enterprise is real but uncommon.** Per-core monthly billing — $274 / core / month on Arc-enrolled SQL Server 2022 Enterprise. The math rarely beats perpetual + SA on long-lived production estates given Enterprise's per-core list. Best fit: short-term densely-virtualized workloads, OPEX-mandate customers, or customers without active SA who need temporary Enterprise capacity. **For permanent Enterprise estates, perpetual + SA is the dominant pattern.**
- **Don't quote Enterprise reflexively.** A 200-user mid-market customer running a single-database OLTP app on a 4-core host has no business on Enterprise — the per-core delta vs Standard ($7,562 vs $1,972 list) doesn't pay back without one of the Enterprise-only entitlements. **Reflexive Enterprise quotes burn customer budget.** Reserve Enterprise for customers who genuinely need full Always On AGs, hit Standard's 24-core / 128 GB ceilings, run densely-virtualized SQL fleets, or depend on one of the Enterprise-only features.
- **The Enterprise-vs-Datacenter-on-Azure-VM stack.** When customer is running multiple Enterprise SQL VMs on a single Azure VM host, **Enterprise + SA + unlimited virtualization + [[Windows Server Datacenter]] + AHB applied through both Windows Server Datacenter AND SQL Enterprise** is the cheapest-per-VM stack. Each entitlement compounds: Datacenter unlimited-virtualization on the OS layer + Enterprise unlimited-virtualization on the SQL layer + AHB-discounted Azure compute. **Always model the full stack** on dense SQL-on-Azure-VM quotes — the savings vs naive PAYG can exceed 70%.
- **Enterprise vs [[Azure SQL|Azure SQL Managed Instance Business Critical]] is the modernization decision.** Many Enterprise-on-Azure-VM workloads should evaluate MI Business Critical instead — Microsoft-managed HA, automated backups, less ops burden, vCore-based licensing aligns with AHB more cleanly. The push: **lift-and-shift to SQL on Azure VMs first (with AHB applied), evaluate MI within 6-18 months**. Quoting Enterprise on Azure VMs without a PaaS-evaluation services line item leaves the customer in IaaS forever — the margin is in the migration project.
- **Defender for SQL is the production security attach.** SQL injection detection, anomalous-access alerts, vulnerability assessment — same per-instance / per-DB pricing as on Standard ($15-35/month range). **Cheap relative to Enterprise license cost; the lowest-friction security upsell on every Enterprise quote.** Customers running Enterprise without Defender for SQL are typically running below their compliance bar.
- **Competitive landscape:**
  - **Oracle Database Enterprise Edition** — the long-standing enterprise RDBMS competitor. SQL Enterprise typically wins on TCO (license + support), Microsoft-stack integration, BI estate (SSAS / SSRS / Power BI), and AHB economics on Azure. Oracle EE retains share in legacy enterprise (financial services, telco, government), Oracle-app-bound shops (E-Business Suite, PeopleSoft, JDE on Oracle DB), and customers with Oracle ACE / Exadata commitments. SSMA for Oracle is the standard cross-engine tooling.
  - **PostgreSQL (Aurora-compatible / Azure Database for PostgreSQL Flexible Server)** — the dominant open-source competitor. Greenfield greenfield app teams increasingly default to Postgres; SQL Enterprise wins on .NET stacks, BI estates, and Microsoft-shop customers with stored-procedure-heavy LOB apps that don't trivially port.
  - **AWS RDS for SQL Server / AWS Aurora** — managed-PaaS competitors. RDS for SQL Server loses badly when AHB applies; Aurora is a re-platforming target (MySQL / Postgres-flavored, not SQL Server compatible). Lead with the AHB delta on RDS comparisons; Aurora is a different conversation entirely.
  - **Google Cloud SQL for SQL Server / Google Spanner** — narrower SQL-Server-shop presence; rarely cross-quoted in Microsoft-channel deals.
  - **[[SQL Server Standard|SQL Server Standard]]** — the cheaper sibling. Verify the workload requirements before committing to Enterprise — the reflexive Enterprise quote on standard-shaped HA needs is the most common over-quote.

## Step-up paths

- ⬆ [[Azure SQL]] — the modernization destination family. **SQL Server on Azure VMs** with AHB applied is the lift-and-shift target; **Azure SQL Managed Instance Business Critical** is the near-100%-compatibility PaaS step-up; **Azure SQL Database Hyperscale** is the storage-scale answer for very large databases (up to 128 TB per DB). **Azure SQL Database Hyperscale + AHB on Enterprise** is the Microsoft answer to AWS Aurora when the customer can't re-platform off SQL Server.

## Compatible add-ons

- 🎫 [[Azure Hybrid Benefit]] — apply on-prem Enterprise licenses with active Software Assurance to Azure SQL Database (vCore, including Business Critical + Hyperscale), Managed Instance (including Business Critical), and SQL Server on Azure VMs. **The largest single cost lever on Azure SQL Enterprise deals**; not a separate SKU — a benefit unlocked by SA. Typical savings: 50-55% off Enterprise vCore costs on Azure SQL.
- 🎫 Software Assurance — **mandatory in practice on production Enterprise**. Unlocks AHB, License Mobility, License by vCore, **unlimited virtualization** (the headline Enterprise entitlement), free passive failover replica, new-version upgrade rights, Step-up SKU rights, and "Enterprise without SA leaves Enterprise's value prop on the table." (Concept note coming in Batch S8.)
- 🎫 [[Microsoft Defender for Cloud]] / Defender for SQL — vulnerability assessment, advanced threat protection, anomalous-access detection. Per-instance / per-DB pricing in the $15-35/month range. The standard SOC attach on production Enterprise SQL deployments — cheap relative to Enterprise license cost.

## Includes (products)

- [[SQL Server]] — the engine itself, including Database Engine, SSAS (full Enterprise tier — multidimensional + tabular without scale caps), SSRS (full Enterprise tier), SSIS (full Enterprise tier), MDS, ML Services (in-database, advanced R / Python with full parallelism), Data Quality Services.

## Includes (key features)

Everything in [[SQL Server Standard|Standard]], plus the Enterprise-only set:

- **Unlimited virtualization with Software Assurance** — license all physical cores on a host and run unlimited SQL VMs on that host. The headline Enterprise + SA entitlement.
- **Always On Availability Groups (full)** — up to **8 secondaries, 5 synchronous**; **multi-database AGs**; **distributed AGs** across clusters or regions; **contained AGs**; **automatic read-write connection rerouting**.
- **Failover Cluster Instances at scale** — up to **16 nodes** (Standard caps at 2).
- **Resource Governor** — CPU, memory, IO governance for multi-tenant or mixed-workload instances.
- **I/O resource governance, NUMA-aware large-page memory and buffer array allocation** — datacenter-class memory and IO management.
- **Online operations** — online index create, online index rebuild, **resumable online index rebuilds**, **resumable online ADD CONSTRAINT**, online schema change, online page and file restore, mirrored backups, hot add memory and CPU.
- **Advanced query processing** — automatic tuning, batch mode on row store, batch mode adaptive joins, batch mode memory grant feedback, cardinality estimate feedback, degree-of-parallelism feedback, memory grant feedback persistence, parallel query processing on partitioned tables, fast recovery.
- **In-memory database (advanced)** — hybrid buffer pool **with direct write**, memory-optimized TempDB metadata. Standard gets hybrid buffer pool but not the direct-write or TempDB-metadata variants.
- **Unlimited memory ceilings** — buffer pool, columnstore segment cache, memory-optimized data per DB all uncapped (vs Standard's 128 GB / 32 GB / 32 GB).
- **OS-maximum compute** — no socket / core cap (Standard caps at lesser of 4 sockets or 24 cores).
- **Advanced R / Python integration** — full parallelism across cores; Machine Learning Server standalone.
- **Hardware acceleration** — AVX-512 support (with trace flag 15097), integrated acceleration and offloading (hardware + software).
- **Advanced data warehouse features** — star join query optimizations, parallel query processing on partitioned tables, global batch aggregation.
- **Advanced replication** — peer-to-peer transactional replication (incl. last-write-wins), Oracle publishing, transactional replication updatable subscriptions.
- **Distributed partitioned views, parallel index maintenance, parallel consistency check, SQL Server Utility Control Point.**
- **Online nonclustered columnstore index rebuild** — Standard caps batch-mode parallelism at DOP 2.
- **Query Store on secondary replicas** — Enterprise only.
- **Datacenter-class HA / DR** — distributed availability groups, failover servers for DR in Azure, encrypted backup, mirrored backups.

## Best for

- Roles: [[IT Administrator]], [[Developer]]
- Workload patterns: mission-critical OLTP at scale (>24 cores or >128 GB buffer pool); enterprise data-warehouse and analytics workloads on SQL Server (large columnstore, partitioned tables, batch mode adaptive joins); enterprise BI estates (SSAS Tabular >16 GB, complex SSRS, full SSIS); **multi-database Always On AGs**, **distributed AGs** across regions for DR; **densely-virtualized SQL fleets** using Enterprise + SA unlimited virtualization on [[Windows Server Datacenter]] / [[Azure Local]] hosts; **migration to [[Azure SQL]] Business Critical or Hyperscale** with AHB applied; mixed-workload instances using Resource Governor; in-memory OLTP workloads above Standard's 32 GB cap.
- Customer profiles: enterprise datacenters with HA / DR mandates; financial services, healthcare, government, telco, and other regulated industries with availability SLAs; VMware / Hyper-V consolidation programs targeting dense SQL hosts; customers building [[Azure SQL]] Hyperscale / MI Business Critical with AHB-eligible Enterprise licenses; SI / VAR-led modernization deals where the migration project margin matters more than the IaaS subscription.

## External links

- [SQL Server pricing (Microsoft)](https://www.microsoft.com/en-us/sql-server/sql-server-2022-pricing)
- [Editions and supported features of SQL Server 2022 (Microsoft Learn)](https://learn.microsoft.com/en-us/sql/sql-server/editions-and-components-of-sql-server-2022)
- [Compute capacity limits by edition of SQL Server (Microsoft Learn)](https://learn.microsoft.com/en-us/sql/sql-server/compute-capacity-limits-by-edition-of-sql-server)
- [SQL Server 2022 lifecycle (Microsoft Learn)](https://learn.microsoft.com/en-us/lifecycle/products/sql-server-2022)
- [SQL Server licensing data sheet (Microsoft)](https://www.microsoft.com/licensing/docs/view/SQL-Server)
- [Azure Hybrid Benefit for SQL Server (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/azure-sql/azure-hybrid-benefit)
- [Always On Availability Groups (Microsoft Learn)](https://learn.microsoft.com/en-us/sql/database-engine/availability-groups/windows/always-on-availability-groups-sql-server)
- [SQL Server enabled by Azure Arc (Microsoft Learn)](https://learn.microsoft.com/en-us/sql/sql-server/azure-arc/overview)
