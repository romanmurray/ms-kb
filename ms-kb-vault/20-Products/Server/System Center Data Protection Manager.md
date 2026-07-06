---
type: product
suite: Server
category: backup
status: ga
pillars: [Server]
deployment-model: [on-prem, hybrid]
in-skus: [System-Center-Datacenter, System-Center-Standard]
aliases: [SCDPM, DPM, Data Protection Manager, MSDPM, DPM 2025, DPM 2022]
part-of:
  - "[[System Center]]"
  - "[[System Center Standard]]"
  - "[[System Center Datacenter]]"
related:
  - "[[System Center]]"
  - "[[System Center Standard]]"
  - "[[System Center Datacenter]]"
  - "[[Windows Server]]"
  - "[[SQL Server]]"
  - "[[Azure Backup]]"
  - "[[Exchange Server]]"
  - "[[SharePoint Server]]"
  - "[[Active Directory]]"
tags: [product, server, on-prem, system-center, backup]
url: https://learn.microsoft.com/en-us/system-center/dpm/
---

# System Center Data Protection Manager

> **The backup and recovery component of [[System Center]]** — disk-to-disk-to-tape (and disk-to-disk-to-cloud) backup for [[Windows Server]], [[SQL Server]], [[Exchange Server]], [[SharePoint Server]], Hyper-V VMs, file shares, and client endpoints. Licensed under [[System Center Standard]] (2 protected OSEs per licensed core pair) or [[System Center Datacenter]] (unlimited). **GA, slow investment** — Microsoft's modern direction for backup is **[[Azure Backup]]** (cloud-native, agent-based, no on-prem backup server required). DPM remains the answer for **air-gapped customers, deep Microsoft-stack workload protection (DPM has tighter SQL / Exchange / SharePoint integration than Azure Backup for some workloads), and customers already operating DPM with Azure Backup Vault as a long-term retention tier**.

## What it is

A DPM server runs as a Windows Server VM with attached **disk pools** (DPM disks — locally-attached or SAN-presented storage that DPM owns and manages) and optional **tape libraries** for long-term retention. **Protection groups** define what to back up (workloads, file shares, VMs), how often (recovery point schedules), how long to keep recovery points (retention), and where to keep them (disk, tape, or Azure Backup Vault).

DPM's strategic differentiators (vs Azure Backup, vs third-party):

- **Application-aware backup for Microsoft-stack workloads** — SQL Server (database-level, log-shipping-compatible), Exchange (database, mailbox-level recovery), SharePoint (farm, site collection, item-level recovery), Hyper-V (VM-level, file-level recovery from within VMs).
- **Bare-metal restore** — full-system recovery for Windows Server hosts.
- **Item-level recovery** — restore individual mailboxes from Exchange backups, individual SharePoint items, individual files from VM backups.
- **Disk-to-disk-to-tape lineage** — short-term recovery on local disk (fast restore), long-term retention on tape (cheap, offline, ransomware-resistant).
- **DPM → Azure Backup integration** — use Azure Backup Vault as the long-term retention tier, eliminating tape while keeping DPM as the on-prem backup server. The standard 2026 modernization pattern for DPM customers.

## Part of

- ⬆ Suite: [[System Center]] (the datacenter-management suite — DPM is one of five components)
- 🎫 Licensed via [[System Center Standard]] (2 protected OSEs per licensed core pair) or [[System Center Datacenter]] (unlimited protected OSEs)
- 🏢 Server ML included with the SC license; Client ML required separately for protecting client-OS endpoints (uncommon — client backup typically goes through OneDrive Known Folder Move or Windows Backup, not DPM)

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **SCDPM** (this note) | On-prem backup server with disk-to-disk-to-tape (and -to-cloud) lineage | [[Azure Backup]] | Azure Backup is **cloud-native, agent-based, no on-prem backup server required** — agents on protected workloads back up directly to an Azure Backup Vault. DPM is **on-prem-anchored** with optional Azure Backup Vault as a retention tier. Azure Backup is Microsoft's modern direction; DPM remains for air-gapped or deep-Microsoft-stack-integration customers. |
| **[[Azure Backup]] + MARS agent (standalone)** | Microsoft Azure Recovery Services agent — direct cloud backup from Windows Server | DPM | MARS is the **standalone-server cloud-backup path** (no DPM in the middle). DPM is the **on-prem backup server** that aggregates many sources before pushing to Azure Backup Vault. Different deployment shapes; MARS for small / cloud-leaning shops, DPM for centralized on-prem backup operations. |
| **Azure Backup Server (MABS)** | A free DPM-derived backup server that ships with Azure Backup | DPM | MABS is **literally a free, Azure-Backup-licensed variant of DPM** with the same console and capabilities. The catch: MABS protected workloads must go to Azure Backup Vault (no tape support, no disk-only retention). DPM proper supports tape and disk-only retention. **For customers wanting DPM's centralized backup model with cloud retention, MABS is often the right answer at lower cost than DPM + System Center license**. |
| **Veeam Backup & Replication** | Third-party enterprise backup product (Hyper-V + VMware + physical + cloud) | DPM | The dominant Hyper-V backup competitor; richer feature set (instant VM recovery, application-aware processing for more workloads, replication, ransomware protection). Most customers running mixed estates pick Veeam over DPM in 2026. |
| **Commvault / Rubrik / Cohesity / Druva** | Enterprise backup platforms with broader workload coverage | DPM | All retain meaningful enterprise share. DPM has lost essentially all greenfield share to Veeam (mid-market) and Commvault / Rubrik (enterprise) over the past 5+ years. |

**Rule of thumb:** DPM is the answer for **customers already operating it (especially with deep SQL / Exchange / SharePoint integration) or air-gapped customers who can't reach cloud backup endpoints**. For greenfield backup decisions, **lead with [[Azure Backup]] (cloud-leaning customers) or Azure Backup Server / MABS (cost-sensitive on-prem-anchored customers wanting cloud retention)** — and reserve DPM for the durable on-prem niche.

## Architecture and deployment

- **DPM server** — runs on [[Windows Server]] (typically a single-purpose VM), backed by [[SQL Server]] (Standard usually sufficient).
- **DPM disks** — locally-attached or SAN-presented storage that DPM owns and manages; primary recovery point storage.
- **Tape libraries** — optional; long-term retention for compliance scenarios. Increasingly rare in 2026 — most customers eliminate tape via Azure Backup Vault retention tier.
- **Azure Backup Vault integration** — DPM can push recovery points to Azure Backup Vault for long-term cloud retention; the modern alternative to tape.
- **Protected workload agents** — DPM agents on Windows Server hosts; agentless protection for Hyper-V VMs, file shares accessed via SMB, and certain VMware-on-Hyper-V scenarios.

## Where it surfaces

- **DPM Administrator Console** (MMC-based rich client) — the production daily driver for DPM admins
- **DPM Self-Service Recovery Tool (SSRT)** — end-user / DBA self-service recovery for SQL Server databases
- **PowerShell `DataProtectionManager` module** — scripting and automation against the DPM server
- **Azure Backup portal** (when DPM-to-Azure-Backup-Vault is configured) — Azure-side visibility into cloud-stored recovery points

## Related

- [[System Center]] — the datacenter-management suite parent
- [[System Center Standard]] / [[System Center Datacenter]] — the per-core licenses under each DPM server
- [[Windows Server]] — every DPM server runs on Windows Server
- [[SQL Server]] — required back-end for the DPM database; also a primary protected workload
- [[Azure Backup]] — modern cloud backup direction; integrates with DPM as a retention tier
- [[Exchange Server]] — primary protected workload (mailbox-level recovery)
- [[SharePoint Server]] — primary protected workload (item-level recovery)
- [[Active Directory]] — domain-joined DPM servers are the standard production posture

## External links

- [Data Protection Manager documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/system-center/dpm/)
- [What's new in DPM 2025 (Microsoft Learn)](https://learn.microsoft.com/en-us/system-center/dpm/whats-new-in-dpm)
- [DPM with Azure Backup (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/backup/backup-azure-dpm-introduction)
- [Azure Backup Server (MABS) overview (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/backup/backup-azure-microsoft-azure-backup)
