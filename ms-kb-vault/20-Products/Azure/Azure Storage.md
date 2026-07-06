---
type: product
suite: Azure
category: storage
pillars: [Azure]
deployment-model: [cloud]
aliases: [Azure Storage, Azure Storage platform, Storage account]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure Data Lake Storage]]"
  - "[[Azure Virtual Machines]]"
  - "[[Azure Reservations]]"
  - "[[Microsoft Fabric]]"
  - "[[Azure Cosmos DB]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Microsoft Purview Data Governance]]"
  - "[[Microsoft Purview Data Loss Prevention]]"
  - "[[Azure Monitor]]"
  - "[[Microsoft Entra ID]]"
  - "[[Azure Virtual Network]]"
tags: [product, azure, storage, umbrella]
url: https://learn.microsoft.com/en-us/azure/storage/
---

# Azure Storage

> **Umbrella brand for Microsoft's core durable-storage primitives on Azure.** Not a single product — a family of related services sharing a common **storage account** abstraction (networking, Entra RBAC, encryption, redundancy tiering, private endpoints) with distinct APIs + pricing per sub-service: **Azure Blob Storage** (object storage — unstructured data), **[[Azure Data Lake Storage|Azure Data Lake Storage Gen2]]** (Blob with hierarchical namespace, analytics-optimized — covered separately), **Azure Files** (managed SMB / NFS file shares), **Azure Disks** (managed block storage for VMs), **Azure Queue Storage** (simple FIFO messaging — legacy primitive), and **Azure Table Storage** (key-value tables — legacy primitive, Cosmos DB for Table is the upgrade path). **Azure Storage is the most-used service on Azure** — nearly every other Azure service has a storage-account dependency (VM disks, Backup, Site Recovery, Function Apps, Logic Apps, Container Registry, diagnostic logs, Fabric OneLake's physical backing). When a customer says "Azure Storage," first job is to pin down **which sub-service** they mean.

## What it is

The Azure Storage platform provides **durable, highly available storage primitives** behind a single storage-account abstraction. Customers create a **storage account** (Microsoft.Storage/storageAccounts) and get access to one or more of the sub-services on it. Networking, identity (Entra RBAC), encryption (at-rest + in-transit), redundancy (LRS / ZRS / GRS / GZRS / RA-GRS / RA-GZRS), private endpoints, firewall rules, and diagnostic logging are **shared** across the sub-services on a given account.

**Azure Disks** is technically a separate resource provider (`Microsoft.Compute/disks` — managed disks) but is conventionally grouped under "Azure Storage" because it consumes the same underlying block-storage infrastructure and is billed + managed similarly. This note covers it alongside the other storage primitives.

### The six sub-services — where each is the right answer

| Sub-service | What it is | Right answer for | Pricing anchor |
|---|---|---|---|
| **Azure Blob Storage** | Object storage for unstructured data | App uploads, backups, static web content, big-data source files, VM backing (internal), Azure Backup / Site Recovery staging | Per-GB-month × tier (Hot/Cool/Cold/Archive) × redundancy + per-transaction + egress |
| **[[Azure Data Lake Storage\|Azure Data Lake Storage Gen2]]** | Blob Storage with **hierarchical namespace enabled** — analytics-optimized | Any workload an analytics engine reads (Fabric OneLake, Synapse, Databricks, HDInsight, Spark, Presto/Trino) | Same as Blob; HNS toggle is free — see [[Azure Data Lake Storage]] note |
| **Azure Files** | Managed SMB 3.x / NFS v4.1 file shares | Windows / Linux file-server migrations, lift-and-shift file workloads, [[Azure Virtual Desktop]] user profile disks, app configuration shares | Per-GB-month × tier (Premium / Transaction-Optimized / Hot / Cool) × redundancy + per-transaction |
| **Azure Disks** (managed disks) | Block storage for VMs | [[Azure Virtual Machines]] OS + data disks | Per-disk-month × tier (Ultra / Premium SSD v2 / Premium / Standard SSD / Standard HDD) × provisioned IOPS/throughput |
| **Azure Queue Storage** | Simple FIFO message queue, 64 KB messages, 7-day retention max | Legacy .NET patterns, low-throughput job queues, simple decoupling — **Service Bus is the modern default for messaging** | Per-transaction + per-GB-month (messages in queue) |
| **Azure Table Storage** | Key-value NoSQL tables | Legacy .NET patterns — **[[Azure Cosmos DB]] for Table is the modern upgrade** | Per-GB-month + per-transaction |

> **On Queue and Table Storage:** Both are **first-generation Azure primitives** (circa 2010) and remain for backward compatibility. For new workloads, steer customers to **Azure Service Bus** (messaging) and **[[Azure Cosmos DB]] for Table** (table / key-value). Queue and Table Storage still serve existing code and will continue to be supported, but they aren't the recommendation for greenfield.

### What a storage account configures (shared across sub-services)

- **Account kind** — General Purpose v2 (the modern default; supports all sub-services), Premium Block Blob (high-IOPS blob), Premium File Shares (high-IOPS files), Premium Page Blob (specialized for VM disks in some scenarios). **Start with GPv2** unless a premium variant is specifically required.
- **Redundancy** — LRS (3 copies, one datacenter), ZRS (3 copies across zones), GRS (LRS + async secondary region), GZRS (ZRS + async secondary), RA-GRS / RA-GZRS (read-access to secondary).
- **Access tiers (Blob)** — Hot / Cool / Cold / Archive (per-blob or per-account default).
- **Encryption** — Microsoft-managed keys by default; customer-managed keys (CMK) via Azure Key Vault optional.
- **Identity** — Shared keys (legacy; discourage), SAS tokens (time-limited delegated access), and **[[Microsoft Entra ID]] RBAC** (modern default). Some scenarios require AD-DS or Entra-DS for file-share auth.
- **Networking** — public endpoint (default), firewall rules by IP / VNet service endpoint, or private endpoint (best practice for production).
- **Data protection** — soft delete, versioning, immutability policies, point-in-time restore (Blob).

### Integrated features (status-tagged)

- **[[Microsoft Entra ID]] RBAC** — account + container + file-share + blob-directory scoped roles. *GA today.*
- **Customer-managed keys (CMK)** — BYOK via Key Vault for at-rest encryption. *GA today.*
- **Private endpoints** — eliminate public-endpoint exposure. *GA today (per sub-service).*
- **[[Microsoft Defender for Cloud]] Defender for Storage** — malware scanning on upload + anomalous-access detection. *GA today.*
- **Lifecycle management policies (Blob)** — rule-based auto-tier + auto-delete by age or last-access. *GA today.*
- **Smart tier (Blob)** — automatic, usage-pattern-driven movement between Hot / Cool / Cold without manual policy authoring; keeps small (<128 KiB) objects on Hot to avoid the cooler-tier minimum-billable size. *GA today.*
- **128 KiB minimum billable object size on cooler tiers (Blob + ADLS)** — objects below 128 KiB on Cool / Cold / Archive are billed as 128 KiB. **Effective July 1, 2026 for new storage accounts; July 1, 2027 for all accounts.** Hot tier unaffected.
- **Object replication (Blob)** — async replication between storage accounts. *GA today.*
- **Immutability policies (Blob + Files)** — WORM compliance for regulatory workloads. *GA today.*
- **SFTP endpoint (Blob + ADLS)** — native SFTP server on a storage account. *GA today.*
- **NFS v3 endpoint (Blob + ADLS)** — POSIX-NFS access on blob containers. *GA today.*
- **Azure File Sync** — tiered hybrid SMB cache (on-prem Windows Server + cloud Azure Files). *GA today.*
- **Azure Backup integration** — storage account backup for Blob + Files; snapshot orchestration for Disks. *GA today.*
- **[[Microsoft Purview Data Governance|Purview Unified Catalog]]** — scanning + lineage (primarily Blob + ADLS; Files + Tables coverage is evolving). *GA today (Blob + ADLS).*

## Portfolio

### Services by workload pillar

| Pillar | Sub-service | Primary use case | Pricing anchor |
|---|---|---|---|
| **Apps & unstructured data** | **Azure Blob Storage** | Static content, app uploads, backups, big-data source files, diagnostic log archives | Per-GB-month × tier × redundancy + transactions + egress |
| **Analytics data lake** | **[[Azure Data Lake Storage]]** *(Blob + HNS)* | Data-lake foundation for Fabric / Synapse / Databricks / Spark / Hadoop | Same as Blob; HNS toggle is free — analytics buyer's entry point |
| **File shares** | **Azure Files** | Windows / Linux SMB / NFS shares, file-server migrations, [[Azure Virtual Desktop]] profiles | Per-GB-month × tier × redundancy + transactions |
| **Block storage** | **Azure Disks** *(managed disks)* | VM OS + data disks | Per-disk-month × tier × provisioned IOPS/throughput |
| **Legacy messaging** | **Azure Queue Storage** | Simple FIFO messaging (legacy); Service Bus is the modern default | Per-transaction + per-GB stored |
| **Legacy key-value** | **Azure Table Storage** | Key-value storage (legacy); Cosmos DB for Table is the modern upgrade | Per-GB-month + per-transaction |

### Sub-services with adjacent-product upgrade paths

| Legacy primitive | Modern upgrade | When to migrate |
|---|---|---|
| **Azure Table Storage** | **[[Azure Cosmos DB]] for Table** — same API, ms-latency, global distribution, SLA | When latency / SLA / global distribution matter; Cosmos for Table is a drop-in for most Table Storage workloads |
| **Azure Queue Storage** | **Azure Service Bus** — richer semantics (topics, subscriptions, sessions, dead-letter, transactions) | For anything beyond trivial decoupling; Service Bus is the modern Azure messaging default. *Service Bus wikilink resolves as stub pending a later batch.* |
| **Azure Files (standard)** | **Azure Files Premium** — SSD-backed, lower latency | When application latency requirements exceed standard tier |
| **Azure Disks (Premium SSD v1)** | **Azure Disks (Premium SSD v2)** — configurable IOPS + throughput per-disk | Most new VM workloads; v2 is the current-generation premium SSD |

## Cost model

Azure Storage isn't one price line — **each sub-service bills differently**. Customers evaluating "what will Azure Storage cost us" need to enumerate sub-services in scope and model each.

### Pricing paths per sub-service

- **Blob Storage** — per-GB-month × tier (Hot / Cool / Cold / Archive) × redundancy (LRS < ZRS < GRS < GZRS < RA-*) + per-10k-transactions (differs by tier) + outbound egress. Minimum-retention billing on Cool (30 days), Cold (90 days), Archive (180 days).
- **[[Azure Data Lake Storage]]** (Blob + HNS) — same as Blob Storage. HNS is free; no premium.
- **Azure Files** — per-GB-month × tier (Premium on SSD / Transaction-Optimized / Hot / Cool) × redundancy + per-transaction. File shares on Premium have **provisioned capacity + provisioned IOPS** (pre-purchase); standard tiers are pay-per-GB.
- **Azure Disks** — per-disk-month based on disk SKU + size; Ultra Disk and Premium SSD v2 have **provisioned IOPS + throughput** meters on top of capacity; Premium / Standard SSD / Standard HDD have bundled performance.
- **Azure Queue Storage** — per-transaction + per-GB-month for stored messages.
- **Azure Table Storage** — per-GB-month + per-transaction.

### Cross-cutting cost levers

- **Lifecycle management policies (Blob + ADLS)** — auto-tier Hot → Cool → Cold → Archive by age; **the single largest cost lever on any multi-TB Blob / ADLS deployment**. Typical savings 50-80% on aged data.
- **[[Azure Reservations]] — Reserved Capacity for Storage** — 1-year or 3-year per-TB-month commitments on Blob storage + Files provisioned capacity. ~20-38% off PAYG. Applies to capacity, not transactions or egress. On every steady-state multi-TB deployment.
- **Redundancy-tier tuning** — LRS for re-computable / derived data; GZRS for source-of-truth data. Auditing existing accounts for mismatched redundancy typically saves 15-25% on multi-PB accounts.
- **Premium tier sizing** — Azure Files Premium and Azure Disks Ultra charge for provisioned IOPS + capacity. Over-provisioning is common; right-size to actual observed IOPS.
- **Egress minimization** — inbound free; outbound egress meters. Co-locate compute + storage in the same region; use private endpoints + peering instead of internet-routed paths.
- **Defender for Storage scope** — per-account/month + per-malware-scan. On accounts with many uploads, malware scanning can add up — tune scope to production-writable accounts, not every storage account in the subscription.
- **Transaction-cost awareness** — Cool / Cold / Archive tiers have higher per-transaction costs. Frequent-read workloads should stay on Hot even if the data looks "old."

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure Storage** (this note) | Umbrella for six sub-services | Any one sub-service | "Azure Storage" isn't one product. First job on any Azure Storage conversation: pin down the sub-service. |
| **Azure Blob Storage** | Object storage for unstructured data | [[Azure Data Lake Storage]] | Blob is object storage with a flat namespace (prefixes, no real directories). ADLS is Blob with hierarchical namespace enabled — same product, different namespace model. For analytics workloads, enable HNS (= ADLS); for general unstructured storage, leave HNS off (= plain Blob). |
| **[[Azure Data Lake Storage]]** | Analytics-optimized Blob variant | Azure Blob Storage | See ADLS note. HNS enabled → ADLS; HNS disabled → plain Blob. One-way decision at account creation. |
| **Azure Files** | Managed SMB / NFS file shares | Azure Blob Storage | Files is for **file-server** workloads (SMB drive-letter mounts, NFS mounts, lift-and-shift of on-prem file servers). Blob is for **object** workloads (apps calling REST APIs with large opaque blobs). Don't use Blob as a file share; don't use Files for object-storage workloads. |
| **Azure Files** | Managed file shares on Azure | Azure NetApp Files / Azure Elastic SAN | Azure Files is the standard managed file-share service. **Azure NetApp Files** is a higher-performance premium NAS service (NFS + SMB + dual-protocol) positioned for HPC, SAP HANA, and Oracle workloads. **Azure Elastic SAN** is a managed SAN (block + iSCSI). Different products, not covered in this note — noted here for disambiguation. |
| **Azure Disks** | Block storage for VMs | Azure Files | Disks = persistent block devices attached to a VM (the OS sees a disk). Files = network file shares mounted over SMB/NFS. Different access model; choose based on application's storage interface requirement. |
| **Azure Queue Storage** | Simple FIFO message queue | Azure Service Bus | Queue Storage is the legacy primitive — limited semantics, 64 KB messages, simple FIFO. Service Bus is the modern messaging service — topics + subscriptions, sessions, dead-letter, transactions, larger messages. **For anything beyond trivial decoupling, Service Bus.** |
| **Azure Queue Storage** | In-cloud simple queue | Azure Event Hubs / Event Grid | Queue Storage is point-to-point FIFO. Event Hubs is high-throughput event streaming (Kafka-compatible). Event Grid is event-routing for system events. All different; choose based on messaging pattern. |
| **Azure Table Storage** | Key-value NoSQL table | [[Azure Cosmos DB]] for Table | Table Storage is the cheap legacy option; Cosmos DB for Table is the modern upgrade (ms-latency, SLA, global distribution, RU/s-priced). Same API surface. Customers running Table Storage should evaluate upgrading when latency / SLA / global reach matter. |
| **Azure Storage (all)** | Microsoft-managed storage on Azure | On-prem / self-managed storage | Customers sometimes evaluate Azure Storage against running their own NetApp / PureStorage / MinIO / Ceph on Azure IaaS. Managed Storage wins on TCO + operational burden in nearly every case; self-managed exists for edge scenarios (specific enterprise-storage feature parity, ISV appliance requirements). |
| **AWS S3 / EFS / EBS / SQS / DynamoDB Table / FSx** | Competing AWS storage family | Azure Storage family | See VAR positioning. Sub-service-by-sub-service comparison: S3 ↔ Blob, EFS / FSx ↔ Files, EBS ↔ Disks, SQS ↔ Queue, DynamoDB ↔ Table (but DynamoDB is broader — use Cosmos DB, not Table Storage, for that comparison). |

**Rule of thumb:** Before quoting "Azure Storage," identify the sub-service by **who's consuming the data**:
- App with REST API calls → Blob Storage
- Analytics engine (Fabric / Synapse / Databricks / Spark) → ADLS Gen2
- File server migration / SMB share / NFS mount → Azure Files
- VM needing a disk → Azure Disks
- Simple FIFO decoupling → Azure Queue Storage *(or better, Service Bus)*
- Legacy key-value table → Azure Table Storage *(or better, Cosmos DB for Table)*

## Where it surfaces

- **Azure portal** → Storage accounts (primary admin UI for all sub-services). *GA.*
- **Azure Storage Explorer** — cross-platform desktop UI; browse all account types. *GA.*
- **AzCopy** — high-throughput bulk-copy CLI. *GA.*
- **Azure CLI** — `az storage account`, `az storage blob`, `az storage file`, `az storage queue`, `az storage table`, `az storage fs` (for HNS/ADLS) command families. *GA.*
- **Azure PowerShell** — `Az.Storage` module. *GA.*
- **SDKs** — first-party for .NET, Java, Python, Node, Go; per-sub-service client libraries. *GA.*
- **Bicep / ARM / Terraform** — `Microsoft.Storage/storageAccounts/*` for accounts; `Microsoft.Compute/disks` for managed disks. *GA.*
- **[[Microsoft Defender for Cloud]] / Defender portal** — Defender for Storage coverage. *GA.*
- **[[Microsoft Purview Data Governance]]** — Unified Catalog scans Blob + ADLS; Files coverage evolving. *GA.*
- **[[Azure Monitor]] / Log Analytics** — metrics, diagnostic logs, transaction analytics. *GA.*
- **[[Microsoft Fabric]] OneLake** — shortcuts into existing ADLS directories. *GA (ADLS).*

## Recommended companions

- **Lifecycle management policies** (Blob + ADLS) — configure at account creation; single largest cost-impact action on any Blob/ADLS account.
- **[[Azure Reservations]] — Reserved Capacity for Storage** — on every steady-state multi-TB Blob / Files deployment.
- **[[Microsoft Defender for Cloud]] + Defender for Storage** — malware scanning + anomaly detection. Ransomware posture.
- **[[Microsoft Purview Data Governance]]** — catalog Blob + ADLS; lineage into downstream analytics.
- **[[Microsoft Purview Data Loss Prevention]]** — sensitivity classification + DLP coverage on sensitive data in Blob / ADLS.
- **[[Microsoft Entra ID]] RBAC** — replace shared-key + SAS-token auth where possible; Entra RBAC is the modern default.
- **Azure Key Vault + CMK** — BYOK for at-rest encryption on regulated workloads.
- **Private endpoints + [[Azure Virtual Network]]** — production-hardening; eliminate public endpoint exposure.
- **Soft delete + versioning + immutability policies** — ransomware + compliance posture.
- **[[Azure Monitor]] diagnostic logs** — access auditing for compliance; foundation for access-pattern analysis.
- **Azure Backup for Blob + Files** — service-level backup orchestration; separate from storage-account-level soft delete + versioning.
- **Azure File Sync** (Files) — tiered hybrid cache for file-server consolidation scenarios.

## VAR positioning

- **"Which sub-service?" is the first question on every Azure Storage conversation.** Customers often say "Azure Storage" as if it's one thing. First job: pin down the sub-service, because pricing, design patterns, and upgrade paths differ entirely. Blob ≠ Files ≠ Disks ≠ Queue ≠ Table ≠ ADLS. Running the wrong sub-service for a workload is a common, expensive mistake (e.g., using Blob as a file share, using Files as a data lake, using Queue Storage when Service Bus would be cheaper AND better).
- **Lifecycle management is the universal Blob / ADLS cost lever.** On any Blob or ADLS deployment above a few TB, auto-tiering aged data to Cool / Cold / Archive reduces storage spend 50-80%. **Configuring lifecycle policies is a 30-minute task with immediate bill impact.** Services-deliverable that customers can't argue with.
- **Reserved Capacity for Storage is under-quoted.** Azure sales and VAR motions focus on compute Reservations; storage Reservations get ~20-38% off per-TB-month pricing but rarely come up in standard conversations. On any customer with >100 TB of steady-state Blob or Azure Files, model the Reservation. Same process as compute Reservations: identify steady-state capacity, model 1-yr vs 3-yr, quote the commitment alongside consumption.
- **Legacy primitives (Queue, Table) are migration opportunities, not greenfield recommendations.** Customers running legacy .NET applications on Queue Storage + Table Storage should evaluate migration to Service Bus + Cosmos DB for Table. For new workloads, never quote Queue / Table — Service Bus and Cosmos DB are modern, richer, and usually cheaper at meaningful scale. Existing Queue / Table deployments remain supported; no pressure to force-migrate, but no reason to extend them either.
- **Hierarchical namespace decision is irreversible at account creation.** Single most common storage mistake: creating a plain Blob account, putting analytics data in it, discovering the need for HNS months later. Migration is rebuild + recopy. **Any storage account that might serve analytics should have HNS enabled at creation.** No cost downside; eliminates expensive future rework. See the [[Azure Data Lake Storage]] note for the full analytics-buyer conversation.
- **Azure Files is the file-server migration play.** Customers with aging Windows file servers are prime candidates for Azure Files + Azure File Sync (hybrid tiered cache on existing on-prem hardware). Services motion: assess current file-server estate, right-size Azure Files tier, deploy File Sync, migrate shares, decommission or repurpose physical file servers. Mid-market file-server modernization is a common VAR deal shape in 2025-2026.
- **Azure Disks sit under VMs — discuss alongside [[Azure Virtual Machines]].** Customers rarely buy Disks as a standalone decision; they inherit the disk choice from VM sizing. Premium SSD v2 is the current-generation default for most production workloads. Ultra Disk for sub-millisecond-latency OLTP (SAP HANA, mission-critical SQL). Right-sizing IOPS + throughput on Premium SSD v2 and Ultra Disk is an underused optimization lever.
- **Defender for Storage is the ransomware attach.** Storage accounts are high-value ransomware targets. Defender for Storage catches anomalous access patterns + malware on uploaded files. Per-account/month pricing in the $10-50 range + per-scan fees. Attach by default on production-writable accounts. The cost rarely blocks the decision; the "after an incident" regret is expensive.
- **Redundancy-tier tuning audit is a clean deliverable.** Many customers default to GRS / GZRS across all storage accounts out of risk-aversion, then pay 2× for cross-region redundancy they don't need on re-computable derived data. **Rule of thumb: source-of-truth data on GZRS; derived / re-computable data on ZRS or LRS.** Auditing the estate and right-sizing redundancy typically saves 15-25% on multi-PB portfolios.
- **Data residency / sovereignty via region selection + CMK.** Storage account region = data residency. CMK in Key Vault satisfies most "Microsoft can't decrypt our data at rest" compliance asks. For strict sovereign workloads, Microsoft Cloud for Sovereignty + sovereign region sets — verify region eligibility at quote time.
- **Egress costs are the surprise line item.** Most customers underestimate outbound data-transfer costs. Cross-region replication, internet-facing static-content delivery, and cross-cloud data movement can generate significant egress bills. Co-locate compute + storage, use private endpoints for intra-Azure traffic, cache aggressively (Front Door / CDN) for static content, and evaluate [[Microsoft Azure]] Savings Plan / Commitment plans for bandwidth where available.
- **Competitive landscape (by sub-service, not all-at-once):**
  - **Blob Storage / ADLS ↔ AWS S3 / S3 Tables / Google Cloud Storage** — direct competitors; feature parity close. S3 is the market leader; wins in AWS-shop accounts. See [[Azure Data Lake Storage]] for the analytics-specific comparison.
  - **Azure Files ↔ AWS EFS / FSx / Google Filestore / NetApp Cloud Volumes** — EFS is the AWS managed-NFS equivalent; FSx comes in flavors (FSx for Windows File Server, FSx for Lustre, FSx for NetApp ONTAP, FSx for OpenZFS). Azure Files wins on Windows integration depth (AD-DS auth, SMB 3 with channel encryption) and on Azure Virtual Desktop bundling. Competes with **Azure NetApp Files** on high-performance NAS scenarios (NetApp Files wins when HPC / SAP HANA / Oracle performance is the driver — noted above in Not the same as).
  - **Azure Disks ↔ AWS EBS / Google Persistent Disk** — direct equivalents. Ultra Disk positioned vs io2 Block Express. Premium SSD v2 vs gp3. Premium SSD vs io1/io2. Similar performance tiers; competitive by cloud provider.
  - **Azure Queue ↔ AWS SQS** — both are legacy simple-queue services. **Azure Service Bus ↔ AWS SNS + SQS / Amazon MQ** is the modern messaging comparison; cross-quote Service Bus vs SQS + SNS, not Queue Storage vs SQS.
  - **Azure Table ↔ AWS DynamoDB** — not a fair comparison. DynamoDB is a full NoSQL service; Table Storage is a legacy primitive. **[[Azure Cosmos DB]] ↔ DynamoDB** is the right comparison (see Cosmos note).
  - **Azure Storage as a whole ↔ AWS Storage family ↔ Google Cloud Storage family** — customer-wide storage decisions usually follow cloud provider; cross-provider storage decisions are rare outside of specific cost-arbitrage or sovereignty plays.
  - **Specialist storage vendors on cloud (NetApp, Pure Cloud Block Store, VAST Data, MinIO, Cloudflare R2, Wasabi, Backblaze B2)** — narrow adoption; compete on specific features (NetApp enterprise-NAS parity, R2 zero-egress, Wasabi / B2 budget object storage).
- **Buyer-persona heuristic — lead with the right sub-service per buyer:**
  - **IT infrastructure admin** (file-server consolidation, VM migration, backup storage) → Azure Files + Azure Disks + Azure Backup. Lead with lift-and-shift storage; position Reservations + File Sync.
  - **App developer** (unstructured uploads, static content, API-backed data) → Azure Blob Storage. Lead with tiering + lifecycle + Defender.
  - **Data engineer / analytics buyer** → [[Azure Data Lake Storage]] + [[Microsoft Fabric]] / [[Azure Synapse Analytics]]. Lead with HNS + OneLake shortcuts + Purview catalog.
  - **Legacy .NET team** running Queue + Table Storage → migration conversation to Service Bus + Cosmos DB for Table, not greenfield Queue/Table expansion.
  - **Security / compliance buyer** → Defender for Storage + CMK + immutability + Purview classification. Lead with ransomware posture + regulatory retention.
  - **Finance / FinOps** → Lifecycle policies + Reservations + redundancy right-sizing + egress minimization. Audit-and-optimize services deliverable.
- **Positioning Azure Storage vs other clouds (summary):** Azure wins in Azure-shop accounts on **tenant-native integration** across the sub-services (Entra + Fabric + Purview + Defender stitched without cross-cloud work), **Files' Windows-ecosystem depth** (AD-DS auth, SMB 3 channel encryption, Azure Virtual Desktop bundling), **Fabric OneLake as the unified-analytics surface** on top of ADLS, and **Microsoft-channel contract + Reservation economics**. **Where Azure loses:** AWS / GCP shops with data-gravity incumbency, specific workload requirements where AWS has a more mature specialist option (FSx for NetApp ONTAP in NetApp-committed accounts, FSx for Lustre for specific HPC patterns), and egress-heavy patterns where Cloudflare R2's zero-egress economics flip the math.
- **Don't confuse "Azure Storage" with "data platform."** Storage is the foundation; the analytics value lives in Fabric / Synapse / Databricks / AI Foundry that read the data. Customers sometimes ask for "storage strategy" when they want an analytics strategy. Clarify early — a pure storage conversation optimizes for cost and reliability; a data-platform conversation optimizes for analytics time-to-insight. Different services motions.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure Data Lake Storage]] — the analytics-specialized sibling (Blob + HNS); has its own note
- [[Azure Virtual Machines]] — primary consumer of Azure Disks
- [[Azure Reservations]] — Reserved Capacity for Storage; under-quoted lever
- [[Microsoft Fabric]] — OneLake physically backed by ADLS (and therefore by the Storage platform)
- [[Azure Cosmos DB]] — modern upgrade path for Table Storage (Cosmos DB for Table)
- [[Microsoft Defender for Cloud]] — Defender for Storage malware + anomaly detection
- [[Microsoft Purview Data Governance]] — Unified Catalog coverage for Blob + ADLS
- [[Microsoft Purview Data Loss Prevention]] — DLP + sensitivity classification
- [[Azure Monitor]] — diagnostic logs + metrics
- [[Microsoft Entra ID]] — RBAC-based auth; modern replacement for shared keys / SAS
- [[Azure Virtual Network]] — private endpoints, VNet service endpoints

## External links

- [Azure Storage documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/storage/)
- [Azure Storage pricing overview](https://azure.microsoft.com/en-us/pricing/details/storage/)
- [Blob Storage pricing](https://azure.microsoft.com/en-us/pricing/details/storage/blobs/)
- [Azure Files pricing](https://azure.microsoft.com/en-us/pricing/details/storage/files/)
- [Managed Disks pricing](https://azure.microsoft.com/en-us/pricing/details/managed-disks/)
- [Blob lifecycle management](https://learn.microsoft.com/en-us/azure/storage/blobs/lifecycle-management-overview)
- [Reserved Capacity for Storage](https://learn.microsoft.com/en-us/azure/storage/blobs/storage-blob-reserved-capacity)
- [Storage account redundancy options](https://learn.microsoft.com/en-us/azure/storage/common/storage-redundancy)
