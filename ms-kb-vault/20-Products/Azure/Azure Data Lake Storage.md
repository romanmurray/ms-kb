---
type: product
suite: Azure
category: storage
pillars: [Azure]
deployment-model: [cloud]
aliases: [ADLS, ADLS Gen2, Data Lake Storage, Azure Data Lake Storage Gen2]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure Storage]]"
  - "[[Microsoft Fabric]]"
  - "[[Azure Synapse Analytics]]"
  - "[[Azure Reservations]]"
  - "[[Azure SQL]]"
  - "[[Azure Cosmos DB]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Microsoft Purview Data Governance]]"
  - "[[Microsoft Purview Data Loss Prevention]]"
  - "[[Azure Monitor]]"
  - "[[Microsoft Entra ID]]"
  - "[[Azure Virtual Network]]"
tags: [product, azure, storage, data, analytics]
url: https://learn.microsoft.com/en-us/azure/storage/blobs/data-lake-storage-introduction
---

# Azure Data Lake Storage

> **Hierarchical-namespace blob storage optimized for analytics.** A feature of [[Azure Storage|Azure Blob Storage]] — **same underlying service**, billed the same way, just with a toggle enabled at account-creation time (**"Hierarchical namespace" = enabled**) that adds POSIX-style directories, atomic directory operations (fast renames, recursive deletes), and POSIX-style ACLs alongside the standard Azure RBAC model. **ADLS Gen2 is the analytics buyer's entry point** to Azure Storage — [[Microsoft Fabric]] OneLake, [[Azure Synapse Analytics]], Azure Databricks, HDInsight, Spark, Hadoop, and Presto/Trino all treat ADLS as the canonical data lake target. The "Gen2" suffix is a historical artifact (Gen1 was a separate product, deprecated); new ADLS = ADLS Gen2 = hierarchical-namespace blob. Priced per-GB-month × access tier (Hot / Cool / Cold / Archive) + per-transaction + outbound egress.

## What it is

ADLS Gen2 is **Azure Blob Storage with a hierarchical namespace**. Under the hood: a storage account with the **"Hierarchical namespace"** option enabled at creation. This is a **one-time, irreversible** decision — non-HNS accounts can't be migrated to HNS in-place (only rebuild + recopy). The same storage account hosts blob containers + ADLS filesystems interchangeably — the APIs just see different metadata shapes.

### What hierarchical namespace adds

- **POSIX-style directories** — `/data/year=2026/month=04/` behaves like a real directory, not a prefix-flavored name. Listing, renaming, deleting are **O(directory size)**, not O(account size).
- **Atomic directory operations** — rename a 10 TB partition directory in constant time; delete a multi-million-file directory in a single operation. On flat Blob, these are file-by-file scans that don't finish in any reasonable time.
- **POSIX-style ACLs** — per-directory + per-file Unix-style `owner/group/other/read/write/execute` alongside Azure RBAC. Required for Hadoop / Spark job compatibility and fine-grained data-lake access control.
- **Analytics-engine compatibility** — ADLS-specific driver paths (`abfss://`) are the canonical way Spark, Hive, Presto, Trino, Synapse, Fabric, and Databricks access Azure data lakes. Using plain Blob driver paths (`wasb://`) for analytics is deprecated and slower.

Everything else (tiers, redundancy, encryption, Entra RBAC, private endpoints, networking, lifecycle policies) is inherited from Blob Storage. **ADLS is not a separate product — it's a configuration of Blob Storage.**

### Access tiers

- **Hot** — frequently accessed data; higher storage cost, lower access cost. Working data lake, active analytics datasets.
- **Cool** *(30-day minimum retention billed)* — infrequently accessed; lower storage cost, higher access cost. Recent historical data, backup staging.
- **Cold** *(90-day minimum retention billed)* — rarely accessed; even lower storage cost, higher retrieval cost.
- **Archive** *(180-day minimum retention billed; rehydration up to 15 hours)* — offline; cheapest per-GB. Long-term retention, compliance archives, log history.

**128 KiB minimum billable object size** on Cool / Cold / Archive tiers begins **July 1, 2026** for new storage accounts (and July 1, 2027 for all accounts). Objects below 128 KiB on cooler tiers are billed as 128 KiB. Hot tier is unaffected. Pack small objects before tiering, or use **Smart tier** to auto-keep small objects on Hot.

**Lifecycle management policies** (rule-based) and **Smart tier** (automatic, usage-pattern-driven) move blobs between tiers. **The single highest-impact cost lever on ADLS** — see VAR positioning.

### Redundancy options

- **LRS** (Locally Redundant Storage) — 3 copies in one datacenter. Cheapest; sufficient where regional redundancy isn't required.
- **ZRS** (Zone Redundant Storage) — 3 copies across 3 AZs in one region. Resilient to zone failure.
- **GRS** (Geo Redundant Storage) — LRS + async replica in paired secondary region.
- **GZRS** (Geo-Zone Redundant) — ZRS + async replica in paired region. Production default in AZ-enabled regions.
- **RA-GRS / RA-GZRS** — read-access to the secondary. Useful for read-scale-out and cross-region DR.

### Integrated features (status-tagged)

- **[[Microsoft Entra ID]] RBAC** — storage account + container + directory-scoped roles. *GA today.*
- **POSIX ACLs** — directory-scoped and file-scoped Unix-style ACLs alongside RBAC. *GA today (ADLS-enabled accounts only).*
- **Customer-managed keys (CMK)** — BYOK via Azure Key Vault for at-rest encryption. *GA today.*
- **Private endpoints + VNet service endpoints** — eliminate public internet exposure. *GA today.*
- **Blob versioning + soft delete + immutability policies** — data-protection + ransomware-recovery features. *GA today.*
- **Lifecycle management policies** — auto-tier + auto-delete based on age / last-access. *GA today.*
- **Object replication** — async replication between storage accounts in any regions. *GA today.*
- **SFTP endpoint** — native SFTP server on the storage account for legacy SFTP workloads. *GA today.*
- **NFS v3 endpoint** — POSIX-NFS access for HPC / legacy workloads. *GA today.*
- **[[Microsoft Fabric]] OneLake shortcuts** — OneLake can shortcut into existing ADLS directories, exposing them as Fabric workloads without copy. *GA today.*
- **Delta Lake + Iceberg format support** — the open table formats most analytics engines write land on ADLS. Microsoft's bet: OneLake defaults to Delta Parquet; Iceberg interop is expanding (2025-2026). *Delta Parquet GA; Iceberg interop evolving — verify current state at write time.*
- **[[Microsoft Defender for Cloud]] Defender for Storage** — malware scanning on upload, anomaly detection. *GA today.*
- **[[Microsoft Purview Data Governance|Purview Unified Catalog]]** — ADLS scanning + lineage. *GA today.*

## Pricing model

**Per-GB-month × tier + per-transaction + outbound egress + optional data-redundancy + optional services overlay (Defender, lifecycle, object replication).**

### What meters

- **Capacity (per-GB-month)** — differs by tier (Hot > Cool > Cold > Archive) and by redundancy (LRS < ZRS < GRS < GZRS < RA-GRS < RA-GZRS).
- **Transactions** — reads / writes / list / metadata operations. Per-10,000-transactions pricing; differs by tier (Cool/Cold/Archive charge more per transaction to discourage frequent access).
- **Outbound data transfer** — per-GB egress after the 100 GB/month free tier. Region-to-region transfer and internet egress are the two meters; intra-region transfers are free.
- **Archive retrieval** — per-GB rehydration fee + hours-to-days latency (standard vs high-priority rehydration).
- **Minimum retention** — Cool / Cold / Archive have minimum-retention billing (30 / 90 / 180 days); early deletion incurs the remaining-retention charge.
- **Defender for Storage** — per-account/month add-on + per-malware-scan fee.
- **Object replication** — egress-equivalent pricing on cross-account replication traffic.

### Commercial levers

- **Lifecycle management policies** — **the single largest ADLS cost lever**. Auto-tier from Hot → Cool after 30-90 days unaccessed; Hot → Cold after 180 days; Cold → Archive after 1-2 years. Most raw-data lakes have 80%+ of their volume in data that hasn't been read in months — tiering reduces storage cost by 50-80% on those volumes.
- **[[Azure Reservations]] — Reserved Capacity for Azure Storage** — 1-year or 3-year commitments on storage capacity (per TB-month). ~20-38% off PAYG. Applies to ADLS Gen2 accounts. Lower discount than compute Reservations, but still material on multi-PB data lakes.
- **Tier choice at write time** — write directly to Cool or Cold for data that won't be accessed frequently. Avoid the "write to Hot, auto-tier later" pattern when the access pattern is known in advance.
- **LRS vs ZRS vs GRS** — most data-lake workloads don't need GRS (geo-replication). LRS or ZRS suffices for re-computable derived data; save GRS for source-of-truth data. On a 500 TB data lake, downgrading redundancy where appropriate can save ~25% of storage cost.
- **Archive tier for compliance retention** — legal / regulatory retention data belongs on Archive. 180-day minimum retention, hours-to-days retrieval, cheapest per-GB.
- **Soft delete + versioning review** — enabled blindly, these accumulate old versions + deleted blobs at Hot-tier pricing. Tune retention windows to the actual recovery requirement; archive old versions aggressively.
- **Transaction-cost awareness on analytics workloads** — Cool / Cold / Archive charge more per transaction. Frequent-read workloads should stay on Hot; moving them down-tier to "save money" can cost more in transactions than it saves in capacity.

### Sizing estimates

A small data lake (10 TB Hot LRS, moderate transaction volume) runs ~$230/month PAYG; with GZRS redundancy, ~$600/month. Large data lake (1 PB, mix of Hot 100 TB + Cool 300 TB + Cold 400 TB + Archive 200 TB, LRS) runs ~$10,000-15,000/month depending on transaction patterns. Archive rehydration can be a meaningful one-time cost during audits or investigations. **Don't quote ADLS $/month without modeling tier distribution + transaction volume + redundancy** — the spread across tiers is the variable that matters. TODO: reusable ADLS sizing worksheet.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure Data Lake Storage Gen2** (this note) | Blob Storage with hierarchical namespace enabled — analytics-optimized | Plain Blob Storage | Same product; just the HNS toggle flipped. HNS can't be enabled in-place on an existing account — decision at account creation. ADLS is the default for analytics workloads; plain Blob is the default for everything else. |
| **Azure Data Lake Storage Gen1** | Older, separate product | ADLS Gen2 | Gen1 is deprecated; existing Gen1 accounts are on a migration path to Gen2. Gen2 is the only new-deployment option. "ADLS" today means Gen2. |
| **[[Azure Storage]] / Blob Storage** | Object storage without HNS | ADLS Gen2 | Plain Blob is the object-store for non-analytics workloads (app uploads, backups, static content, VM disks via backing store). ADLS adds HNS + POSIX ACLs for analytics engines. Choose based on who the consumer is. |
| **Azure Files** | Managed SMB / NFS file shares | ADLS Gen2 | Azure Files serves **file-server** workloads — SMB / NFS mount, drive-letter access, Windows file-server migrations. ADLS serves **data-lake** workloads — analytics engines reading Parquet / Delta / CSV at scale. Completely different access patterns. |
| **[[Microsoft Fabric]] OneLake** | Fabric's logical data lake | ADLS Gen2 | OneLake is a **logical abstraction** over ADLS; physically backed by ADLS under Microsoft's tenant-level storage, with Fabric-specific namespace conventions. Customers adopting Fabric don't manage ADLS accounts for OneLake directly — Fabric does. For customers with existing ADLS data, **OneLake shortcuts** expose ADLS directories as Fabric workloads without copy. |
| **AWS S3 / AWS S3 Tables** | Competing object storage on AWS | ADLS Gen2 | S3 is the dominant object storage in the market; ADLS is the Azure equivalent + HNS. Feature parity is close; choice mostly follows cloud provider. See VAR positioning. |
| **Google Cloud Storage** | Competing object storage on GCP | ADLS Gen2 | Comparable; GCS wins in Google-data-platform accounts. |
| **Databricks Delta Lake / Iceberg on any object store** | Table formats on top of object storage | ADLS Gen2 | Delta Lake and Iceberg are **formats**, not storage services. They live **on** ADLS (or S3, or GCS). Fabric OneLake defaults to Delta Parquet. Databricks can write Delta on any of these. Don't conflate format with storage. |

**Rule of thumb:** Enable hierarchical namespace at account creation for any workload an analytics engine reads (Fabric, Synapse, Databricks, HDInsight, Spark, Presto, Trino, Snowflake external tables). Don't enable HNS for workloads that are purely app-uploads, backups, or static-content — plain Blob is simpler and the same price.

## Where it surfaces

- **Azure portal** → Storage accounts (same UI as plain Blob; HNS surface is the Data Lake filesystem browser). *GA.*
- **Azure CLI** — `az storage fs`, `az storage fs directory`, `az storage fs file` for HNS-aware operations; `az storage blob` works too. *GA.*
- **Azure Storage Explorer** — cross-platform desktop UI for all storage account types. *GA.*
- **AzCopy** — high-throughput bulk-copy tool; supports ADLS filesystem semantics. *GA.*
- **Python / .NET / Java SDKs** — `azure-storage-file-datalake` client libraries (distinct from blob clients for HNS-aware code). *GA.*
- **Bicep / ARM / Terraform** — `Microsoft.Storage/storageAccounts/*` with `isHnsEnabled: true`. *GA.*
- **[[Microsoft Fabric]] OneLake shortcuts** — create shortcuts into existing ADLS directories; exposes data in Fabric without copy. *GA today.*
- **Analytics engine drivers** — `abfss://` URL scheme used by Spark, Hadoop, Synapse, Databricks, Presto, Trino. *GA.*
- **[[Microsoft Defender for Cloud]] / Defender portal** — Defender for Storage alerts + malware scanning. *GA.*
- **[[Microsoft Purview Data Governance|Purview Unified Catalog]]** — ADLS scanning + lineage. *GA today.*

## Recommended companions

- **Lifecycle management policies** — configure at account creation. Single highest cost-impact action on any ADLS deployment.
- **[[Azure Reservations]] — Reserved Capacity for Storage** — on every steady-state multi-TB ADLS deployment.
- **[[Microsoft Defender for Cloud]] + Defender for Storage** — malware scanning + anomalous-access detection. Ransomware posture for data lakes.
- **[[Microsoft Purview Data Governance]] (Unified Catalog)** — catalog the data lake; lineage into downstream analytics. Near-mandatory for governed estates.
- **[[Microsoft Purview Data Loss Prevention]]** — sensitivity classification and protection on sensitive data-lake content.
- **[[Microsoft Entra ID]] RBAC + POSIX ACLs** — principle-of-least-privilege access. Entra RBAC at container / directory level + ACLs for fine-grained access within directories.
- **Azure Key Vault + CMK** — BYOK for regulated-industry workloads.
- **[[Microsoft Fabric]] OneLake shortcuts** — on every Fabric-adjacent deal; avoid duplicate copies of data.
- **Private endpoints + [[Azure Virtual Network]]** — production-hardening; eliminates public exposure.
- **Immutability policies + soft delete + versioning** — ransomware + compliance posture.
- **[[Azure Monitor]] diagnostic logs** — access auditing + retention for compliance.

## VAR positioning

- **Lifecycle management policies are the dominant ADLS cost lever.** Most raw data lakes grow indefinitely, and most data past 6-12 months isn't actively read. **Auto-tiering Hot → Cool → Cold → Archive reduces multi-PB data-lake storage cost by 50-80% on the aged portion.** This is the single most impactful optimization services deliverable on an existing ADLS account. Pair with a data-retention policy conversation — customers often keep data longer than they need because deletion hasn't been scheduled.
- **ADLS is the foundation under OneLake — every Fabric deal lands here.** When a customer adopts [[Microsoft Fabric]], OneLake's physical storage is ADLS under Microsoft's tenant management. Customers with existing ADLS data can use **OneLake shortcuts** to expose directories into Fabric without copy — eliminates the data-duplication objection. On any Fabric deal where the customer has existing ADLS investment, shortcuts are the first integration conversation.
- **Hierarchical namespace is a one-way door at account creation — steer customers correctly.** The most common ADLS deployment mistake: customers create a plain Blob account, put analytics data in it, then discover they need HNS for Spark / Fabric performance. Migration is **rebuild + recopy**, not a toggle. **On any new storage-account decision for a customer planning analytics workloads, enable HNS.** The cost is identical; the upgrade path if HNS is off is painful.
- **Defender for Storage is the ransomware attach.** Data lakes are attractive ransomware targets — high-value data, often high-privilege service principals. Defender for Storage catches anomalous access + file-hash-based malware detection on uploads. Per-account/month pricing in the $10-50 range plus per-scan fees; usually the cheapest security investment on a data-lake deployment and the one customers regret omitting after an incident.
- **Purview Unified Catalog on every governed estate.** ADLS without a catalog becomes a data swamp within 12-24 months. Purview Data Governance + lineage into downstream Fabric / Synapse / Databricks workloads is what keeps it a lake. Attach Purview in any data-lake deployment above 10 TB or any environment with multiple consuming teams.
- **Redundancy-tier tuning is an underused lever.** Many customers default to GRS / GZRS out of risk-aversion, then pay 2× for redundancy they don't need on re-computable derived data. **Rule of thumb: source-of-truth data on GZRS or GRS; derived / re-computable data on ZRS or LRS.** Audit existing accounts for mismatched redundancy — typically 15-25% savings on multi-PB accounts.
- **Data residency / sovereignty via region selection + CMK.** Storage account region = data residency; CMK in Key Vault for at-rest encryption compliance. For strict sovereign workloads, Microsoft Cloud for Sovereignty + sovereign region sets.
- **Reserved Capacity for steady-state lakes.** 1-year or 3-year per-TB-month Reservations; ~20-38% discount. Lower discount than compute Reservations but applies to the entire account capacity. Worth modeling on every multi-PB estate.
- **Transaction costs are the non-obvious line item.** Cool / Cold / Archive tiers charge more per transaction to discourage frequent access. **Tier choice is a balance of capacity-cost vs transaction-cost.** Before auto-tiering infrequently-read data to Cold, verify it's not actually read frequently — the transaction cost can exceed the capacity savings. Enable storage analytics logging, audit access patterns, then tune.
- **NFS v3 + SFTP endpoints unlock legacy-workload migration.** Customers with NFS-native HPC workloads or SFTP-based partner data exchange can run directly on ADLS without app changes. Niche but high-impact on the deals where they apply.
- **Competitive landscape:**
  - **AWS S3 + S3 Tables** — the market leader in object storage; S3 Tables adds Iceberg-native table support for analytics. Wins in AWS-shop accounts. Close feature parity with ADLS; differentiation is ecosystem integration + pricing.
  - **Google Cloud Storage** — comparable object storage; wins in Google-data-platform accounts. Narrower market share.
  - **Cloudflare R2** — zero-egress object storage; novel pricing lever for egress-heavy workloads. Narrow enterprise adoption; worth noting when customers complain about Azure / AWS egress costs.
  - **Backblaze B2** — budget object storage; small-shop / startup adoption.
  - **On-prem object storage (NetApp, PureStorage, VAST Data, MinIO)** — customers with existing investments may use on-prem object as a data-lake layer with Azure analytics reading via private connectivity. Rarely net-new; common in hybrid scenarios.
  - **Databricks-managed storage (Unity Catalog managed locations)** — Databricks customers sometimes use Databricks-managed storage paths that abstract the underlying cloud storage. Still ADLS underneath on Azure; operational control sits with Databricks.
- **Positioning vs those competitors:** ADLS wins in Azure-shop accounts on **tenant-native integration** (Entra RBAC + Fabric OneLake + Synapse + Purview without cross-cloud stitching), **HNS performance** on analytics engines vs flat S3 (atomic directory ops, O(dir) listing), **Fabric OneLake as the unified-analytics surface** (S3 has no equivalent single-vendor unified-analytics play), and **Microsoft-channel contract + Reservations**. **Where Azure loses:** AWS-shop accounts with strong S3 incumbency + data gravity, cost-sensitive customers where Cloudflare R2's zero-egress flips the math, and specific workload requirements where S3's broader third-party ecosystem has more mature integrations.
- **Don't quote ADLS for non-analytics workloads.** App-uploads, backups, static-content, VM disks — those belong on plain Blob Storage ([[Azure Storage]]). Enabling HNS has no cost downside but also no benefit for those workloads, and the mental-model distinction helps customers keep their storage architecture clean. **Rule: who's consuming this data? If an analytics engine, ADLS. Otherwise, plain Blob.**

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure Storage]] — umbrella (ADLS is Blob Storage with HNS enabled); see for non-analytics storage workloads
- [[Microsoft Fabric]] — OneLake physically backed by ADLS; shortcuts into existing ADLS
- [[Azure Synapse Analytics]] — legacy analytics over ADLS; succeeded by Fabric
- [[Azure Reservations]] — Reserved Capacity for Storage
- [[Azure SQL]] — Mirroring into OneLake (which lives on ADLS)
- [[Azure Cosmos DB]] — Mirroring into OneLake
- [[Microsoft Defender for Cloud]] — Defender for Storage; malware + anomaly detection
- [[Microsoft Purview Data Governance]] — Unified Catalog + lineage for data lake estates
- [[Microsoft Purview Data Loss Prevention]] — sensitivity classification on data-lake content
- [[Azure Monitor]] — diagnostic logs for access auditing
- [[Microsoft Entra ID]] — RBAC + POSIX ACLs
- [[Azure Virtual Network]] — private endpoints, VNet service endpoints

## External links

- [Azure Data Lake Storage Gen2 introduction (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/storage/blobs/data-lake-storage-introduction)
- [ADLS Gen2 pricing (via Blob Storage pricing)](https://azure.microsoft.com/en-us/pricing/details/storage/data-lake/)
- [Blob lifecycle management](https://learn.microsoft.com/en-us/azure/storage/blobs/lifecycle-management-overview)
- [OneLake shortcuts to ADLS](https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcuts)
- [Gen1 → Gen2 migration guidance](https://learn.microsoft.com/en-us/azure/storage/blobs/data-lake-storage-migrate-gen1-to-gen2)
