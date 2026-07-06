---
type: product
suite: Azure
category: data
pillars: [Azure]
deployment-model: [cloud]
aliases: [Azure PostgreSQL, Azure Postgres, Flexible Server, Cosmos DB for PostgreSQL, Citus]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure Reservations]]"
  - "[[Azure SQL]]"
  - "[[Azure Cosmos DB]]"
  - "[[Microsoft Fabric]]"
  - "[[Azure OpenAI Service]]"
  - "[[Azure AI Search]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Microsoft Purview Data Loss Prevention]]"
  - "[[Microsoft Purview Data Governance]]"
  - "[[Azure Monitor]]"
  - "[[Microsoft Entra ID]]"
  - "[[Azure Virtual Network]]"
  - "[[Azure Migrate]]"
tags: [product, azure, database, postgres, data]
url: https://learn.microsoft.com/en-us/azure/postgresql/
---

# Azure Database for PostgreSQL

> **Microsoft's managed PostgreSQL.** Two shipping deployment options today: **Flexible Server** — the modern default, a single-node managed Postgres (primary + optional read replicas, zone-redundant HA, burstable/GP/memory-optimized vCore tiers) — and **Cosmos DB for PostgreSQL** — the distributed / scale-out flavor built on the **Citus** extension, a different product family with a different pricing model despite the Cosmos branding. (The older **Single Server** deployment option is retired for new customers; existing Single Server instances are on a migration path to Flexible Server.) Priced per-vCore-hour + storage + backup — no Hybrid Benefit (Postgres is open-source, no license surcharge to discount). Competitive set: AWS RDS for PostgreSQL, Aurora PostgreSQL, Google Cloud SQL for PostgreSQL, AlloyDB, Supabase, Neon, Crunchy Bridge.

## What it is

Azure Database for PostgreSQL delivers **open-source PostgreSQL as a managed service** — the actual upstream PG engine (not a fork, not wire-compatible-but-different), with Microsoft managing OS, patching, HA, and backups. Differences from AWS RDS or GCP Cloud SQL are operational integrations and pricing, not engine semantics.

### Flexible Server (default)

**Single-node managed Postgres with optional read replicas and zone-redundant HA.** The baseline offering for almost every Postgres workload.

- **Compute tiers:**
  - **Burstable** (B-series) — low-cost baseline, accumulates CPU credits when idle. Dev / test / low-traffic LOB apps.
  - **General Purpose** (D-series) — balanced CPU:memory; most production workloads.
  - **Memory-Optimized** (E-series) — high memory-to-vCPU ratio for large working sets, in-memory caches, analytics-adjacent Postgres.
- **High availability:**
  - **No HA** — single primary, 7-35 day backup restore. Dev/test default.
  - **Same-zone HA** — standby in the same Availability Zone; 99.95% SLA.
  - **Zone-redundant HA** — standby in a different zone; 99.99% SLA. The production default in AZ-enabled regions.
- **Read replicas** — up to 5 read replicas (cross-region supported). Asynchronous; used for read scale-out and cross-region DR.
- **Major version in-place upgrades** — upgrade PG major versions (e.g., 15 → 16) without stopping the instance. *GA today.*
- **Storage auto-grow** — disk grows automatically when storage runs low; avoids storage-full incidents.
- **PgBouncer built in** — connection pooling managed by the service, not the customer.

### Cosmos DB for PostgreSQL (Citus — distributed flavor)

Despite the Cosmos branding, this is **PostgreSQL + Citus extension** for horizontally distributing data across worker nodes. Use when a single-node Postgres outgrows vertical-scaling headroom (very large datasets, high write throughput, time-series / multi-tenant-SaaS sharding patterns). **Priced per-node-vCore**, not RU/s — operationally closer to Flexible Server than to Cosmos DB proper.

Positioning:
- **Start with Flexible Server.** Most workloads fit on a single large GP or Memory-Optimized node with read replicas.
- **Move to Cosmos DB for PostgreSQL (Citus)** when data volume or write throughput exceeds single-node limits, *and* the data model fits a distribution key (tenant-id, customer-id, device-id for time-series). Sharding without a natural distribution key is painful on Citus; don't force it.
- Many customers never need Citus — single-node PG on memory-optimized compute with read replicas handles most enterprise workloads.

### Extensions

Azure Database for PostgreSQL ships with **~80 PG extensions** available via the `azure.extensions` allowlist (`CREATE EXTENSION ...`). Notable ones for Microsoft-channel deals:

- **`pgvector`** — vector similarity search (L2, cosine, inner product); HNSW + IVF indexes. The standard vector-store extension for Postgres. *GA today.*
- **`azure_ai`** — in-database integration with [[Azure OpenAI Service]] + [[Azure AI Search]]; call embeddings / inference from SQL. *GA today.*
- **`postgis`** — geospatial queries. *GA today.*
- **`pg_cron`** — scheduled SQL jobs in-database (analog to SQL Agent). *GA today.*
- **`citus`** (on Cosmos DB for PostgreSQL only) — the distribution engine underpinning the scale-out flavor.
- **`pglogical`, `pgaudit`, `pg_stat_statements`, `pg_trgm`, etc.** — standard PG ecosystem extensions, most are allowlisted.

### Integrated features (status-tagged)

- **[[Microsoft Entra ID]] authentication** — replace `postgres` superuser / password logins with Entra identities + MFA / Conditional Access. *GA today (Flexible Server).*
- **Customer-managed keys (CMK)** — BYOK via Azure Key Vault for at-rest encryption. *GA today.*
- **[[Microsoft Defender for Cloud]] Defender for open-source relational DBs** — vulnerability assessment + advanced threat protection; covers Postgres, MySQL, MariaDB Flexible Server workloads. *GA today.*
- **[[Microsoft Fabric]] Mirroring** — near-real-time replication from Azure Database for PostgreSQL into OneLake. *GA today for Flexible Server.*
- **Private endpoints + VNet integration** — production-hardened networking. *GA today.*
- **Geo-redundant backup** — cross-region backup storage option. *GA today.*
- **Point-in-time restore (PITR)** — default 7-day, extended to 35 days. *GA today.*
- **Audit logging (`pgaudit`)** — DDL / DML audit to Log Analytics / Storage. *GA today.*
- **Major version upgrade in-place** — PG 15 → 16 → 17, orchestrated by the service. *GA today.*

## Pricing model

**Per-vCore-hour** (compute tier × vCore count × hours) + **per-GB-month storage** + **backup storage** + **outbound egress**.

### What meters

- **Compute** — vCore × hours. Burstable tiers meter burst credits; GP + memory-optimized meter the full vCore rate continuously.
- **Storage** — per-GB-month; auto-grow on Flexible Server.
- **Backup storage** — 7 days of PITR included; 8-35 days billed as incremental backup storage at LRS / GRS rates.
- **HA standby** — same-zone or zone-redundant standby doubles the compute cost (standby billed at same rate as primary).
- **Read replicas** — each replica billed as a separate Flexible Server node.
- **Outbound data transfer** — cross-region replication egress, cross-region restore egress.
- **Defender for open-source DBs** — per-server/month add-on.

### Commercial levers

- **[[Azure Reservations]] — Reserved Capacity for Azure Database for PostgreSQL** — 1-year or 3-year commitments on vCore capacity. ~35-55% off PAYG. **Stack-free** (no Hybrid Benefit for open-source databases), so Reservations are the primary discount lever.
- **Burstable tier for intermittent / dev-test workloads** — B-series accumulates credits when idle; significant savings on workloads that don't use sustained CPU.
- **Right-sizing vs read replicas** — trade vertical-scale vs read-replica patterns based on workload shape. A single larger node often beats two smaller nodes + replication overhead.
- **Single-zone HA vs zone-redundant HA** — single-zone HA is cheaper and sufficient for many workloads. Zone-redundant is the right default for production SLAs but worth confirming per workload.
- **Archive old data out of Postgres** — Postgres storage costs accumulate; archival to [[Azure Data Lake Storage]] or [[Azure Storage]] archive tier can be material for multi-TB databases.
- **Dev/Test subscription pricing** — EA / MCA Dev/Test subscriptions get reduced rates; same contract-violation risk if misused for production.

**Note: No Hybrid Benefit.** Postgres is open-source — no license surcharge to discount. Customers migrating from on-prem Postgres shouldn't expect a Hybrid-Benefit-style lever; Reservations are the standard cost mechanic.

### Sizing estimates

A small production PostgreSQL (GP, 4 vCore D4, 256 GB, zone-redundant HA) runs ~$750/month PAYG (primary + standby); with 3-year Reserved Capacity, ~$400/month. Mid-size (Memory-Optimized E16, 2 TB, zone-redundant HA + 2 read replicas) ~$7,500/month PAYG, ~$3,800/month on 3-year Reserved Capacity. Cosmos DB for PostgreSQL (Citus) sized per worker-node: a 2-coordinator + 4-worker cluster on GP runs ~$4,500-6,000/month PAYG depending on node size. **Don't quote Postgres $/month without a capacity exercise.** TODO: reusable Postgres sizing worksheet covering workload → tier → HA → replica count.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure Database for PostgreSQL — Flexible Server** (this note, primary) | Managed single-node PostgreSQL on vCore pricing | Azure Database for PostgreSQL — Single Server | Single Server is the retired older deployment option. Flexible Server is the modern replacement (better HA model, better networking, larger tier range, cheaper). New customers should never see Single Server. |
| **Cosmos DB for PostgreSQL** (Citus / distributed flavor) | Distributed PostgreSQL with the Citus extension | Flexible Server | Different product family — horizontal scale-out for workloads that exceed single-node limits. Priced per node-vCore. Same PG engine + SQL surface; fundamentally different operational model. |
| **Cosmos DB for PostgreSQL** (Citus / this note) | Distributed PostgreSQL on Citus | [[Azure Cosmos DB]] proper (NoSQL APIs) | The "Cosmos" in the name is a branding artifact — this is **Postgres**, not Cosmos' multi-model NoSQL engine. Different driver (PG), different pricing (vCore, not RU/s), different use case (relational OLTP scale-out, not document / multi-model). |
| **[[Azure SQL]]** | Managed SQL Server | Azure Database for PostgreSQL | Different engine (SQL Server vs PostgreSQL). Cross-engine migration is a re-platforming project, not a cloud-provider switch. Customer's existing engine almost always determines the choice. |
| **Azure Database for MySQL / MariaDB** | Managed MySQL / MariaDB | Azure Database for PostgreSQL | Separate product lines; similar operational model, different engines. MariaDB was retired for new deployments in 2024. |
| **AWS RDS for PostgreSQL** | Competing managed Postgres on AWS | Azure Database for PostgreSQL | Feature-comparable; RDS wins on AWS-shop incumbency and deeper AWS-ecosystem integration. Azure wins on Microsoft-shop integration + Fabric Mirroring + Entra auth. |
| **AWS Aurora PostgreSQL** | AWS's cloud-native Postgres-compatible service | Azure Database for PostgreSQL | Aurora is a **Postgres-compatible** fork with AWS-proprietary storage (faster failover, cross-AZ replication by default). Not a drop-in replacement for 100% stock Postgres — some extensions + edge-case behaviors differ. Azure doesn't have a direct Aurora analog; Hyperscale-for-Postgres ambition is evolving. |
| **Google AlloyDB for PostgreSQL** | GCP's cloud-native Postgres-compatible service | Azure Database for PostgreSQL | AlloyDB is Google's Aurora analog — Postgres-compatible with proprietary storage. Similar positioning trade-offs to Aurora. |
| **Self-managed Postgres on [[Azure Virtual Machines]]** | Customer-operated Postgres on IaaS | Azure Database for PostgreSQL | IaaS Postgres exists for workloads Flexible Server can't host (custom extensions not on the allowlist, non-standard tuning, specific vendor-packaged distributions). Near-always the wrong answer vs Flexible Server — customers underestimate the operational burden of running Postgres themselves. |
| **Supabase / Neon / Crunchy Bridge / Tembo** | Managed Postgres from specialist vendors | Azure Database for PostgreSQL | Specialist vendors differentiate on developer experience (Supabase's BaaS layer, Neon's branching / scale-to-zero, Crunchy's regulated-industry posture). Azure wins on Microsoft contract + Reservation pricing + tenant-native integration; specialists win on specific developer-experience features. |
| **[[Microsoft Fabric]] Data Warehouse** | Analytics T-SQL warehouse in Fabric | Azure Database for PostgreSQL | Different workload class — columnar MPP for analytics. Don't use Postgres for petabyte warehousing; don't use Fabric DW for OLTP. |

**Rule of thumb:** Start with **Flexible Server** for any managed-Postgres workload. Move to **Cosmos DB for PostgreSQL (Citus)** only when a single-node Flexible Server hits scale limits *and* the data model fits a distribution key. Never quote Single Server — it's retired.

## Where it surfaces

- **Azure portal** → Azure Database for PostgreSQL flexible servers / Azure Cosmos DB for PostgreSQL. *GA.*
- **Azure CLI** — `az postgres flexible-server` and `az cosmosdb postgres` command families. *GA.*
- **Azure PowerShell** — `Az.PostgreSql` module. *GA.*
- **psql / pgAdmin / DBeaver** — standard Postgres client tooling; no Azure-specific setup needed. *GA.*
- **Azure Data Studio + PostgreSQL extension** — browse / query / admin UI. *GA.*
- **VS Code + PostgreSQL extensions** — standard developer tooling. *GA.*
- **Bicep / ARM / Terraform** — `Microsoft.DBforPostgreSQL/*` + `Microsoft.DBforPostgreSQL/serverGroups/*` resource providers. *GA.*
- **[[Microsoft Fabric]] Mirroring UI** — configure near-real-time replication into OneLake. *GA today for Flexible Server.*
- **[[Azure Monitor]] / Log Analytics** — metrics, query insights, audit logs. *GA.*
- **[[Microsoft Defender for Cloud]] / Defender portal** — Defender for open-source DBs alerts + posture. *GA.*

## Recommended companions

- **[[Azure Reservations]]** — on every steady-state Postgres quote. Primary discount lever; ~35-55% on 3-year commitments.
- **[[Microsoft Defender for Cloud]] + Defender for open-source DBs** — vulnerability assessment + anomaly detection; attach on production.
- **[[Microsoft Purview Data Loss Prevention]] + [[Microsoft Purview Data Governance]]** — sensitivity classification + Unified Catalog coverage for Postgres estates.
- **[[Microsoft Entra ID]] authentication** — replace password-based auth; Entra-only auth + Conditional Access on DBAs.
- **[[Microsoft Fabric]] Mirroring** — zero-ETL replication into OneLake for analytics; on every Postgres + Fabric deal.
- **`pgvector` + `azure_ai` extensions + [[Azure OpenAI Service]]** — in-database vector search + embeddings for RAG workloads; Postgres becomes a viable vector store alongside operational data.
- **Azure Key Vault + CMK** — BYOK for regulated-industry workloads.
- **[[Azure Monitor]] + query store insights** — performance tuning + sizing feedback.
- **Private endpoints + [[Azure Virtual Network]]** — production-hardening default.
- **[[Azure Migrate]] + Azure Database Migration Service** — on-prem / AWS-RDS Postgres → Azure Postgres migration execution.

## VAR positioning

- **Reservations are the primary lever — no Hybrid Benefit to stack.** PostgreSQL is open-source, so Azure has no license-surcharge-discount equivalent to SQL Server Hybrid Benefit. **Reservations do all the work**: ~35-55% off 3-year vCore commitments. On every steady-state Postgres deal, run the Reservation math; customers running production Postgres on PAYG are overspending by ~40%. Single largest recurring-services deliverable on existing Azure Postgres estates.
- **Flexible Server covers 80%+ of Postgres workloads; don't over-quote Citus.** The most common mistake is quoting **Cosmos DB for PostgreSQL (Citus)** for workloads that fit on a single Memory-Optimized Flexible Server node with read replicas. Citus adds operational complexity (distribution keys, co-location, reshard operations) that most teams don't need. **Ask: "what's the expected data volume and write throughput in 24 months?"** — if the answer fits a single large node, quote Flexible Server. Cosmos DB for PostgreSQL is a specific scale-out answer, not a default.
- **Vector search + `azure_ai` extension positions Postgres as an AI-first-party database.** For customers already on Postgres, **don't add a separate vector database** — `pgvector` + HNSW indexes deliver production-grade vector similarity search in the same DB that stores the app's operational data. `azure_ai` extension lets the DB call [[Azure OpenAI Service]] / [[Azure AI Search]] from SQL, removing application-layer integration friction. **Strong attach on Postgres + AI Foundry deals** — competes directly with standalone vector DBs (Pinecone, Weaviate) on simplicity.
- **Fabric Mirroring on every Postgres + analytics deal.** Near-real-time replication from Flexible Server into OneLake, no pipeline. Same pattern as Azure SQL / Cosmos Mirroring — "turn it on" replaces "build ETL." For Postgres-heavy customers evaluating analytics, Mirroring is the shortest path to Fabric attach.
- **Zone-redundant HA is the production default in AZ regions.** Many customers default to "no HA" or "same-zone HA" to save cost, then get burned by zone outages. **In AZ-enabled regions, quote zone-redundant HA for production by default** — the 99.99% SLA is meaningful, the cost delta is predictable, and the customer-experience impact of zone failover justifies it.
- **Migration from AWS RDS for PostgreSQL is a competitive deal pattern.** Customers running RDS for Postgres often evaluate Azure when: (1) their application estate is migrating to Azure overall, (2) they want Fabric analytics integration, or (3) Reservation economics on Azure work out better. **Pair with [[Azure Migrate]] + Database Migration Service (DMS)** for assessment + logical replication + cutover. Cross-cloud Postgres migration is well-tooled and usually a <30-day project for mid-size databases.
- **Major version upgrades in-place reduce the upgrade-risk conversation.** Some customers pin to older PG versions out of upgrade-risk aversion. Flexible Server's in-place major-version upgrades (with rollback window) reduce the operational risk significantly vs legacy patterns (build new instance, dump/restore, cutover). Worth surfacing on customers stuck on PG 12-14 who should be on 16+.
- **Data residency / sovereignty lives in region selection + CMK.** Region choice drives residency; customer-managed keys in Key Vault satisfy most "Microsoft can't decrypt our data" compliance asks. For strict sovereign workloads, Microsoft Cloud for Sovereignty + restricted region sets — verify region eligibility at quote time.
- **Defender for open-source DBs is the cheap, high-value security attach.** Covers Postgres + MySQL + MariaDB Flexible Server. Catches anomalous access, SQL injection, over-privileged grants. Per-server/month pricing in the $15-30 range; usually the cheapest line item on a DB quote.
- **Single Server migration is an active services opportunity.** Customers still on Azure Database for PostgreSQL Single Server are on borrowed time — Microsoft's deprecation timeline forces migration. Pair with [[Azure Migrate]] + DMS to execute Single Server → Flexible Server migrations; customers who've delayed are now operating on migration-urgency timelines. Clear services billable with Microsoft-incentive alignment.
- **Competitive landscape:**
  - **AWS RDS for PostgreSQL** — the direct comparable. Wins in AWS-shop accounts and in teams with deep RDS ops maturity. Loses in Microsoft-shop accounts on Fabric Mirroring, Entra auth, and Reservation economics.
  - **AWS Aurora PostgreSQL** — cloud-native Postgres-compatible with proprietary storage (cross-AZ replication, faster failover, read-replica architecture). **Azure doesn't have a direct analog** — Hyperscale-for-Postgres ambition is evolving but not yet feature-comparable. For customers who specifically want Aurora-class storage architecture, AWS wins that specific conversation.
  - **Google Cloud SQL for PostgreSQL / AlloyDB** — Cloud SQL is the direct-comparable; AlloyDB is Google's Aurora analog. Wins in GCP-shop accounts.
  - **Oracle-owned Postgres alternatives** — Oracle doesn't compete in managed Postgres meaningfully.
  - **Supabase** — developer-experience-first managed Postgres with built-in BaaS features (REST API, realtime, auth). Wins in developer-focused / startup accounts. Loses in enterprise-procurement scenarios (contract, compliance, support maturity).
  - **Neon** — serverless Postgres with branching (Git-like DB branches for dev/test). Novel dev-experience lever. Narrow enterprise adoption; Microsoft customers rarely cross-quote unless the dev team is driving the decision.
  - **Crunchy Bridge / Crunchy Data** — regulated-industry-focused managed Postgres, strong posture for compliance-heavy workloads. Wins where FedRAMP / HIPAA / PCI maturity is the buying criterion and the customer prefers a Postgres-specialist vendor.
  - **EDB (EnterpriseDB)** — Oracle-compat layer + managed Postgres; narrow adoption for Oracle-migration scenarios.
  - **Self-managed Postgres on IaaS (any cloud)** — near-always the wrong answer vs managed; operational burden rarely justifies the cost savings.
- **Positioning vs those competitors:** Azure wins on **tenant-native Entra authentication** (no AWS IAM equivalent for Postgres auth; MSFT's is cleaner), **Fabric Mirroring** (zero-ETL path to analytics), **Microsoft-channel contract + Reservation pricing**, **`azure_ai` extension** (in-database AI Foundry integration; AWS has no direct equivalent), **Microsoft Defender XDR integration** (Defender for open-source DBs feeds into the broader SOC surface). **Where Azure loses:** Aurora-ideal workloads (cloud-native Postgres-compatible storage), specialist-vendor sweet spots (Supabase for developer experience, Neon for serverless / branching, Crunchy for regulated-industry Postgres specialization), and AWS-shop / GCP-shop accounts with strong incumbency on their respective RDS/Cloud SQL.
- **Don't quote Postgres when the app uses SQL Server.** Cross-engine migration (SQL Server → Postgres) is a major re-platforming project — not a cloud-provider decision. Customers on SQL Server stay on SQL Server (quote [[Azure SQL]]); customers on Postgres stay on Postgres (this product). Only consider cross-engine migration when there's an independent strategic reason (license cost, open-source mandate, dev-team preference) and the project is scoped accordingly.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure Reservations]] — 1-yr / 3-yr vCore commitments; primary discount lever
- [[Azure SQL]] — managed SQL Server sibling; pick based on engine
- [[Azure Cosmos DB]] — NoSQL sibling; Cosmos DB for PostgreSQL (Citus) despite the shared brand is the distributed Postgres flavor of **this** product
- [[Microsoft Fabric]] — Mirroring replicates Flexible Server into OneLake
- [[Azure OpenAI Service]] — paired with `pgvector` + `azure_ai` extension for RAG workloads
- [[Azure AI Search]] — retrieval-tier companion on AI workloads
- [[Microsoft Defender for Cloud]] — Defender for open-source DBs
- [[Microsoft Purview Data Loss Prevention]] — DLP classification for Postgres columns
- [[Microsoft Purview Data Governance]] — Unified Catalog coverage
- [[Azure Monitor]] — metrics, diagnostic logs
- [[Microsoft Entra ID]] — Entra authentication + Conditional Access
- [[Azure Virtual Network]] — private endpoints, VNet integration
- [[Azure Migrate]] — on-prem / AWS / GCP Postgres → Azure Postgres migration execution

## External links

- [Azure Database for PostgreSQL documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/postgresql/)
- [Azure Database for PostgreSQL Flexible Server pricing](https://azure.microsoft.com/en-us/pricing/details/postgresql/flexible-server/)
- [Cosmos DB for PostgreSQL (Citus) documentation](https://learn.microsoft.com/en-us/azure/cosmos-db/postgresql/)
- [PostgreSQL extensions allowlist (Azure)](https://learn.microsoft.com/en-us/azure/postgresql/flexible-server/concepts-extensions)
- [Fabric Mirroring for Azure Database for PostgreSQL](https://learn.microsoft.com/en-us/fabric/database/mirrored-database/azure-database-postgresql)
- [Single Server deprecation + migration to Flexible Server](https://learn.microsoft.com/en-us/azure/postgresql/migrate/concepts-single-to-flexible)
