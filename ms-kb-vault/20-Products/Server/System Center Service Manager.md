---
type: product
suite: Server
category: itsm
status: maintenance
pillars: [Server]
deployment-model: [on-prem]
in-skus: [System-Center-Datacenter, System-Center-Standard]
aliases: [SCSM, Service Manager, MSCSM, Service Manager 2025, Service Manager 2022]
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
  - "[[System Center Operations Manager]]"
  - "[[Microsoft Configuration Manager]]"
  - "[[Active Directory]]"
tags: [product, server, on-prem, system-center, itsm, maintenance-mode]
url: https://learn.microsoft.com/en-us/system-center/scsm/
---

# System Center Service Manager

> ⚠️ **Maintenance-mode component of [[System Center]].** ITIL-aligned ITSM platform — incident, change, problem, and release management with a built-in CMDB that ingests from [[System Center Operations Manager|SCOM]] (alerts → incidents), [[Microsoft Configuration Manager|Configuration Manager]] (CI inventory), and [[Active Directory]] (user / group sync). **GA in System Center 2025**, but **Microsoft has not invested in SCSM meaningfully since approximately 2017** — no major UI modernization, no cloud-native replacement built by Microsoft, no greenfield momentum. Industry-standard ITSM in 2026 is **ServiceNow** (enterprise) or **Jira Service Management** (mid-market); customers building net-new ITSM should evaluate those instead. SCSM remains relevant only for customers with **deep existing SCSM customizations** they can't economically migrate.

## What it is

SCSM provides a structured ITSM platform with:

- **Incident management** — ticket intake (web portal, email, SCOM-alert-to-incident), classification, routing, resolution, knowledge-article linking.
- **Change management** — change request workflow with approvals, risk scoring, change advisory board (CAB) integration, scheduled-change windows.
- **Problem management** — root-cause analysis tracking, problem-incident linking, known-error library.
- **Release management** — release tracking, build/deploy coordination (rarely used in modern DevOps shops; release management has migrated to Azure DevOps / GitHub).
- **Service request fulfillment** — request offerings (e.g., "request a new mailbox," "request RDS access") with built-in approval workflows.
- **Configuration Management Database (CMDB)** — Configuration Items (CIs) ingested from Configuration Manager (devices, software inventory), Operations Manager (monitored objects), Active Directory (users, groups, computers), Virtual Machine Manager (VMs and hosts), and Orchestrator (runbook artifacts).
- **Self-service portal** — web portal for end users to submit incidents and service requests, browse the knowledge base, and check ticket status.

The **SCOM-to-SCSM connector** (alerts → incidents) and the **Configuration Manager-to-SCSM connector** (CI ingestion) were the two integration patterns that made SCSM strategically valuable in System Center-anchored shops. With Configuration Manager split off from System Center in 2020 and Microsoft pointing customers at ServiceNow / Power Platform for ITSM, those integrations matter less for net-new builds.

## Part of

- ⬆ Suite: [[System Center]] (the datacenter-management suite — SCSM is one of five components)
- 🎫 Licensed via [[System Center Standard]] (2 managed OSEs per licensed core pair) or [[System Center Datacenter]] (unlimited managed OSEs)
- 🏢 Server ML included with the SC license; Client ML required separately for ticketing on client-OS endpoints (commonly required for SCSM use cases)

## Status: maintenance mode

Microsoft ships SCSM in System Center 2025 — the product is **GA, supported, and runnable** — but has not invested in meaningful new capabilities since approximately 2017. The console is unchanged, the self-service portal is functional but dated, and there is no Microsoft-built cloud-native successor. **Microsoft's recommended modern ITSM paths are**:

- **ServiceNow** — the dominant enterprise ITSM platform; native Azure / Entra integration; Microsoft has co-marketing partnerships.
- **Power Platform-built service desks** — Power Apps + Dataverse + Power Automate as a low-code ITSM build (custom-built; no Microsoft-shipped ITSM template).
- **Jira Service Management (Atlassian)** — mid-market alternative; common in dev-team-anchored shops.
- **Cherwell / Freshservice / Halo ITSM** — additional mid-market options.

**Don't quote SCSM for new ITSM builds in 2026.** The only customers who should be running SCSM are those with deep existing SCSM customizations (custom workflows, custom request offerings, custom data sources) that can't economically migrate. Even those customers should be planning multi-year wind-downs to ServiceNow or a Power Platform-built service desk.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **SCSM** (this note) | On-prem ITSM with CMDB; maintenance-mode component of System Center | ServiceNow / Jira Service Management | ServiceNow is the **enterprise ITSM standard in 2026**; Jira Service Management is the mid-market standard. Both are cloud-native, actively developed, and the destinations Microsoft points customers at. SCSM ships but isn't the right answer for new builds. |
| **ServiceNow** | Cloud ITSM platform (enterprise) | SCSM | The dominant enterprise ITSM platform; native Azure / Entra integration; Microsoft has go-to-market partnership with ServiceNow. The realistic modern destination for SCSM customers planning multi-year migration. |
| **Power Platform-built service desk** | Custom Power Apps + Dataverse + Power Automate ITSM build | SCSM | A **build, not a buy** — custom-built on the [[Microsoft Power Platform]] for customers wanting Microsoft-stack ITSM without ServiceNow's cost. No shipped Microsoft template; the customer (or a Power Platform partner) builds the ITSM workflows from scratch. Real for mid-market customers; not a packaged product. |
| **Jira Service Management (Atlassian)** | Mid-market ITSM with strong dev-team anchor | SCSM | Common in dev-team-anchored shops; weaker than ServiceNow on enterprise change/problem/CMDB depth. The realistic modern destination for SCSM mid-market customers. |
| **Microsoft Defender XDR / Sentinel SOC** | Security incident response | SCSM | Different scope — SOC platforms manage **security incidents** (threat detection, investigation, response). SCSM manages **operational ITSM tickets** (incident management in the ITIL sense). Don't confuse "incident" the security term with "incident" the ITSM term. |

## Architecture and deployment

- **SCSM management server** — the core service; runs on [[Windows Server]], backed by [[SQL Server]].
- **Data warehouse management server** — separate SQL-Server-backed warehouse for historical reporting and trending.
- **Self-service portal** — web portal for end users; runs on IIS.
- **Cireson / third-party portals** — historically common SCSM customer pattern was replacing the Microsoft self-service portal with Cireson's HTML5 portal. Cireson has shifted strategic focus away from SCSM in recent years.
- **Connectors** — SCOM (alerts), Configuration Manager (CIs), Active Directory (users/groups), Virtual Machine Manager (VMs), Orchestrator (runbook integration), email (incident creation from email), Exchange (calendar/notification).

## Where it surfaces

- **Service Manager Console** (MMC-based rich client) — the production daily driver for SCSM admins
- **Self-service portal** (web) — end-user submission and ticket-status browsing
- **PowerShell `SMLets` (community module)** — the de-facto scripting interface; Microsoft never shipped a comprehensive SCSM PowerShell module
- **SCSM REST APIs** — limited; most automation goes through SMLets

## Related

- [[System Center]] — the datacenter-management suite parent
- [[System Center Standard]] / [[System Center Datacenter]] — the per-core licenses under each SCSM management server
- [[Windows Server]] — every SCSM management server runs on Windows Server
- [[SQL Server]] — required back-end (management + data-warehouse DBs)
- [[System Center Operations Manager]] — SCOM-to-SCSM connector forwards alerts as incidents (the primary integration pattern)
- [[Microsoft Configuration Manager]] — Configuration Manager-to-SCSM connector ingests CIs into the CMDB
- [[Active Directory]] — domain-joined SCSM management servers are the standard production posture; AD connector syncs users / groups

## External links

- [Service Manager documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/system-center/scsm/)
- [Service Manager 2025 release notes (Microsoft Learn)](https://learn.microsoft.com/en-us/system-center/scsm/whats-new-in-sm)
- [SMLets community PowerShell module (GitHub)](https://github.com/SMLets/SMLets)
