---
type: product
suite: Azure
category: data
status: subsumed-by-fabric
pillars: [Azure]
deployment-model: [cloud]
aliases: [Synapse, Azure Synapse, Synapse Analytics, SQL DW, Azure SQL Data Warehouse]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Microsoft Fabric]]"
  - "[[Azure Data Lake Storage]]"
  - "[[Azure SQL]]"
  - "[[Azure Cosmos DB]]"
  - "[[Azure Reservations]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Microsoft Purview Data Governance]]"
  - "[[Azure Monitor]]"
  - "[[Microsoft Entra ID]]"
  - "[[Azure Migrate]]"
tags: [product, azure, data, analytics, subsumed-by-fabric]
url: https://learn.microsoft.com/en-us/azure/synapse-analytics/
---

# Azure Synapse Analytics

> ⚠️ **Synapse is subsumed by [[Microsoft Fabric]].** Synapse's core workloads — **Data Engineering (Spark)**, **Data Warehouse (T-SQL MPP)**, **Data Integration (pipelines)**, and **Real-Time Analytics** — are Fabric workloads now, unified under a single capacity-based pricing model with OneLake as the storage layer. **New analytics deployments should default to Fabric, not Synapse.** Synapse continues to operate for existing customers; Microsoft has not announced an end-of-service date, but net-new Synapse workspaces are actively discouraged by Microsoft field. The VAR play on Synapse is **migration to Fabric**, not greenfield deployment.

## What it is

Azure Synapse Analytics is Microsoft's **prior-generation unified analytics service** (GA 2020, succeeding Azure SQL Data Warehouse). A Synapse workspace bundles four analytics surfaces that the customer could stand up and pay for independently before 2020, and which are now **unified again under [[Microsoft Fabric]]** with a different pricing model and a single-pane admin surface.

### The four Synapse workloads (and their Fabric successors)

- **Dedicated SQL pools** *(formerly SQL DW)* — T-SQL MPP warehouse, scale-out columnstore, billed in **DWU** (Data Warehouse Units). The classic "data warehouse in Azure" SKU. **Fabric successor: Data Warehouse workload** (T-SQL surface on top of OneLake, capacity-unit billed).
- **Serverless SQL pool** — on-demand T-SQL queries over files in [[Azure Data Lake Storage]] / other sources. No compute provisioning; billed per TB scanned. **Fabric successor: SQL Analytics Endpoint on Lakehouse** (auto-provisioned read-only T-SQL endpoint over OneLake tables).
- **Apache Spark pools** — Synapse-managed Spark clusters. Billed per vCore × hours. **Fabric successor: Data Engineering workload** (Spark inside Fabric, capacity-unit billed).
- **Synapse Pipelines** — Azure Data Factory, embedded in the Synapse workspace. Same engine as standalone Azure Data Factory. **Fabric successor: Data Factory workload** (same ADF engine + new Dataflow Gen2 experience, capacity-unit billed).
- **Synapse Data Explorer pools** *(KQL)* — Kusto-engine analytics for log / telemetry / time-series. **Fabric successor: Eventhouse** in Real-Time Intelligence; migration tooling is in preview as of April 2026.

### Synapse Link (subsumed)

**Synapse Link** — real-time replication from [[Azure Cosmos DB]], [[Azure SQL]], Dataverse, and SQL Server into Synapse's analytical store for no-ETL analytics. **Superseded by [[Microsoft Fabric]] Mirroring**, which targets OneLake instead of Synapse and covers the same source systems with a simpler configuration model.

### What Synapse still does that Fabric doesn't (narrow and shrinking)

- **Dedicated SQL pool DWU SKU granularity** — some Synapse customers have specific DWU-sized reservations Fabric's F-SKU capacity model doesn't map cleanly to. Migration usually converts DWU sizing to F-SKU capacity planning.
- **Cold-storage scan-heavy workloads on serverless SQL** — serverless SQL pool's per-TB-scanned billing suits some workloads where Fabric's capacity-based billing would over-provision.
- **Customer-managed virtual network + managed private endpoints with specific configurations** — edge cases that Fabric's evolving networking story hasn't fully covered yet. Verify current Fabric networking feature state before ruling out migration on networking grounds.
- **Existing data-engineering code targeted at Synapse-specific APIs** — migration to Fabric is near-lift-and-shift for most Synapse Spark + Pipelines code, but pockets of Synapse-specific syntax / connectors require testing.

For the overwhelming majority of workloads, Fabric is the correct successor.

## Pricing model

**Per-workload pricing**, very different from Fabric's single-capacity model:

- **Dedicated SQL pool** — per **DWU** (Data Warehouse Unit) × hours. Pause-able when not in use to save compute cost (storage continues to bill).
- **Serverless SQL pool** — per TB scanned. No provisioning, no pause/resume — only bills for queries.
- **Apache Spark pool** — per vCore × hours (billed while the pool is allocated; auto-terminate after inactivity timeout).
- **Pipelines** — same as Azure Data Factory: per-activity-run + per-hour integration runtime.
- **Storage** — data typically lives in [[Azure Data Lake Storage]] Gen2 (OneLake's predecessor); billed separately.

### Commercial levers (legacy)

- **[[Azure Reservations]] for Synapse dedicated SQL pool** — 1-year or 3-year DWU commitments; ~37-65% off PAYG. Primary lever on steady-state warehouse workloads.
- **Pause dedicated SQL pool during off-hours** — common cost-reduction pattern; reduces compute bill to zero during scheduled pause windows (storage continues).
- **Serverless SQL for ad-hoc / exploratory queries** — no provisioning overhead; best for data-exploration patterns where a dedicated pool would sit underutilized.

**For Fabric successor pricing, see [[Microsoft Fabric]].** Fabric's F-SKU capacity model + Reservations replace the per-workload pricing above; the migration re-tools the cost conversation around capacity planning instead of per-workload sizing.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure Synapse Analytics** (this note) | Prior-generation unified analytics service | [[Microsoft Fabric]] | Fabric is the successor. Synapse operates for existing customers; new deployments default to Fabric. All four Synapse workloads have Fabric equivalents. |
| **[[Microsoft Fabric]]** | Current-generation unified analytics on OneLake + F-SKU capacities | Synapse | Fabric re-unified Synapse's workloads under a single capacity billing model, added Power BI + Real-Time Intelligence + Fabric Databases, and made OneLake the default storage layer. Feature overlap is ~95%; Fabric carries active feature investment. |
| **Azure Data Factory (standalone)** | Standalone data-integration service (same engine as Synapse Pipelines) | Synapse Pipelines | ADF and Synapse Pipelines run the same engine. Standalone ADF remains supported and evolves alongside Fabric Data Factory; Synapse Pipelines is the embedded variant. Fabric's Data Factory workload is the go-forward equivalent of both. *ADF wikilink resolves as stub pending a dedicated note.* |
| **[[Azure SQL]] dedicated MPP / Azure SQL Hyperscale** | OLTP SQL Server (not analytics MPP) | Synapse dedicated SQL pool | Azure SQL is transactional / OLTP. Synapse dedicated SQL pool (and Fabric Data Warehouse) is analytical / MPP. Different workload class; don't cross-quote. |
| **Azure Databricks** | Managed Databricks on Azure — first-party Azure integration, Databricks-native product | Synapse Spark | Databricks runs actual Databricks (Delta Lake, Unity Catalog, photon engine). Synapse Spark was Microsoft's Azure-native Spark; Fabric Data Engineering supersedes it. Databricks remains the primary "Spark specialist vendor" alternative on Azure. *Databricks on Azure not in current ROADMAP scope.* |
| **Snowflake** | Cloud-native data warehouse (AWS / Azure / GCP) | Synapse dedicated SQL pool | Snowflake is the dominant cloud-DW specialist. Cross-cloud presence; strong developer experience; per-credit consumption billing. Primary cloud-warehouse competitor Fabric / Synapse face. |
| **[[Microsoft Fabric]] OneLake** | Logical data lake unifying all Fabric workloads | Synapse + [[Azure Data Lake Storage]] | OneLake is Fabric-native storage abstraction; all Fabric workloads read/write OneLake by default. ADLS Gen2 underpins OneLake physically. Synapse's data typically lives in ADLS directly (not OneLake). |

**Rule of thumb:** For new analytics workloads, don't touch Synapse — go directly to [[Microsoft Fabric]]. For existing Synapse customers, plan the Fabric migration; for reporting and POC work, use Fabric.

## Where it surfaces

- **Azure portal** → Azure Synapse Analytics. *GA.*
- **Synapse Studio** — dedicated workspace IDE for notebooks, pipelines, SQL editors. *GA; superseded by Fabric portal for new work.*
- **Azure CLI** — `az synapse` command family. *GA.*
- **Bicep / ARM / Terraform** — `Microsoft.Synapse/*` resource provider. *GA.*
- **SQL Server Management Studio / Azure Data Studio** — connect to dedicated + serverless SQL pools. *GA.*
- **[[Microsoft Purview Data Governance]]** — catalog Synapse databases + pipelines for lineage. *GA.*
- **[[Microsoft Defender for Cloud]]** — Defender for SQL coverage extends to Synapse dedicated SQL pools. *GA.*
- **[[Azure Monitor]]** — metrics, query logs, diagnostic logs. *GA.*

## Recommended companions

- **[[Microsoft Fabric]] Mirroring for new analytics sources** — don't extend Synapse Link further; steer new real-time replication to Fabric Mirroring.
- **[[Microsoft Purview Data Governance]]** — catalog existing Synapse workspace objects as part of migration planning.
- **[[Microsoft Entra ID]] authentication** — replace SQL logins on dedicated + serverless SQL pools.
- **[[Microsoft Defender for Cloud]] Defender for SQL** — production dedicated SQL pools should have Defender enabled.
- **[[Azure Data Lake Storage]]** — the primary storage layer under Synapse (and underneath OneLake's physical implementation).
- **[[Azure Reservations]]** — DWU Reservations on steady-state dedicated SQL pool workloads (legacy lever; Fabric F-SKU Reservations are the go-forward equivalent).
- **[[Azure Migrate]] + Fabric migration tooling** — the Synapse-to-Fabric migration assessment + execution path.

## VAR positioning

- **The primary Synapse conversation is migration to Fabric, not greenfield deployment.** Any customer asking "should I stand up a Synapse workspace" should be redirected to Fabric. Microsoft's field teams and product marketing have been consistent on this since Fabric GA in 2023; by 2026 the position is firm. Greenfield Synapse deployments create future migration debt without clear benefit.
- **Migration to Fabric is the active services opportunity.** Synapse customers fall into three groups: **(1) Small / single-workload users** — often a dedicated SQL pool running a reporting warehouse. Migration is typically a 30-60 day project with well-documented tooling. **(2) Mid-size multi-workload users** — SQL pool + Spark pool + pipelines + Synapse Link replication. Migration is a 3-6 month project with staged cutover. **(3) Large complex estates** — dedicated SQL pool at 10,000+ DWU + multiple Spark pools + extensive pipeline dependencies + Synapse Link topology. Migration is a 6-12 month project requiring architectural planning. **All three are active VAR services deals** — pair with Microsoft's FastTrack-for-Fabric programs where available.
- **The cost conversation changes with Fabric.** Synapse bills per-workload (DWU × hours for SQL pool, vCore × hours for Spark, per-TB-scanned for serverless SQL). Fabric bills per-capacity (F-SKU × hours) with all workloads sharing the capacity. **For customers with multiple underutilized Synapse workloads, Fabric's shared capacity is usually cheaper** — they were paying for per-workload provisioning overhead. For customers with one workload that dominated a large dedicated SQL pool, the math is less obvious and requires capacity modeling. **Don't promise Fabric will be cheaper without running the math per-workload.**
- **Synapse Link → Fabric Mirroring is a clean migration.** Customers running Synapse Link for Cosmos / SQL / Dataverse can switch to Fabric Mirroring with lower operational overhead and a simpler cost model (included in capacity, not per-replicated-row). Frame the migration as an **improvement**, not a rework — Fabric Mirroring is genuinely better than Synapse Link.
- **Reservations on Synapse DWU remain valuable for customers not migrating immediately.** For Synapse estates that won't migrate for 12+ months, a 1-year DWU Reservation on dedicated SQL pool capacity still saves ~37% vs PAYG. Don't let migration planning block obvious optimization on the current estate. When the migration executes, convert to Fabric F-SKU Reservations.
- **Pause-when-idle is an underused cost lever on dedicated SQL pool.** Dedicated SQL pool supports paused state where compute billing stops (storage continues). For customers with batch-only warehouse workloads (nightly loads, morning reports), scheduled pause during idle hours can cut compute cost by 50-70%. Quick-win optimization on existing Synapse estates ahead of migration.
- **Data residency / sovereignty mirrors other data services.** Region selection drives residency; customer-managed keys in Key Vault for at-rest encryption. For strict sovereign workloads, Microsoft Cloud for Sovereignty — verify Fabric region eligibility if a migration is in-plan.
- **Defender for SQL applies to Synapse dedicated SQL pool.** Same product as on [[Azure SQL]]; same services attach pattern. Usually already enabled on Synapse workspaces; verify coverage on any audit.
- **Competitive landscape (legacy; Fabric is the forward-looking position):**
  - **Snowflake** — the dominant cloud-warehouse specialist. Historical Synapse losses to Snowflake centered on developer experience, cross-cloud portability, and per-query performance. Fabric has closed much of the gap; net-new competitive deals should position Fabric, not Synapse.
  - **Databricks** — the Spark specialist. Customers who chose Databricks over Synapse Spark did so for Delta Lake + Unity Catalog + Photon engine maturity. Fabric's Data Engineering workload is more competitive with Databricks than Synapse Spark was.
  - **AWS Redshift / Google BigQuery** — cross-cloud warehouse options. Rarely primary competitors in Microsoft-shop Azure-committed accounts.
  - **Teradata / Netezza / Vertica / legacy on-prem warehouses** — migration sources rather than active competitors. Fabric and Synapse both serve as landing-pads for on-prem warehouse migrations.
- **Positioning vs those competitors:** For new competitive-deal positioning, **use [[Microsoft Fabric]] arguments**, not Synapse arguments. Fabric's OneLake data-sharing, unified capacity model, Power BI bundling, and cross-workload integration are the active competitive story. Synapse's historical competitive weakness (fragmented workload billing, separate storage + compute management, split admin surfaces) is what Fabric fixes.
- **Don't quote new Synapse workspaces.** If a customer insists on Synapse for a specific reason (existing-team familiarity, specific feature gap in Fabric), document the reason and revisit at the next analytics-refresh cycle. **Every month of new Synapse investment is a month of future migration work.**

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Microsoft Fabric]] — the successor; Synapse's workloads are now Fabric workloads
- [[Azure Data Lake Storage]] — primary storage layer under Synapse (and under OneLake physically)
- [[Azure SQL]] — OLTP sibling (different workload class; often the upstream OLTP for Synapse analytics)
- [[Azure Cosmos DB]] — Synapse Link source; Fabric Mirroring is the successor replication path
- [[Azure Reservations]] — DWU Reservations (legacy) / Fabric F-SKU Reservations (forward-looking)
- [[Microsoft Defender for Cloud]] — Defender for SQL coverage
- [[Microsoft Purview Data Governance]] — Unified Catalog coverage
- [[Azure Monitor]] — metrics, query logs
- [[Microsoft Entra ID]] — authentication on SQL pools
- [[Azure Migrate]] — migration assessment; pair with Fabric migration tooling

## External links

- [Azure Synapse Analytics documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/synapse-analytics/)
- [Synapse to Fabric migration guidance](https://learn.microsoft.com/en-us/fabric/data-warehouse/migration-synapse-dedicated-sql-pool)
- [Synapse dedicated SQL pool pricing](https://azure.microsoft.com/en-us/pricing/details/synapse-analytics/)
- [Microsoft Fabric (successor)](https://learn.microsoft.com/en-us/fabric/)
