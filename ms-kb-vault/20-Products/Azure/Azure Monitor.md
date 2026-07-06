---
type: product
suite: Azure
category: management
pillars: [Azure]
deployment-model: [cloud]
aliases: [Azure Monitor, Log Analytics, Application Insights, Azure Monitor Logs, Azure Monitor Metrics]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure Virtual Machines]]"
  - "[[Azure Kubernetes Service]]"
  - "[[Azure Container Apps]]"
  - "[[Azure Virtual Network]]"
  - "[[Azure Firewall]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Microsoft Sentinel]]"
tags: [product, azure, observability, management]
url: https://learn.microsoft.com/en-us/azure/azure-monitor/
---

# Azure Monitor

> **Azure's full-stack observability service — metrics, logs, traces, alerts, dashboards, distributed APM, and managed Prometheus/Grafana.** The umbrella over **Log Analytics workspaces** (log storage + KQL queries), **Application Insights** (application performance monitoring and distributed tracing), **Azure Managed Grafana** (visualization), **Azure Managed Prometheus** (time-series metrics), and a family of service-specific Insights (VM Insights, Container Insights, Network Insights). Feeds **Microsoft Sentinel** (SIEM) and **Microsoft Defender for Cloud** with the same telemetry. **Log Analytics tiering** (Analytics vs Basic vs Auxiliary vs Archive) is the dominant cost-management lever. Competes with: Datadog, New Relic, Splunk Observability Cloud, Dynatrace, Grafana Cloud, AWS CloudWatch.

## What it is

Azure Monitor is Microsoft's unified platform for operational telemetry. It ingests metrics, logs, traces, and events from Azure resources, Azure Arc-enabled resources, on-prem servers, and custom applications; stores them in Log Analytics workspaces and the metrics platform; and lets operators query, alert on, visualize, and correlate the data.

### Pillars

- **Metrics** — numeric time-series data, low-latency, always-on for every Azure resource (platform metrics). Custom metrics via Application Insights, OpenTelemetry, or the Metrics REST API. **Managed Prometheus** (GA 2023) is a Microsoft-operated Prometheus-compatible metrics store, integrated with Managed Grafana and AKS.
- **Logs (Log Analytics workspaces)** — structured log storage queried via **KQL (Kusto Query Language)**. The primary telemetry sink for Azure resources (Activity Log, Diagnostic Logs), VM Insights, Container Insights, Firewall logs, Defender logs, Microsoft Sentinel. Every Azure admin writes KQL.
- **Application Insights** — APM for web apps and services. Automatic instrumentation for .NET, Node.js, Python, Java; OpenTelemetry-native. Distributed tracing, dependency maps, failure analytics, live metrics. Data lands in a Log Analytics workspace (workspace-based App Insights is the current model; classic app-insights with dedicated storage is legacy).
- **Alerts + Action Groups** — metric alerts, log-query alerts, activity-log alerts, smart detection. Action groups invoke email, SMS, webhooks, Azure Functions, Logic Apps, Event Grid, ITSM connectors.
- **Workbooks, Dashboards, Managed Grafana** — visualization layers. Workbooks are Microsoft's native interactive report format; Managed Grafana is Microsoft-hosted Grafana for customers who prefer it.
- **Insights** — opinionated pre-built monitoring solutions: **VM Insights**, **Container Insights** (AKS + Container Apps), **Network Insights**, **Storage Insights**, **SQL Insights**. These bundle data collection + workbook + alert rules for their domain.

### Log Analytics table plans (critical cost lever)

**Three table plans** as of 2026; pick per table within a workspace based on how the data is used:

- **Analytics** — full KQL, interactive queries, alert rules, Insights, dashboards. Standard ingestion price. Default analytics retention 30 days (90 days for Microsoft Sentinel and Application Insights).
- **Basic** — full KQL on a single table (joins via the `lookup` operator only), reduced ingestion price (~50% off Analytics), Simple Log Alerts only, no Insights. For medium-touch troubleshooting and incident-response data.
- **Auxiliary** — minimal ingestion price, KQL on a single table, slower queries, no alerts, no dashboards directly (Workbooks/Grafana only). For audit/compliance and verbose logs queried rarely. DCR-based custom tables only.

**Retention is separate from the table plan.** Every plan supports interactive analytics retention (30 / 90 days depending) **plus** long-term retention up to **12 years total** at a per-GB-month rate, with `search` and `restore` to bring older data back interactively. The legacy "Archive tier" framing is now expressed as long-term retention behavior on whichever table plan you chose, not a separate plan.

Table-level plans (Basic/Auxiliary per table within a workspace) arrived over 2023-2025 and substantially changed the Log Analytics TCO story.

### Commitment tiers + Dedicated Clusters

- **Commitment tiers** — commit to X GB/day of Log Analytics ingestion in exchange for discount. Multiple levels (100 GB/day, 200 GB/day, 500 GB/day, 1 TB/day, 2 TB/day, 5 TB/day). Mix-and-match with PAYG overflow.
- **Dedicated Log Analytics Clusters** — for very high-volume customers (>500 GB/day): dedicated capacity, customer-managed keys, faster ingestion guarantees, cross-workspace queries without data duplication.

### Integrations (status-tagged)

- **All Azure resources** — Diagnostic Settings route metrics + logs into Monitor. *GA today.*
- **[[Azure Virtual Machines]] / VM Insights** — performance, processes, dependencies, guest-OS logs via Azure Monitor Agent (AMA). *GA today; legacy Log Analytics agent retired 2024.*
- **[[Azure Kubernetes Service]] / Container Insights + Managed Prometheus** — the standard AKS observability attach. *GA today.*
- **[[Azure Container Apps]]** — native Log Analytics + Application Insights integration. *GA today.*
- **Arc-enabled servers / Kubernetes** — same agents; same observability plane for on-prem and edge. *GA today.*
- **Microsoft Sentinel** — Sentinel *is* built on a Log Analytics workspace. Enabling Sentinel adds SIEM features on top of the same data. *GA today.*
- **[[Microsoft Defender for Cloud]]** — Defender data flows into Log Analytics; Defender for Servers runs through the Monitor agent. *GA today.*
- **OpenTelemetry** — App Insights ingests OTel metrics, logs, traces. *GA today.*
- **[[Microsoft Fabric]] real-time analytics** — Monitor telemetry can flow into Eventstreams and Real-Time Intelligence for lakehouse-style analysis. *GA today.*

## Pricing model

Consumption-based. Simple structure; nuances in the log-tier choice.

### What meters

- **Metrics ingestion (platform metrics)** — free (with a retention cap of ~93 days by default).
- **Custom metrics** — first ~150M time series free; per-series pricing beyond.
- **Log Analytics ingestion** — per-GB, plan-dependent. Analytics ~$2.76/GB, Basic ~$0.65/GB, Auxiliary ~$0.15/GB (approximate; verify current rates).
- **Log Analytics retention** — Analytics tier: first 30 days free (90 for Microsoft Sentinel and App Insights), then long-term retention per-GB-month up to 12 years total. Basic / Auxiliary: separate retention pricing, also up to 12 years.
- **Application Insights** — ingestion priced as Log Analytics (workspace-based App Insights).
- **Managed Prometheus** — per-sample-ingested + per-GB-retained.
- **Managed Grafana** — per-instance-hour by tier (Standard/Essentials). ~$45-$900/month.
- **Alert rules** — metric alerts ~$0.10/signal/month; log-query alerts priced by query frequency. Mostly negligible relative to ingestion.
- **Commitment tier discount** — 15-30% off PAYG Analytics ingestion for committed daily ingestion volume.
- **Data export** — per-GB for routing data to Storage accounts or Event Hubs.

### Commercial levers

- **Tier tables to Basic/Auxiliary** — the single largest Log Analytics cost lever. Firewall flow logs, Entra sign-in logs, VPN diagnostic logs, IIS logs often ingest 70%+ of a customer's total volume and are rarely queried interactively — move them to Basic or Auxiliary.
- **Commitment tiers at stable volumes** — once a customer's daily ingestion stabilizes above 100 GB/day, commit to a tier. 15-30% discount compounds fast.
- **Data Collection Rules (DCRs)** — the modern agent-data-routing mechanism. Use DCRs to filter out noisy logs before ingestion (e.g., drop specific event IDs, drop verbose performance counters). **Filtering at collection is cheaper than ingesting + querying.**
- **Sentinel commit tiers** — if Sentinel is enabled, its commit tiers stack on top of Log Analytics commit tiers for additional discount on Sentinel-enabled workspaces.
- **Dedicated clusters for >500 GB/day** — dedicated clusters offer better unit pricing at high volume + customer-managed keys. Model at 500-1000 GB/day threshold.
- **Free ingestion allowances** — 5 GB/month of Log Analytics is free per workspace; small deployments fit inside.

### Sizing estimates

A modest enterprise workload (10 VMs, 3 AKS clusters, 1 hub firewall, Entra sign-in logs, M365 Defender logs via Sentinel): ~200-500 GB/day ingestion, ~$15k-$40k/month at Analytics tier. Moving firewall flow logs and Entra sign-in logs to Basic tier can cut 30-50%. **Azure Monitor is often the second-largest Azure line after compute** — tier tables aggressively. TODO: reusable Azure Monitor sizing worksheet (table-by-table tier recommendation model).

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure Monitor** (this note) | Full-stack observability umbrella | Log Analytics / Application Insights | Azure Monitor is the brand; Log Analytics is its log-storage service and Application Insights is its APM service. Customers often say "Log Analytics" when they mean the broader Monitor stack. |
| **Log Analytics workspace** | Resource that holds logs + runs KQL queries | Log Analytics agent (legacy) | The workspace is the data store. The agent is how data gets there. The old Log Analytics Agent (MMA) was retired in 2024; current deployments use Azure Monitor Agent (AMA) with Data Collection Rules. |
| **Application Insights** | APM for web apps and services | Log Analytics | App Insights is a specialized telemetry model (requests, dependencies, exceptions, page views). Today it stores data in a Log Analytics workspace (workspace-based mode). |
| **Microsoft Sentinel** | SIEM + SOAR built on a Log Analytics workspace | Azure Monitor | Sentinel is an upgrade to Azure Monitor Logs that adds SIEM features (analytics rules, watchlists, playbooks, incidents, threat intel). Same data, different license tier on top. Uses Log Analytics as its storage engine. |
| **[[Microsoft Defender for Cloud]]** | CSPM + CWPP for Azure workloads | Azure Monitor | Defender uses Monitor as a data pipeline but is a security product, not an observability product. Alerts for Defender flow into a workspace; workspace data is the substrate for Defender's analysis in some cases. |
| **Managed Prometheus / Managed Grafana** | Prometheus-compatible metrics + Grafana dashboards | Azure Monitor metrics / workbooks | Managed Prometheus and Managed Grafana are Azure Monitor sub-services for customers who prefer OSS-ecosystem tooling. Interoperate with Azure Monitor metrics + logs but provide the familiar Prometheus/Grafana surface. |
| **Datadog / New Relic / Dynatrace / Splunk Observability / Grafana Cloud** | Third-party observability platforms | Azure Monitor | Direct competitors for APM + logs + metrics. Customers multi-cloud or with observability-tooling preference pick these; Azure-native customers pick Monitor. |
| **AWS CloudWatch / GCP Cloud Monitoring** | Competitor cloud observability | Azure Monitor | Cloud-native analogs. Choice follows cloud. |
| **Azure Service Health / Azure Resource Health** | Health status of Azure services + specific resources | Azure Monitor | Service Health surfaces Microsoft-platform issues (outages, maintenance). Resource Health surfaces individual resource health. Both integrate with Monitor for alerts. Separate product concepts. |

**Rule of thumb:** Azure Monitor for the unified observability stack in any Azure-native deployment. Managed Prometheus + Grafana for Kubernetes-heavy / OSS-ecosystem teams. Third-party platforms only when observability-tooling unity across multi-cloud outweighs native integration depth.

## Where it surfaces

- **Azure portal** → Monitor blade (metrics, logs, alerts, workbooks, insights). *GA.*
- **Azure CLI** — `az monitor`. *GA.*
- **PowerShell** — `Az.Monitor` module. *GA.*
- **Bicep / ARM / Terraform** — declarative provisioning. *GA.*
- **Kusto Explorer / Azure Data Explorer** — external KQL workbenches that can query Log Analytics workspaces. *GA.*
- **VS Code KQL extension** — KQL authoring. *GA.*
- **Managed Grafana UI** — when enabled. *GA today.*
- **Power BI** — workspace query connector for embedding Log Analytics data in Power BI reports. *GA today.*

## Recommended companions

- **Microsoft Sentinel** — SIEM add-on for security-relevant workspaces. Shared data substrate.
- **[[Microsoft Defender for Cloud]]** — Defender for Servers uses Monitor agents; Defender security posture data flows to workspace for correlation.
- **[[Azure Kubernetes Service]] + Container Insights + Managed Prometheus** — mandatory observability attach for AKS.
- **Application Insights on every internet-facing app** — the APM win is universal.
- **Azure Managed Grafana** — for customers preferring Grafana UX over Azure Workbooks.
- **[[Microsoft Fabric]] Eventstreams** — for customers combining operational telemetry with analytics data.

## VAR positioning

- **Log Analytics cost is the #2 Azure surprise for customers (after egress).** New Azure customers routinely hit $5k-$50k/month Monitor bills 6-12 months after initial deployment because they enabled "everything" and never tiered tables. Lead with a **data-tier audit** as a services engagement: which tables ingest the most, what are they actually used for, what tier is appropriate. This is high-impact services work.
- **Sentinel is tied to Log Analytics economics.** Enabling Sentinel adds the Sentinel commit tier on top of Log Analytics ingestion; the customer pays twice on Sentinel-enabled workspaces (Log Analytics price + Sentinel price). This is the right architecture for security-telemetry data but wrong for operational logs. **Route operational logs to a non-Sentinel workspace to avoid double-pricing.**
- **Application Insights is under-sold.** Every web-app or API deal should include Application Insights; the APM + distributed-trace + dependency-map value is high and the ingestion cost is typically modest relative to the product spend. Customers without App Insights on production workloads are flying blind in incidents.
- **VM Insights vs Defender for Servers data collection is a frequent duplication.** Both use Azure Monitor Agent; both route data to Log Analytics. Properly configured via DCRs, they share the agent and minimize redundant data collection. Misconfigured, customers pay ingestion twice for overlapping performance data.
- **Managed Prometheus + Managed Grafana is the AKS observability story.** For customers heavily invested in Kubernetes, the OSS-native observability stack matters; Microsoft's managed Prometheus/Grafana reduces operational load vs self-hosted while preserving ecosystem compatibility (Helm charts, PromQL, Grafana dashboards-as-code). Pitch alongside AKS for customers who push back on proprietary tooling.
- **Commitment tiers + table tiering is the two-step cost-optimization motion.** First commit to a daily volume (15-30% off PAYG). Then tier tables (Basic/Auxiliary on high-volume-low-query tables). Combined, these commonly cut Monitor bills 40-60% vs default PAYG Analytics-only. A specific services play.
- **Data Collection Rules (DCRs) replaced legacy agent config — migrate older deployments.** Customers still on Log Analytics Agent + legacy data sources should migrate to AMA + DCRs. The migration enables table-level tiering, custom log collection, and finer data filtering; it's ~20-60 hours depending on breadth.
- **Dedicated Clusters for 500+ GB/day.** At high ingestion volumes, Dedicated Clusters offer better unit pricing, customer-managed keys (required for some compliance regimes), and cross-workspace queries. Model the break-even at ~500 GB/day sustained.
- **Competitive landscape:**
  - **Datadog** — the premium multi-cloud observability platform. Wins on breadth of integrations, UX polish, multi-cloud consistency. Loses on Azure-native cost (~50-100% more than equivalent Monitor spend) and on depth of Azure-specific features (no Azure Policy integration, no Defender for Cloud co-correlation).
  - **New Relic** — APM-strong competitor with unlimited-user pricing. Wins on pricing model for large user bases; loses on Azure integration depth.
  - **Splunk Observability Cloud / Splunk Cloud** — enterprise incumbent; wins at customers with existing Splunk licenses. Ingestion pricing typically higher than Monitor + Sentinel.
  - **Dynatrace** — APM + AIOps; wins at customers wanting AI-driven anomaly detection. High-touch sales motion.
  - **Grafana Cloud** — OSS-native; wins at Kubernetes-heavy teams. Microsoft's Managed Grafana narrows this gap on Azure.
  - **AWS CloudWatch / CloudTrail** — AWS analog.
- **Positioning vs those competitors:** Monitor's wins are **tenant-native integration** (Entra, Azure Policy, Resource Manager), **Sentinel co-location** (same workspace for ops + security), **Defender correlation** (security posture + telemetry in one query), **table-level tiering** (a genuine cost lever third-party platforms don't match as cleanly), and **no data-egress tax** (competitor SaaS platforms egress all telemetry out of Azure, which bills egress). **Where Monitor loses:** Datadog's multi-cloud UX, Splunk's enterprise maturity + ecosystem, Dynatrace's AI depth, Grafana's OSS flexibility.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure Virtual Machines]] — VM Insights, AMA agent, Diagnostic Settings
- [[Azure Kubernetes Service]] — Container Insights, Managed Prometheus
- [[Azure Container Apps]] — native Log Analytics + App Insights integration
- [[Azure Virtual Network]] — NSG flow logs destination; Network Watcher integration
- [[Azure Firewall]] — log destination
- [[Microsoft Defender for Cloud]] — shared data substrate
- [[Microsoft Sentinel]] — SIEM built on Log Analytics

## External links

- [Azure Monitor documentation](https://learn.microsoft.com/en-us/azure/azure-monitor/)
- [Log Analytics pricing and tiers](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/cost-logs)
- [Azure Monitor pricing](https://azure.microsoft.com/en-us/pricing/details/monitor/)
- [Table-plan options (Basic / Auxiliary / Analytics)](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/basic-logs-configure)
- [Data Collection Rules (DCRs)](https://learn.microsoft.com/en-us/azure/azure-monitor/essentials/data-collection-rule-overview)
- [Managed Prometheus for Azure Monitor](https://learn.microsoft.com/en-us/azure/azure-monitor/essentials/prometheus-metrics-overview)
