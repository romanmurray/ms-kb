---
type: product
suite: Server
category: monitoring
status: ga
pillars: [Server]
deployment-model: [on-prem, hybrid]
in-skus: [System-Center-Datacenter, System-Center-Standard]
aliases: [SCOM, OpsMgr, Operations Manager, MSCOM, Operations Manager 2025, Operations Manager 2022]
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
  - "[[Azure Monitor]]"
  - "[[Azure Arc]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Active Directory]]"
tags: [product, server, on-prem, system-center, monitoring]
url: https://learn.microsoft.com/en-us/system-center/scom/
---

# System Center Operations Manager

> **The monitoring component of [[System Center]]** — agent-based health, performance, and availability monitoring for [[Windows Server]], Linux, network gear, and Microsoft / third-party applications via the **management pack** ecosystem. Actively developed; **System Center Operations Manager 2025 (GA November 2024)** added an HTML5 web console, Azure Monitor Managed Prometheus integration, and modernized Linux monitoring. Licensed under [[System Center Standard]] (2 managed OSEs per licensed core pair) or [[System Center Datacenter]] (unlimited). Microsoft's modern direction for monitoring is [[Azure Monitor]], but SCOM remains the answer for **air-gapped, sovereignty-constrained, and management-pack-dependent** customers — a genuinely durable on-prem niche, not a deprecation candidate.

## What it is

A management group is the SCOM unit of deployment: one or more **management servers** (clustered for HA), an **operational SQL Server database** (real-time alerts and discovery data), and a **data-warehouse SQL Server database** (long-term retention for reporting). Agents on Windows / Linux endpoints push health data; **management packs** define what to monitor, how to interpret it, and what alerts to fire.

The management pack ecosystem is SCOM's strategic moat:

- **Microsoft management packs** — first-party MPs for [[Windows Server]], [[Active Directory]], [[Exchange Server]], [[SharePoint Server]], [[SQL Server]], IIS, DNS, DHCP, Hyper-V, and dozens of others.
- **Third-party management packs** — vendor-shipped MPs for storage arrays (Dell, HPE, NetApp, Pure), network gear (Cisco, Juniper, Arista), backup vendors (Veeam, Commvault), virtualization (VMware), and enterprise applications (Oracle, SAP, IBM).
- **Custom management packs** — customer-authored MPs for in-house line-of-business apps; the major reason large enterprises stay on SCOM rather than migrating to Azure Monitor.

Health rolls up via **distributed application diagrams** — model an app (web tier + middle tier + DB) and SCOM rolls component-level alerts into application-level health. The distributed-app view is one of SCOM's signature capabilities and remains hard to replicate in Azure Monitor for complex multi-tier on-prem apps.

## Part of

- ⬆ Suite: [[System Center]] (the datacenter-management suite — SCOM is one of five components)
- 🎫 Licensed via [[System Center Standard]] (2 managed OSEs per licensed core pair) or [[System Center Datacenter]] (unlimited managed OSEs)
- 🏢 Server ML included with the SC license; Client ML required separately for monitoring client-OS endpoints (uncommon outside large enterprises)

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **SCOM** (this note) | On-prem agent-based monitoring with management-pack ecosystem | [[Azure Monitor]] | Azure Monitor is **Microsoft's modern direction** — cloud-native, managed-Prometheus-compatible, integrated with Defender for Cloud and Sentinel. SCOM is **on-prem, agent-based, management-pack-driven** with a 20-year ecosystem. Azure Monitor wins on cloud / Arc-enrolled workloads; SCOM wins on air-gapped / management-pack-dependent / distributed-application monitoring. |
| **SCOM Managed Instance** | Azure-hosted SCOM (Microsoft-operated management group in Azure) | SCOM (this note) | The bridge for customers wanting to retire on-prem SCOM management groups while keeping their management-pack investments. Same management packs, same console, Microsoft-operated infrastructure. Bills by Azure VM cost rather than perpetual SC license. |
| **[[Azure Monitor]]** | Cloud-native metrics, logs, traces, and alerting | SCOM | Different architecture (push agents + Log Analytics workspaces vs SCOM's pull-based management-pack model). Doesn't read SCOM management packs. Modern direction for greenfield monitoring; SCOM-Azure-Monitor connector exists for hybrid customers. |
| **Application Insights** | Application Performance Monitoring (APM) for web apps and services | SCOM | APM-class telemetry — distributed traces, dependency maps, exceptions, page views. Different scope from SCOM (infrastructure health) and different telemetry model. The two complement rather than overlap. |
| **Datadog / Dynatrace / New Relic / Splunk Observability** | Modern SaaS observability platforms | SCOM | Cloud-native APM + infrastructure + log monitoring. Win on ease of use, cloud-native breadth, modern UI. Lose to SCOM on air-gapped, on-prem-only, deep-Windows-stack monitoring depth. |

**Rule of thumb:** SCOM is the answer when the customer has **deep management-pack investments, air-gapped or sovereignty-constrained infrastructure, or distributed-application modeling needs that don't translate to Azure Monitor**. For greenfield cloud-leaning monitoring, lead with Azure Monitor and reserve SCOM for the durable on-prem niche.

## Architecture and deployment

- **Management group** — the SCOM unit of deployment. Includes 1+ management servers (HA via clustering or load-balanced), operational SQL DB, data-warehouse SQL DB, and (optionally) a Reporting Services instance.
- **Agents** — Windows agents push to management servers; Linux/Unix agents (CentOS, RHEL, Ubuntu, SUSE, Solaris, AIX) supported via SCX provider.
- **Gateway servers** — for cross-trust-boundary monitoring (DMZ, untrusted forests, network segmentation); aggregate agent traffic to a management server through a single firewall pinhole.
- **Management packs** — sealed (vendor-shipped) or unsealed (customer-authored). Define discoveries, monitors, rules, alerts, views, and reports.
- **Web console** — modernized **HTML5 web console** in SCOM 2025 (replaces the legacy Silverlight-based 2019/2022 web console). Closer to feature parity with the rich operations console.
- **Reporting** — SQL Server Reporting Services on the data warehouse for historical reports, trending, capacity planning.
- **SCOM Managed Instance** — Azure-hosted SCOM for customers wanting to retire on-prem management groups; bills by Azure VM consumption rather than perpetual SC license.

## Where it surfaces

- **Operations Console** (legacy MMC-based rich client) — the production daily driver for SCOM admins
- **Web console** (HTML5 in 2025) — operator dashboards and alert triage from a browser
- **PowerShell `OperationsManager` module** — scripting and automation against the management group
- **SCOM management packs** (sealed `.mp` / `.mpb` files) — installed and managed through the Operations Console or PowerShell
- **[[Azure Arc]] + Azure Monitor** — SCOM-Azure-Monitor connector forwards alerts to Azure for hybrid monitoring planes
- **SCOM Managed Instance portal** — Azure-side console for the managed-instance variant

## Related

- [[System Center]] — the datacenter-management suite parent
- [[System Center Standard]] / [[System Center Datacenter]] — the per-core licenses under each SCOM management server
- [[Windows Server]] — every SCOM management server runs on Windows Server
- [[SQL Server]] — required back-end (operational + data-warehouse DBs); Standard sufficient for small deployments, Enterprise for scale
- [[Azure Monitor]] — modern monitoring direction; SCOM-Azure-Monitor connector enables hybrid monitoring planes
- [[Azure Arc]] — projects on-prem servers into Azure for complementary cloud-side monitoring
- [[Microsoft Defender for Cloud]] — server posture and threat detection; runs alongside SCOM rather than replacing it
- [[Active Directory]] — domain-joined SCOM management servers are the standard production posture

## External links

- [Operations Manager documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/system-center/scom/)
- [What's new in Operations Manager 2025 (Microsoft Learn)](https://learn.microsoft.com/en-us/system-center/scom/whats-new-in-om?view=sc-om-2025)
- [Azure Monitor SCOM Managed Instance overview (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/azure-monitor/scom-manage-instance/overview)
- [SCOM management packs catalog (Microsoft)](https://www.microsoft.com/en-us/download/details.aspx?id=37706)
