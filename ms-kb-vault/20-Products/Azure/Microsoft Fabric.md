---
type: product
suite: Azure
category: data
pillars: [Azure, Power-Platform]
deployment-model: [cloud]
aliases: [Fabric]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Power BI]]"
  - "[[Azure Data Lake Storage]]"
  - "[[Azure SQL]]"
  - "[[Azure Cosmos DB]]"
  - "[[Azure Database for PostgreSQL]]"
  - "[[Azure Synapse Analytics]]"
  - "[[Microsoft Purview Data Governance]]"
  - "[[Microsoft Entra ID]]"
tags: [product, azure, data, analytics]
url: https://learn.microsoft.com/en-us/fabric/
---

# Microsoft Fabric

> **Microsoft's unified analytics SaaS platform** built on **OneLake** — a tenant-wide logical data lake on top of [[Azure Data Lake Storage]] Gen2. Role-specific workloads share a single capacity (F-SKU) and one storage layer with zero-copy access. Replaces the prior generation's split between [[Azure Synapse Analytics]] (data engineering / warehouse / real-time / pipelines) and [[Power BI]] Premium capacities. F-SKUs are Azure-billed only — purchased through the Azure portal under any Azure agreement (EA / MCA-E / MCA-X / Azure CSP); not in the Power Platform Availability tables of MCA / EAEASSCE / MPSA / OVOVS / EES.

## Workloads (April 2026)

- **[[Power BI]]** — interactive BI reports, dashboards, semantic models. The historical Premium-capacity surface is now an F-SKU workload.
- **Databases** — operational T-SQL databases inside Fabric (**Fabric SQL Database**), with auto-mirroring of Azure SQL DB / MI / Cosmos DB / Snowflake / Databricks into OneLake.
- **Data Factory** — ingestion + transformation; same ADF engine as standalone Azure Data Factory + new Dataflow Gen2 experience; 200+ connectors.
- **Industry Solutions** — vertical-specific data templates and accelerators (Healthcare, Sustainability, Retail, etc.).
- **Real-Time Intelligence** — streaming + KQL-based analytics; includes **Eventhouse** (the Fabric-native KQL database, successor to Synapse Data Explorer pools) and **Real-Time hub** for streaming source registration.
- **Data Engineering** — Apache Spark workload (notebooks, lakehouses, jobs).
- **Data Science** — model build / deploy / experiment tracking; integrates with [[Azure Machine Learning]].
- **Data Warehouse** — T-SQL MPP warehouse over OneLake Delta Parquet; storage / compute decoupled.
- **Fabric IQ (preview)** — semantic layer unifying ontology, plan, Fabric Graph, data agents, operations agents, and semantic models for context-aware automation.

## OneLake

OneLake is the Fabric-native data lake — one logical tenant-wide store, built on ADLS Gen2 underneath, with no resource-group / RBAC / region setup required by the customer. Workloads read and write OneLake natively (no copy between workloads). **OneLake shortcuts** virtualize external sources without copy: ADLS Gen2, Amazon S3, Google Cloud Storage, on-prem (via gateway), other OneLake tenants. **Cross-tenant data sharing** lets organizations expose live, governed datasets to external Entra tenants without copy. Governance is provided by **Microsoft Purview**, built into Fabric.

## Pricing

- **[[Fabric F-SKUs]]** (F2 → F2048) — capacity SKUs, per Capacity Unit per hour. **Annual reservation saves 40.5%** vs PAYG. **F64** is the smallest tier with Pro-free viewing for unlimited consumers and [[Power BI Report Server]] hybrid use rights.
- **[[Power BI Premium Per User]]** (PPU) — **$24/user/month** (raised from $20 on April 1, 2025) for individual Premium-tier authoring.
- **Successor to [[Power BI Premium Per Capacity]]** (legacy P-SKUs, retiring; per April 2026 Product Terms only MPSA still publishes P1–P3, others have removed them). P → F vCore mapping: F64 = P1, F128 = P2, F256 = P3, F512 = P4, F1024 = P5.

## Status tags

- **GA today**: Power BI, Data Factory, Real-Time Intelligence, Data Engineering, Data Science, Data Warehouse, Fabric SQL Database, OneLake, Mirroring (for Azure SQL DB / MI / Cosmos DB for NoSQL / Azure Database for PostgreSQL Flexible Server / Snowflake / Databricks Unity Catalog).
- **Preview**: Fabric IQ workload (announced Ignite 2025); Eventhouse migration tooling for Synapse Data Explorer.

## Related products

- [[Microsoft Azure]] — Fabric's billing and tenancy umbrella; F-SKUs are Azure-billed.
- [[Power BI]] — historical capacity surface, now a Fabric workload.
- [[Azure Data Lake Storage]] — OneLake is built on ADLS Gen2 under the hood.
- [[Azure SQL]] — auto-mirrors into OneLake; Fabric SQL Database is the in-Fabric counterpart.
- [[Azure Cosmos DB]] — auto-mirroring source for OneLake.
- [[Azure Database for PostgreSQL]] — Flexible Server auto-mirroring source for OneLake.
- [[Azure Synapse Analytics]] — predecessor; Synapse workspaces migrate to Fabric workloads.
- [[Microsoft Purview Data Governance]] — built-in governance layer for Fabric assets.
- [[Microsoft Entra ID]] — identity layer for Fabric access and cross-tenant data sharing.

## External links

- [Microsoft Fabric documentation](https://learn.microsoft.com/en-us/fabric/)
- [Fabric overview (current workloads)](https://learn.microsoft.com/en-us/fabric/fundamentals/microsoft-fabric-overview)
- [Fabric pricing](https://azure.microsoft.com/en-us/pricing/details/microsoft-fabric/)
- [OneLake shortcuts](https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcuts)
