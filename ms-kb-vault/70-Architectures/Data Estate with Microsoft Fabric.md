---
type: architecture
deployment-model: [cloud]
aliases: [Fabric Architecture]
uses-products:
  - "[[Microsoft Fabric]]"
  - "[[Power BI]]"
  - "[[Azure Synapse Analytics]]"
  - "[[Azure Data Lake Storage]]"
suggested-licenses:
  - "[[Fabric F-SKUs]]"
  - "[[Power BI Pro]]"
  - "[[Power BI Premium Per User]]"
tags: [architecture, data, fabric, analytics]
url: https://learn.microsoft.com/en-us/fabric/
---

# Data Estate with Microsoft Fabric

> Unified SaaS analytics: ingest → store (OneLake) → engineer → analyze → BI. Replaces stitched Synapse + ADF + Power BI Premium.

## Components

- [[Microsoft Fabric]] — umbrella SaaS, capacity-licensed
- OneLake — single tenant-wide Delta Lake storage
- Lakehouse / Warehouse / KQL DB / Eventhouse — workload-specific compute over OneLake
- Data Factory — pipelines and dataflows
- [[Power BI]] — built-in semantic models and reports
- Real-Time Intelligence — streaming + Eventhouse + activator
- Copilot in Fabric — natural-language authoring across workloads

## Pillars

- **Ingest:** Data Factory pipelines, Mirroring (zero-copy from operational DBs), Eventstreams
- **Store:** OneLake (Delta Parquet, single copy across workloads)
- **Engineer / warehouse:** Lakehouse (Spark) and Warehouse (T-SQL)
- **Analyze:** semantic models, Direct Lake mode, Copilot
- **Operationalize:** Activator (real-time triggers), notebooks, deployment pipelines

## Suggested licensing

- 🎫 [[Fabric F-SKUs]] (F2 → F2048) — capacity tier sized to peak compute. Annual reservation saves ~40% vs. pay-as-you-go.
- 🎫 [[Power BI Pro]] for individual report sharing — **not required at F64+** (Fabric capacity F64 and above grants viewer-free Pro consumption).
- 🎫 [[Power BI Premium Per User]] as a per-seat alternative when capacity isn't justified.

## Replaces / consolidates

- [[Azure Synapse Analytics]] — Synapse workspaces subsumed; new builds default to Fabric
- [[Azure Data Lake Storage]] — OneLake replaces ADLS for analytics workloads (ADLS retains other roles)
- Standalone [[Power BI Premium Per Capacity]] — legacy P-SKUs retiring; F64 = P1, F128 = P2, F256 = P3

## External links

- [Fabric docs](https://learn.microsoft.com/en-us/fabric/)
- [Fabric capacity planning](https://learn.microsoft.com/en-us/fabric/enterprise/plan-capacity)
