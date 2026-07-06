---
type: product
suite: Azure
category: data
pillars: [Azure]
deployment-model: [cloud]
aliases: [Cosmos DB, Azure Cosmos, Cosmos DB for NoSQL, Cosmos DB for MongoDB, Cosmos DB for PostgreSQL]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure Reservations]]"
  - "[[Azure SQL]]"
  - "[[Azure Database for PostgreSQL]]"
  - "[[Microsoft Fabric]]"
  - "[[Azure OpenAI Service]]"
  - "[[Azure AI Search]]"
  - "[[Azure AI Foundry]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Microsoft Purview Data Loss Prevention]]"
  - "[[Azure Monitor]]"
  - "[[Microsoft Entra ID]]"
  - "[[Azure Virtual Network]]"
tags: [product, azure, nosql, database, data]
url: https://learn.microsoft.com/en-us/azure/cosmos-db/
---

# Azure Cosmos DB

> **Microsoft's globally distributed, multi-model NoSQL database.** Single-digit-millisecond reads and writes anywhere in the world, turnkey multi-region replication (including **multi-region writes** / active-active), five tunable **consistency levels** (strong, bounded staleness, session, consistent prefix, eventual), and five **API surfaces** — **NoSQL** (native, the recommended API), **MongoDB** (wire-compatible with MongoDB drivers), **Cassandra**, **Gremlin** (graph), **Table** (Azure Table API). **Cosmos DB for PostgreSQL** is a sibling product built on Citus (distributed Postgres) but with a different pricing model — see the Not the same as row. Billed per **Request Unit per second (RU/s)** in three consumption modes: **provisioned throughput**, **autoscale** (10× flex between floor and ceiling), and **serverless**. Integrated **vector search** (NoSQL API and MongoDB vCore) positions Cosmos as a first-party vector store for AI workloads. Free tier gives every subscription 1,000 RU/s + 25 GB free forever.

## What it is

Cosmos DB is a **planet-scale, schemaless data service**. The customer picks an **API** (determined by existing driver / data-model familiarity) and a **consumption mode** (throughput model), then provisions a **database account** that can be replicated across any number of Azure regions with single-region-write or multi-region-write semantics.

### API choice

The API determines the **data model** and **the SDK/driver** the customer's app uses. **It cannot be changed after account creation.** API choice drives everything downstream.

- **Cosmos DB for NoSQL** — the **native, recommended API**. Document model, SQL-like query language, JSON documents. Latest features ship here first (vector search, full-text search, change feed enhancements, integrated cache). **Default recommendation for greenfield.**
- **Cosmos DB for MongoDB** (two flavors — know the difference):
  - **Cosmos DB for MongoDB (RU-based)** — wire-compatible with MongoDB drivers; runs on the Cosmos engine underneath; billed in RU/s. Good fit when the customer's app uses the MongoDB driver but the team is comfortable with Cosmos' operational model.
  - **Cosmos DB for MongoDB vCore** *(GA 2024)* — runs actual MongoDB (community edition) on managed vCore-based compute, priced per vCore-hour (more like Azure Database for PostgreSQL's flexible-server model than Cosmos' RU model). **This is where new MongoDB workloads should go** if the customer wants MongoDB semantics with vCore pricing; RU-based Cosmos for MongoDB is the older model.
- **Cosmos DB for Cassandra** — Cassandra Query Language (CQL) compatible; Cassandra drivers work. Migration path for Cassandra workloads without operating a Cassandra cluster.
- **Cosmos DB for Gremlin** — graph database, Apache TinkerPop Gremlin traversal. Narrow adoption; evaluate Neo4j / other graph options for net-new graph workloads.
- **Cosmos DB for Table** — upgrade path for Azure Table Storage customers (see [[Azure Storage]]). Same API surface, dramatically better latency + SLA + global distribution.

**Cosmos DB for PostgreSQL** is branded under the Cosmos umbrella but is a **different product** — Citus-based distributed Postgres on vCore pricing. Covered separately under [[Azure Database for PostgreSQL]]; do not confuse with Cosmos-engine APIs.

### Consumption modes (how throughput is billed)

- **Provisioned throughput** — reserve a specific RU/s (e.g., 10,000 RU/s) per container or database. Billed per hour regardless of actual usage. Best for predictable steady-state workloads.
- **Autoscale** — set a **max RU/s**; Cosmos auto-scales between 10% of max (floor) and max (ceiling) based on load. Billed at the **actual RU/s per hour, rounded to a higher floor than pure provisioned**. Best for workloads with variable but within-1-order-of-magnitude load.
- **Serverless** — per-request billing; no provisioned RU/s. Capped container size (1 TB at GA; higher in some regions), no multi-region writes, no guaranteed throughput. Best for dev/test, intermittent / spiky workloads, and small-scale apps.

### Global distribution

Cosmos DB's signature capability: replicate an account to **any combination of Azure regions** with single-click replication. Two write modes:

- **Single-region writes** — one write region + any number of read replicas. Cheapest; most apps. Write latency is single-region; read latency is local to each replica.
- **Multi-region writes (multi-master)** — every replicated region accepts writes. Required for active-active architectures, low-write-latency globally distributed apps, and write-availability during regional outages. **Each additional write region roughly doubles the RU/s cost of provisioned throughput** — the cost lever here is real.

### Consistency levels

Cosmos is the only major NoSQL service with **five** tunable consistency levels (most competitors offer 2-3):

- **Strong** — linearizable; writes visible to all reads globally. Highest cost + latency.
- **Bounded staleness** — reads lag writes by at most K versions or T time.
- **Session** — read-your-own-writes within a session (the default; right answer for most apps).
- **Consistent prefix** — reads see writes in order but may see stale data.
- **Eventual** — lowest latency + cost; no ordering guarantees.

Tuning consistency down from Strong to Session typically halves RU/s cost on write-heavy workloads.

### Integrated features (status-tagged)

- **[[Microsoft Entra ID]] authentication** — replace primary keys with Entra identities + RBAC (NoSQL API, full RBAC; other APIs, primary-key and connection-string auth). *GA today.*
- **Disable key-based auth** — enforce Entra-only for the NoSQL API account. *GA today.*
- **Vector search** — native `VectorDistance()` function on NoSQL API; HNSW + quantized-flat indexes. Cosmos DB for MongoDB vCore supports IVF + HNSW vector indexes. *GA today on NoSQL API; GA today on MongoDB vCore.*
- **Full-text search** — BM25 ranking, language analyzers on NoSQL API. *GA today (2025).*
- **Integrated cache** — in-memory read cache on a dedicated gateway tier; cuts RU/s spend dramatically on read-heavy workloads. *GA today.*
- **Change feed** — ordered log of every document mutation; feeds [[Azure Functions]], [[Microsoft Fabric]] Mirroring, downstream analytics. *GA today.*
- **[[Microsoft Fabric]] Mirroring** — near-real-time replication from Cosmos DB for NoSQL into OneLake. *GA today for NoSQL API.*
- **Continuous backup (point-in-time restore)** — PITR up to 30 days on the 7-day-retention tier, up to 35 days on continuous-backup tier. *GA today.*
- **Customer-managed keys (CMK)** — BYOK via Azure Key Vault; regulated-industry requirement. *GA today.*
- **[[Microsoft Defender for Cloud]] Defender for Cosmos DB** — anomalous access detection, data exfiltration alerts. *GA today (NoSQL API + other APIs subset).*
- **Private endpoints / VNet service endpoints** — connect from VNets without public internet exposure. *GA today.*
- **Autoscale storage** — storage grows automatically with data, no provisioning step. *GA today.*
- **Hierarchical partition keys** — sub-partitioning within a partition key for very large logical partitions. *GA today.*

## Pricing model

**Per-RU/s + per-GB storage**, multiplied by the number of regions and the multi-region-write multiplier.

### What meters

- **Request Units per second (RU/s)** — the throughput currency. A 1 KB point-read costs 1 RU; writes cost more; queries depend on the plan. **Provisioned** and **autoscale** are billed per hour on the configured RU/s; **serverless** is billed per-request, no hourly floor.
- **Storage** — per-GB-month, tiered (transactional store + analytical store if Synapse Link / Fabric Mirroring is enabled).
- **Multi-region replication** — each additional region adds a full copy of the RU/s + storage. Multi-region writes multiply the write-RU cost per additional write region.
- **Backup storage** — periodic backups (2 free copies, additional copies billable); continuous backup storage billed per-GB-month.
- **Egress** — cross-region read egress meters when apps read from a region different from where data lives.
- **Defender for Cosmos DB** — per-account/month add-on.

### Commercial levers

- **[[Azure Reservations]] — Reserved Capacity for Cosmos DB** — 1-year or 3-year commitments on RU/s. **Up to 63% discount vs PAYG** (max tier: 30M Multi-master RU/s 3-year); the single largest Cosmos cost lever for steady-state workloads. Stackable with autoscale (the reservation applies to the floor portion). **Not available on serverless accounts** — provisioned-throughput accounts only.
- **Serverless for intermittent workloads** — dev/test, small apps, unpredictable load. Cheapest option when actual usage is well below any reasonable provisioned floor.
- **Autoscale for variable-but-bounded workloads** — saves vs provisioned-at-peak on workloads that flex over 10× range. Don't use autoscale for flat utilization — pure provisioned is cheaper.
- **Free tier** — 1,000 RU/s + 25 GB free forever per subscription on one account. Startup / dev / evaluation lever; meaningful for small apps in production too.
- **Single-region writes where possible** — multi-region writes double (or more) the cost. Only enable when the customer has a real active-active or write-availability requirement.
- **Consistency tuning** — Session (default) is right for most apps; Strong/Bounded Staleness cost materially more. Don't over-tune consistency up without a requirement.
- **Integrated cache** — significant RU/s reduction on read-heavy workloads; worth evaluating on any account with >70% reads.

### Sizing estimates

A small production account (10,000 RU/s autoscale, 100 GB, single region, session consistency) runs ~$600/month PAYG; with a 3-year Reserved Capacity commitment, ~$250/month. A mid-size globally distributed app (50,000 RU/s, 3 regions single-write, 1 TB) runs ~$9,000/month PAYG, dropping to ~$3,500/month with 3-yr Reserved Capacity. Multi-region writes roughly double that. Serverless pricing is per-request and predictable only with load profiling. **Don't quote Cosmos $/month without a capacity exercise** — RU/s consumption depends on data model + query patterns + partition key choice, and bad choices can inflate costs 5-10×. TODO: Cosmos sizing worksheet capturing workload-shape → RU/s estimate.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure Cosmos DB** (this note) | Globally distributed NoSQL, multi-API, RU/s-priced | [[Azure SQL]] | Different data model (NoSQL vs relational). Don't cross-quote without understanding the workload. If the app uses SQL joins / transactions / relational schema, it's Azure SQL. If it's JSON documents / key-value / graph / globally distributed, it's Cosmos. |
| **Cosmos DB for MongoDB (RU-based)** | MongoDB wire-compatibility on Cosmos engine, RU/s priced | MongoDB Atlas | RU-based Cosmos for MongoDB is a translation layer — MongoDB driver → Cosmos engine. Different operational characteristics than native MongoDB. MongoDB Atlas runs actual MongoDB on the cloud of your choice. |
| **Cosmos DB for MongoDB vCore** *(GA 2024)* | Actual MongoDB on managed vCore-priced compute | Cosmos DB for MongoDB (RU-based) | **Two different products with similar names.** vCore flavor runs real MongoDB community edition; priced per vCore-hour like Azure Database for PostgreSQL. **This is now Microsoft's preferred MongoDB path** for new workloads. RU-based flavor remains for legacy customers. |
| **[[Azure Database for PostgreSQL]]** *(includes Cosmos DB for PostgreSQL / Citus)* | Managed PostgreSQL — flexible server (single-node managed Postgres) and Cosmos DB for PostgreSQL (distributed / Citus) | Cosmos DB NoSQL APIs | Despite the "Cosmos DB for PostgreSQL" branding, it's a **distributed Postgres product** (Citus), not a Cosmos-engine API. Priced per vCore, different operational model. Consolidated under the PostgreSQL note. |
| **Azure Table Storage** *(part of [[Azure Storage]])* | Low-cost key-value table store in Azure Storage | Cosmos DB for Table | Azure Table Storage is the legacy cheap option (seconds-latency, per-GB pricing, no SLA on latency). Cosmos DB for Table is the upgrade path (ms-latency, 5-region SLA, RU/s-priced). Same API surface; customer upgrades when latency / SLA matter. |
| **[[Microsoft Fabric]] Real-Time Intelligence** / KQL Database | Analytics-optimized time-series / log database inside Fabric | Cosmos DB | Fabric Real-Time Intelligence is for **time-series / telemetry / log analytics** with KQL queries. Cosmos is for **operational / transactional NoSQL** with ms-latency reads/writes. Different workload class; don't cross-quote. |
| **[[Azure AI Search]]** | Managed search index with semantic + vector ranking | Cosmos DB vector search | Azure AI Search is a **search service** — full-text + vector + semantic ranking, faceted queries, cross-data-source indexing. Cosmos vector search is a **vector filter inside the DB** — good when vector is one attribute among many on documents the app already queries from Cosmos. For search-first workloads, Azure AI Search; for app-data-with-vector, Cosmos. Common pattern: use both (Cosmos as system of record, AI Search for retrieval). |
| **Apache Cassandra / DataStax Astra** | Open-source Cassandra or managed DataStax | Cosmos DB for Cassandra | Cosmos for Cassandra is CQL-compatible on the Cosmos engine. Wins when the customer wants Cassandra semantics without operating Cassandra. DataStax Astra is the managed-native-Cassandra alternative (closer to true Cassandra semantics + tooling). |
| **AWS DynamoDB / Google Firestore / Google Bigtable** | Competing NoSQL services | Cosmos DB | See VAR positioning. DynamoDB is the direct NoSQL-document comparable; Firestore is mobile-/realtime-focused; Bigtable is wide-column / time-series. |
| **MongoDB Atlas on Azure** | Native MongoDB as a first-party MongoDB Inc. service running on Azure | Cosmos DB for MongoDB | MongoDB Atlas is the real thing — MongoDB Inc. operates the service. Cosmos DB for MongoDB (either flavor) is a Microsoft-built compatible alternative. Atlas wins on 100% MongoDB feature parity; Cosmos wins on tenant-native integration + Microsoft contract + Reservation pricing. |

**Rule of thumb:** Default to **Cosmos DB for NoSQL** for greenfield NoSQL. For MongoDB workloads, **Cosmos for MongoDB vCore** unless the customer has specific RU-based Cosmos experience. Cassandra / Gremlin / Table APIs exist for migration-path scenarios; don't pick them greenfield without a specific reason.

## Where it surfaces

- **Azure portal** → Azure Cosmos DB. *GA.*
- **Azure CLI** — `az cosmosdb` command family. *GA.*
- **Azure PowerShell** — `Az.CosmosDB` module. *GA.*
- **SDK support** — .NET, Java, Node.js, Python, Go, JavaScript; all first-party, all NoSQL API first. Other API drivers use the respective native drivers (MongoDB, Cassandra, Gremlin). *GA.*
- **Cosmos DB Data Explorer** — in-portal query + document UI. *GA.*
- **VS Code Cosmos DB extension** — browse / query / edit from IDE. *GA.*
- **Bicep / ARM / Terraform** — `Microsoft.DocumentDB/*` resource providers. *GA.*
- **[[Microsoft Fabric]] Mirroring UI** — configure near-real-time replication into OneLake. *GA today for NoSQL API.*
- **[[Azure Monitor]] / Log Analytics** — RU/s metrics, diagnostic logs, query insights. *GA.*
- **[[Microsoft Defender for Cloud]] / Defender portal** — Defender for Cosmos DB alerts + posture. *GA.*

## Recommended companions

- **[[Azure Reservations]] (Reserved Capacity for Cosmos)** — on every steady-state Cosmos quote. Up to 63% discount; the single most impactful Cosmos cost lever.
- **[[Microsoft Defender for Cloud]] + Defender for Cosmos DB** — anomalous access + data exfiltration detection. Quote alongside production accounts.
- **[[Microsoft Purview Data Loss Prevention]]** — Cosmos-aware DLP for sensitivity classification (evolving coverage — verify current surface at write time).
- **[[Microsoft Entra ID]] RBAC (NoSQL API)** — eliminate primary-key distribution; Entra-only auth.
- **Azure Key Vault + CMK** — BYOK for regulated-industry data; common compliance ask.
- **[[Azure Monitor]] + diagnostic logs** — RU/s utilization + query-shape analysis; foundation for sizing and cost optimization.
- **[[Microsoft Fabric]] Mirroring (for NoSQL API)** — near-zero-ETL analytics replication into OneLake; on every Cosmos + Fabric deal.
- **[[Azure AI Search]] paired with Cosmos DB** — Cosmos as system-of-record, AI Search for retrieval + semantic ranking on AI workloads.
- **[[Azure OpenAI Service]] + Cosmos DB vector search** — retrieval-augmented generation (RAG) pattern where Cosmos stores documents + embeddings in one place.
- **Change feed → [[Azure Functions]] / Event Hubs** — event-driven processing pattern for Cosmos-originating mutations.
- **Private endpoints + [[Azure Virtual Network]]** — production-hardening default.

## VAR positioning

- **Reserved Capacity is the single largest lever — run the math on every steady-state Cosmos deal.** Up to 63% discount on 3-year commitments; applies to the provisioned / autoscale-floor RU/s of production workloads. **Most customers running Cosmos on PAYG are overspending by 40-60%**; surfacing the reservation conversation is often the cleanest immediate-value deliverable. Same motion as VM / SQL Reservations: identify steady-state RU/s, model 1-yr vs 3-yr, quote commitment alongside consumption.
- **API choice is irreversible — push the "why this API" conversation up front.** Customers default to the API that matches the driver they already know (MongoDB for Node.js apps, Cassandra for data-engineering teams, Table for Azure Table Storage migrations). **For greenfield with no driver commitment, push Cosmos for NoSQL** — most features, best SDKs, lowest friction, fastest new-feature delivery. For MongoDB workloads, push MongoDB vCore over RU-based Cosmos for MongoDB for new deployments; it's Microsoft's current-generation MongoDB play.
- **Multi-region writes is a deliberate architectural decision, not a default checkbox.** Doubling or tripling the RU/s cost has to correspond to a real requirement (active-active app architecture, write availability during regional outages, global write-latency SLAs). **Most customers don't need multi-region writes and shouldn't pay for them** — single-region-write + multi-region-reads covers globally distributed reads at half the cost. Ask what the actual write pattern is; don't accept "we're global, so we need multi-region writes" without digging into the architecture.
- **Vector search positions Cosmos as the AI-first-party database.** For [[Azure OpenAI Service]] / RAG workloads, Cosmos DB for NoSQL (or Cosmos for MongoDB vCore) lets the customer store documents + embeddings + metadata in one place and query with `VectorDistance()` + filters. The pitch vs standalone vector DBs (Pinecone, Weaviate, Qdrant): "you already have Cosmos for your app data; don't introduce a second database just for vectors." **Strong attach on any [[Azure AI Foundry]] / AI-building-block-heavy deal.** For search-first workloads where retrieval quality is the product (enterprise search, RAG with re-ranking, complex faceting), pair with [[Azure AI Search]] rather than replacing it.
- **Serverless + Free Tier as startup / evaluation wedge.** 1,000 RU/s + 25 GB free forever per subscription is a low-friction way for new customers to evaluate; serverless on additional accounts keeps evaluation cost predictable. Bring up the free tier explicitly for startups, ISV partners, and internal-dev-team evaluations — Microsoft rarely gets credit for this lever because customers don't realize it exists.
- **Fabric Mirroring removes the ETL conversation on Cosmos + analytics deals.** For customers running both Cosmos (operational) and Fabric (analytics), Mirroring pushes near-real-time Cosmos data into OneLake without pipelines. Same pattern as Azure SQL Mirroring: convert "we'll build an ETL" into "we'll turn on Mirroring." On Cosmos-heavy accounts planning analytics, this is the fastest path to a full Fabric attach.
- **Data residency / sovereignty handled via region selection + CMK.** For regulated industries, region choice drives residency; customer-managed keys in Key Vault or Managed HSM satisfy most "Microsoft can't read our data at rest" compliance asks. For strict sovereign workloads, steer to Microsoft Cloud for Sovereignty + restricted region sets — verify current region eligibility at quote time.
- **Consistency tuning is an underused optimization lever.** Session (the default) is right for 90%+ of apps. Customers occasionally mis-configure Strong consistency across multi-region replication "to be safe" and overpay 2-3× on every write. Audit Cosmos accounts for consistency mismatch between requirement and configuration — low-effort, high-impact optimization that sells as a discrete services deliverable.
- **Cosmos for Cassandra / Gremlin / Table are migration-path SKUs.** Rarely greenfield recommendations. Position as "unblock your move off Cassandra/TinkerPop/Azure Table Storage" — not "start your new graph/wide-column project." For greenfield graph, evaluate Neo4j AuraDB; for greenfield time-series / telemetry, evaluate [[Microsoft Fabric]] Real-Time Intelligence / KQL Database.
- **Defender for Cosmos DB is cheap and important.** Per-account/month pricing is modest; catches anomalous access + mass-exfiltration patterns. Attach on production accounts by default; the cost conversation rarely blocks it.
- **Competitive landscape:**
  - **AWS DynamoDB** — the direct NoSQL-document comparable. Wins in AWS-shop accounts and on simple key-value workloads with DynamoDB's Global Tables for multi-region writes. Loses to Cosmos on **multi-API flexibility** (DynamoDB is one API; Cosmos is five), **consistency-level richness** (DynamoDB offers Strong + Eventual, Cosmos offers five tunable), and **tenant-native integration** with the rest of the Microsoft stack.
  - **AWS DocumentDB** — AWS's MongoDB-compatible service, analogous to Cosmos for MongoDB. Narrower feature parity with real MongoDB than Cosmos for MongoDB vCore (which runs actual MongoDB community edition).
  - **Google Firestore** — real-time document database, strong for mobile / realtime-sync apps. Wins on Firebase-ecosystem integration; loses on globally distributed enterprise workloads where Cosmos' multi-region writes + consistency tuning are more mature.
  - **Google Bigtable** — wide-column, time-series / analytics scale. Comparable to Cassandra / HBase workloads; different comparison set than Cosmos NoSQL API.
  - **MongoDB Atlas on Azure** — native MongoDB as a first-party MongoDB Inc. service, runs in Azure regions. **Preferred by teams with deep MongoDB commitment** — 100% MongoDB feature parity (including features Cosmos for MongoDB vCore doesn't support yet). Cosmos wins on Microsoft contract, Reservation pricing, tenant-native Entra integration, and single-vendor support surface.
  - **DataStax Astra DB** — managed Cassandra from the Cassandra commercial vendor. Wins in Cassandra-native shops. Loses to Cosmos for Cassandra on Microsoft-channel deals.
  - **Redis Enterprise / Azure Cache for Redis Enterprise tier** — different workload class (in-memory cache + data), sometimes cross-considered for low-latency NoSQL. Not a Cosmos replacement for persistent NoSQL workloads.
  - **Standalone vector DBs (Pinecone, Weaviate, Qdrant, Milvus)** — specialist vector stores. Cosmos (or [[Azure AI Search]]) replaces them for customers who'd rather not stand up a second database just for vectors.
- **Positioning vs those competitors:** Azure Cosmos DB wins on **multi-API surface** (five APIs from a single platform), **five tunable consistency levels** (most competitors offer 2-3), **globally distributed multi-region writes turnkey** (DynamoDB Global Tables is comparable but has narrower consistency controls), **first-party Fabric Mirroring** (zero-ETL path to the Microsoft analytics estate), **tenant-native Entra integration**, and **Microsoft-channel contract + Reservation pricing**. **Where Cosmos loses:** AWS-shop customers deeply committed to DynamoDB's operational model, pure MongoDB shops that want 100% feature parity (MongoDB Atlas beats Cosmos for MongoDB), and customers whose data gravity is already on another cloud and Cosmos' integration benefits don't offset the cross-cloud friction.
- **Don't quote Cosmos to customers who need relational semantics.** The most common Cosmos over-quote is for workloads that belong on Azure SQL — joins, foreign keys, transactions across tables. Denormalizing a relational schema onto Cosmos is a 6-12 month re-architecting project most customers don't finish. Ask: "does the app rely on SQL joins or relational integrity?" If yes, [[Azure SQL]] (or [[Azure Database for PostgreSQL]]), not Cosmos.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure Reservations]] — Reserved Capacity for RU/s; up to 63% discount on 3-yr commitments
- [[Azure SQL]] — relational OLTP sibling; pick based on data model
- [[Azure Database for PostgreSQL]] — includes Cosmos DB for PostgreSQL (Citus / distributed Postgres) despite the Cosmos branding
- [[Microsoft Fabric]] — Mirroring replicates Cosmos NoSQL API into OneLake; Real-Time Intelligence for time-series analytics
- [[Azure OpenAI Service]] — paired with Cosmos vector search for RAG workloads
- [[Azure AI Search]] — search-first companion; Cosmos as system of record + AI Search for retrieval
- [[Azure AI Foundry]] — AI-building-block parent; Cosmos common database attach
- [[Microsoft Defender for Cloud]] — Defender for Cosmos DB threat protection
- [[Microsoft Purview Data Loss Prevention]] — DLP classification for Cosmos documents
- [[Azure Monitor]] — RU/s metrics, diagnostic logs
- [[Microsoft Entra ID]] — RBAC + Entra-only auth (NoSQL API)
- [[Azure Virtual Network]] — private endpoints, VNet service endpoints

## External links

- [Azure Cosmos DB documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/cosmos-db/)
- [Cosmos DB pricing](https://azure.microsoft.com/en-us/pricing/details/cosmos-db/)
- [Cosmos DB for MongoDB vCore](https://learn.microsoft.com/en-us/azure/cosmos-db/mongodb/vcore/)
- [Cosmos DB Reserved Capacity](https://learn.microsoft.com/en-us/azure/cosmos-db/reserved-capacity)
- [Cosmos DB vector search (NoSQL API)](https://learn.microsoft.com/en-us/azure/cosmos-db/nosql/vector-search)
- [Fabric Mirroring for Cosmos DB](https://learn.microsoft.com/en-us/fabric/database/mirrored-database/azure-cosmos-db)
