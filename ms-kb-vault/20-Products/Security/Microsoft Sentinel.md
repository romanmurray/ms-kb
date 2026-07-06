---
type: product
suite: Security
category: siem
status: ga
pillars: [Security]
deployment-model: [cloud]
aliases: [Sentinel, Azure Sentinel]
part-of:
  - "[[Microsoft Security]]"
related:
  - "[[Microsoft Defender XDR]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Microsoft Security Copilot]]"
  - "[[Microsoft Purview]]"
  - "[[Azure Monitor]]"
tags: [product, security, siem, soar]
url: https://learn.microsoft.com/en-us/azure/sentinel/
---

# Microsoft Sentinel

> **Cloud-native SIEM and SOAR.** Built on Azure Monitor [[Azure]] Log Analytics; consumption-priced on data ingestion. Now GA inside the [[Microsoft Defender XDR]] portal — new Sentinel workspaces auto-onboard since **July 1, 2025**; existing workspaces connect explicitly. The classic Azure portal experience continues to work in parallel today, but **Microsoft will retire it on March 31, 2027** — after that date, Sentinel runs only inside the Defender portal. The 2025-2027 window is a planned transition, not a deprecation surprise.

## What it is

Sentinel is the long-retention multi-source telemetry side of Microsoft's SOC stack. It ingests logs from any source you can route to it (Microsoft + 350+ third-party connectors — firewalls, SaaS, AWS, GCP, on-prem SIEMs, custom REST APIs), holds that data on Azure Log Analytics infrastructure, and runs analytics rules, automation playbooks, hunting queries, workbooks, threat intelligence, and User and Entity Behavior Analytics (UEBA) on top of it. Where [[Microsoft Defender XDR]] is the *correlation layer over Microsoft-first-party security products*, Sentinel is the *long-retention analytics layer over everything else* — and as of mid-2025 they share the Defender portal so SOC analysts work from one pane.

Customers buy Sentinel for three reasons that XDR alone can't solve: ingest from non-Microsoft sources, retain logs for years (regulatory, IR, threat-hunt-back-in-time), and build custom analytics that go deeper than Defender XDR's pre-built attack scenarios.

## Where it surfaces

- **Microsoft Defender portal** (`security.microsoft.com`) — primary surface and the long-term direction. Incidents, advanced hunting, workbooks, hunts, notebooks, threat intelligence, content hub, analytics rules, automation rules, watchlists, and data connectors all live here once a workspace is connected. **As of July 1, 2025 new Sentinel workspaces auto-onboard.**
- **Azure portal** (`portal.azure.com`) — the original Sentinel experience. Still supported today and still required for some workspace-level admin (RBAC, ingestion settings, pricing tier changes). **Retires March 31, 2027** — after that date Sentinel is Defender-portal-only.
- **Microsoft Sentinel data lake** — separate query/notebook surface for low-cost long-retention storage. Notebook sessions and KQL queries against the data lake run inside the Defender portal.
- **Microsoft Graph Security API + Logic Apps + Azure Functions** — programmatic surfaces for automation, integrations, and custom data-ingestion connectors.
- **Sentinel MCP server** — exposes data-lake query, triage, and entity-analyzer tools to AI agents (e.g. Security Copilot, Copilot Studio agents). Installation is free; underlying meters bill normally.

## Cost model

Sentinel is consumption-priced on **data ingested**, not per user, not per device, not per data source. Costs split across an Analytics tier, a Basic / Auxiliary tier, and a Data Lake tier, plus separate meters for retention, automation, graph compute, and MCP entity-analyzer SCUs.

### Three-tier ingestion model

Pricing is tier-based — pick a tier per table based on how the data will be used.

| Tier | What it's for | Query model | Best for |
|---|---|---|---|
| **Analytics Logs** | Real-time analytics, scheduled detections, ML, hunting, workbooks. Fully indexed. | Full KQL with no surcharge | High-signal security telemetry — endpoint, identity, SaaS, firewall events |
| **Basic Logs** | Lower-cost ingestion of high-volume, lower-priority data. Retains analytic queryability with per-query surcharge. | KQL with per-query data-scan charge; 8-day default analytic retention | Verbose telemetry analyzed only when needed (CDN logs, NSG flow logs, IIS access logs) |
| **Auxiliary Logs** | Cheapest tier for raw logs needed mostly for compliance / occasional forensic search. Limited query capability. | Summary KQL only; no real-time analytics | Bulk archival-grade ingestion with very rare query needs |

This three-tier model is the single biggest cost-control lever. Misclassifying high-volume logs as Analytics-tier when they should be Basic or Auxiliary is the most common Sentinel cost-overrun pattern.

### Analytics tier pricing — Pay-as-you-go vs Commitment tier

- **Pay-as-you-go** is the default. Billed per GB ingested; no commitment.
- **Commitment tiers** start at **100 GB/day** and scale up; per-GB rate drops as the tier increases. You pay the committed daily volume regardless of usage; usage above the commitment is billed at the same effective per-GB rate (no penalty overage). Customers raise the tier any time; **lowering a tier is throttled to once every 31 days**. Volume break-even is roughly the 100 GB/day tier — anything north of that should be running on commitment. **Higher commitment tiers extend up to 50,000 GB/day** for the largest enterprise workloads (older 5,000 GB/day ceiling has been raised).

Talk track: customers running ~50-80 GB/day on PAYG should price the 100 GB/day commitment as a forcing function — even if they're slightly under-utilizing the commitment, the per-GB rate drop typically pays for itself.

### Data lake tier (separate component meters)

The Microsoft Sentinel data lake is a low-cost long-retention store for compliance and look-back hunting. It bills on four separate components:

- **Data lake ingestion** — per GB into tables set to data-lake-only retention
- **Data processing** — per GB for transformations (redaction, splitting, filtering, normalization) on data-lake-only ingestion
- **Data lake storage** — per GB / month for data retained past the analytic tier window. Microsoft applies a **6:1 compression ratio** for billing (600 GB raw → bills as 100 GB compressed)
- **Data lake query** — per compute-hour for notebook sessions, notebook jobs, and graph build operations. Available in **12, 32, or 80 vCore pools**.

Once a workspace is onboarded to the data lake, ingestion and storage flow through these meters instead of the older long-term-retention / search / Auxiliary Logs ingestion meters.

### Sentinel graph + MCP entity analyzer

- **Embedded graphs in the Defender and Purview portals** (hunting graph, blast-radius visualization, IRM Data Security Investigations) — **no additional charge**. Powered by Sentinel under the covers but free to use.
- **Custom graphs** — consumption-priced per compute hour. Single graph SKU: 49 vCores for build, 6 vCores for query, 1-minute query minimum.
- **Sentinel MCP server** — installation and configuration are free; data lake KQL queries triggered via MCP tools bill normally on the data lake query meter.
- **MCP entity analyzer SCU bridge** — entity analyzer's AI-reasoning runs consume **[[Microsoft Security Copilot]] SCUs**. **Existing Security Copilot entitlements apply** — including the M365 E5 monthly SCU allocation. Usage above that allocation bills as standard SCU overage. This is a meaningful talking point for E5 customers: the M365 E5 Security Copilot allocation now extends into Sentinel-side AI workflows, not just Defender-portal embedded experiences.
- **MCP triage tool** — no additional charge if Defender / MDE / Sentinel is already onboarded.

### Free data sources

The following are ingested at no charge:

- **Azure Activity Logs**
- **Microsoft Sentinel Health** (SentinelHealth)
- **Microsoft 365 audit logs** — SharePoint activity, Exchange admin activity, Teams (OfficeActivity table)
- **Security alerts** from [[Microsoft Defender XDR]], [[Microsoft Defender for Cloud]], [[Microsoft Defender for Office 365]], [[Microsoft Defender for Identity]], [[Microsoft Defender for Cloud Apps]], [[Microsoft Defender for Endpoint]], [[Microsoft Entra ID Protection]] (alerts only — raw logs from Entra ID and the Defender products are **paid**)
- **Microsoft Defender XDR Benefit** — workspaces with an active M365 E5 / E5 Security entitlement get a free per-user / per-day Defender data ingestion allowance into Sentinel (separate line items appear as "Free Benefit – M365 Defender Analysis"). Often quoted as ~100 MB/user/day; verify the current allowance at quote time.

### Free trial

New Sentinel workspaces get **31 days free** at up to **10 GB/day** ingested. Limit: **20 free-trial workspaces per Azure tenant**. Both Log Analytics ingestion and Sentinel analysis charges are waived during the trial up to the 10 GB/day cap. Automation (Logic Apps), bring-your-own-ML, and data lake charges still bill normally during the trial.

### Retention pricing

- **First 90 days of analytic-tier retention** — included at no charge for any data ingested into the workspace
- **Analytic retention beyond 90 days** — billed at standard Log Analytics retention rates per GB / month
- **Data lake tier retention** — billed via the data-lake-storage meter (6:1 compression applied)
- **Per-table retention overrides** — set different retention windows per table from Data management → Tables

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Sentinel** (this note) | Cloud-native SIEM + SOAR for multi-source telemetry, long retention, custom analytics | Defender XDR | Sentinel ingests from anything (Microsoft + third-party + custom). XDR correlates only Microsoft-first-party security products. They share the Defender portal since July 2025; underneath they're still distinct products with distinct billing. Rule: *"correlate Microsoft security products → XDR. Ingest 60 sources including firewalls, AWS, on-prem → Sentinel."* Most mature SOCs run both. |
| **[[Microsoft Defender for Cloud]]** | Azure / AWS / GCP CNAPP — workload protection + cloud security posture | Sentinel | MDC is a *source* feeding XDR + Sentinel, not a SIEM. MDC alerts are free to ingest into Sentinel; MDC's posture data is not. Don't position MDC as a Sentinel alternative — they're complementary, and most cloud-heavy customers run both. |
| **Sentinel in Azure portal** | The original Sentinel experience | Sentinel in Defender portal | Same product, two surfaces during the 2025-2027 transition. **Azure portal retires March 31, 2027.** Customers still working from Azure portal need a migration plan in their FY2026 or FY2027 plan-of-record. |
| **[[Microsoft Security Copilot]]** | Generative-AI SOC assistant priced on SCU consumption | Sentinel | Security Copilot is an *AI layer* over Sentinel + XDR + other security portals. Sentinel without Security Copilot is still a SIEM; Security Copilot without Sentinel is not a SIEM. Sentinel's MCP entity analyzer is a bridge — entity analyzer reasoning consumes the customer's Security Copilot SCU allocation. |
| **Splunk Enterprise Security / IBM QRadar / Elastic Security / LogRhythm / Sumo Logic / Google Chronicle** | Classical / next-gen SIEMs | Sentinel | Direct competitors. Splunk is the volume incumbent in large enterprises; QRadar in regulated finance / government; Chronicle in Google-shop accounts; Elastic in self-hosted / open-source-leaning shops. Sentinel wins where the customer is already Microsoft-centric for security (M365 E5 + Defender stack) and the SIEM choice naturally consolidates onto the same platform. Loses on raw scale at the very top end (multi-PB/day) and on incumbency. |
| **Azure Monitor / Log Analytics** | The platform Sentinel runs on | Sentinel | Log Analytics workspaces hold the data. Sentinel adds the security analytics layer (UEBA, fusion ML, hunting, content hub, automation) on top. A Log Analytics workspace can exist without Sentinel; Sentinel cannot exist without a Log Analytics workspace. Sentinel's billing rolls Log Analytics ingestion into a single `Sentinel` line item under simplified pricing tiers (post-July 2023 workspaces). |
| **Defender XDR Sentinel-as-data-source** | XDR consuming Sentinel telemetry directly | Sentinel-the-product | When XDR + Sentinel are unified in the Defender portal, Defender's hunting reaches into Sentinel data automatically. This is *one feature* of the unified portal — not a replacement for Sentinel's analytics rules, automation, or workbooks. |

**Rule of thumb:** if the question is "what's our SIEM" → Sentinel. If it's "where does the SOC work day-to-day on Microsoft security incidents" → the Defender portal (with Sentinel + XDR connected inside it). If it's "which one do we cut" → ask which sources matter; Sentinel for breadth, XDR for Microsoft-first-party depth.

## Recommended companions

- **[[Microsoft Defender XDR]]** — unify in the Defender portal; XDR adds Microsoft-first-party correlation depth Sentinel can't match alone. The 2025-2027 unified-SecOps story is the lead pitch for any new Sentinel deployment.
- **[[Microsoft Defender for Cloud]]** — extends coverage to Azure / AWS / GCP workloads. MDC alerts ingest free; MDC posture and cloud-workload-protection telemetry into Sentinel for hunting / long retention is paid.
- **[[Microsoft Security Copilot]]** — incident summarization, KQL generation, hunting assistance, executive write-ups inside Sentinel surfaces. M365 E5 customers already have an SCU allocation — the MCP entity analyzer extends that allocation into Sentinel-side AI workflows.
- **[[Microsoft Purview]] (eDiscovery, Insider Risk Management, Data Security Investigations)** — embedded graph experiences in Purview run on Sentinel under the covers (free); paid IRM signals enrich Sentinel hunting.
- **[[Azure Monitor]]** — Log Analytics is the substrate. Many Sentinel customers consolidate non-security operational logs into the same workspace for cost savings (be careful: Sentinel's per-GB rate applies to all data in a Sentinel-enabled workspace, so co-locating ops logs without a separate workspace can backfire).

## VAR positioning

- **Lead with the unified-SecOps story.** Since July 2025 new Sentinel workspaces auto-onboard to the Defender portal — XDR + Sentinel + Security Copilot in one pane is the current-state experience, not a roadmap promise. Customers still thinking about Sentinel-vs-XDR as a choice are working from a 2023 mental model. The pitch is *one portal, one incident queue, Sentinel handles the long-retention multi-source side, XDR handles Microsoft-first-party correlation, Security Copilot on top*. This is the highest-leverage talk track for 2026 SOC conversations.
- **March 2027 Azure-portal retirement is a planning conversation right now.** Customers running Sentinel out of the Azure portal today have ~11 months of plan-and-execute window. Surface this in every Sentinel renewal — it's not optional and the migration touches automation playbooks, RBAC scopes, custom workbooks, and analyst muscle memory. This is real services revenue.
- **Three-tier ingestion is the cost-control conversation.** The most common Sentinel cost-overrun pattern is verbose tables (CDN logs, NSG flow logs, IIS access logs, certain firewall categories) ingested as Analytics-tier when they should be Basic or Auxiliary. A first-pass tier audit on existing customers typically cuts ingestion bills 20-40% without losing security value. Pair with the data lake tier for compliance retention. Run this analysis at every QBR.
- **Commitment-tier math.** PAYG customers north of ~70 GB/day should be on the 100 GB/day commitment. Above 200 GB/day, every step up the tier ladder cuts the effective per-GB rate. The new ceiling at **50,000 GB/day** opens the very-large-enterprise conversation that previously broke against the 5,000 GB/day cap. Walk customers through the per-tier effective rate (commitment $/day ÷ tier GB/day) — most haven't seen this math.
- **The MCP entity analyzer + Security Copilot SCU bridge is the AI-extension upsell.** M365 E5 customers already have an SCU allocation that today only feels useful inside the Defender portal embedded experiences. Sentinel MCP entity analyzer extends that same SCU pool into Sentinel hunting and triage — meaning an existing E5 customer can light up AI-powered entity reasoning across Sentinel without buying additional Security Copilot capacity. Customers running heavy entity-investigation workflows will then push past the E5 allocation, which is the SCU overage upsell (provisioned + on-demand SCUs).
- **SIEM-replacement deployment-services pitch.** Sentinel migrations from Splunk / QRadar / LogRhythm are 6-18 month engagements. Scope includes connector parity (every existing data source needs a Sentinel connector — built-in, custom, or replaced via Logic Apps / Azure Functions), parity for analytics rules (Splunk SPL → Sentinel KQL is **not** mechanical translation; it's re-authoring against a different data model), playbook re-implementation in Logic Apps, dashboard / workbook re-creation, and analyst training. Don't underbid the migration; the technical scope is real.
- **Competitive landscape:**
  - **Splunk Enterprise Security** — the volume incumbent. Sentinel wins on Microsoft-shop economics (E5 customers already have free Defender alerts + UEBA + Security Copilot allocation flowing in) and on cloud-native scale at the data lake. Splunk wins on raw ingest scale at the very top end and on customer incumbency. Most large-enterprise migrations are multi-year, partial replacements rather than full cutovers.
  - **IBM QRadar** — strong in regulated finance / government (FedRAMP-equivalent QRadar deployments). Sentinel competes well in cloud-first government accounts; QRadar wins in on-prem-heavy workloads.
  - **Google Chronicle / Chronicle SecOps** — Google-shop SOC tool. Sentinel wins where M365 / Azure is the primary cloud; Chronicle wins where Google Workspace + GCP is.
  - **Elastic Security** — open-source-friendly self-hosted angle. Sentinel wins where the customer doesn't want to operate the SIEM platform.
  - **Sumo Logic / LogRhythm / Exabeam** — niche / mid-market. Rare head-to-head with Sentinel in enterprise.
  - **Arctic Wolf / eSentire / Expel / Red Canary** — managed SOC providers, **not direct competitors**. These MSSPs often run *on top of* Sentinel + Defender XDR for Microsoft-shop customers — partner opportunity for VAR-MSSP motion, not a competitive threat.
- **Don't sell Sentinel against an incumbent SIEM cold.** The realistic shape is **Sentinel as the Microsoft-side SIEM for cloud + identity + endpoint + Defender-stack data; legacy SIEM for everything else; Sentinel as the bridge** until the customer is ready for a multi-year consolidation conversation. The customers who try to do a Splunk-to-Sentinel cutover in one quarter end up running both for two years anyway — plan for the parallel-running phase up front.

## Talking points

- **March 31, 2027** — Azure portal Sentinel experience retires. Plan migration to Defender portal in FY2026 / early FY2027.
- **July 1, 2025** — new Sentinel workspaces auto-onboard to the Defender portal; existing workspaces connect manually.
- **Three-tier ingestion** (Analytics / Basic / Auxiliary) is the single biggest cost-control lever — audit verbose tables on every customer at QBR cadence.
- **Commitment tier starts at 100 GB/day**; ceiling now **50,000 GB/day** (was 5,000). Higher tiers cut effective per-GB rates significantly.
- **Sentinel data lake** has four separate meters (ingestion, processing, storage, query); 6:1 compression ratio applied to storage; query compute in 12 / 32 / 80 vCore pools.
- **MCP entity analyzer consumes Security Copilot SCUs** — extends the M365 E5 monthly allocation into Sentinel-side AI workflows. Overage bills as standard SCU overage.
- **Defender XDR Benefit** — M365 E5 / E5 Security customers get a free Defender-data ingestion allowance into Sentinel. Verify the per-user-per-day figure at quote time.
- **Free data sources include** all M365 audit logs (SharePoint / Exchange / Teams), Defender-product alerts, Entra ID Protection alerts, Azure Activity logs.
- **Sentinel-vs-XDR isn't a choice anymore** — they share the Defender portal. Rule: ingest from non-Microsoft sources or retain past 30 days → Sentinel; correlate Microsoft security products → XDR. Run both.

## Related

- [[Microsoft Defender XDR]] — unified portal since July 2025; XDR adds Microsoft-first-party correlation depth
- [[Microsoft Defender for Cloud]] — Azure / AWS / GCP workload signals; alerts ingest free, posture telemetry paid
- [[Microsoft Security Copilot]] — AI assistant for SOC workflows; SCU allocation bridges into Sentinel via MCP entity analyzer
- [[Microsoft Purview]] — eDiscovery + Insider Risk Management signals; embedded graph experiences run on Sentinel
- [[Azure Monitor]] — Log Analytics is Sentinel's substrate

## External links

- [Sentinel overview (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/sentinel/overview)
- [Plan costs and understand pricing and billing (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/sentinel/billing)
- [Data tiers in Microsoft Sentinel (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/sentinel/log-plans)
- [Microsoft Sentinel data lake (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-lake-overview)
- [Sentinel cost estimator (Microsoft pricing)](https://www.microsoft.com/en-us/security/pricing/microsoft-sentinel/cost-estimator)
- [Sentinel pricing page (Azure)](https://azure.microsoft.com/en-us/pricing/details/microsoft-sentinel/)
- [Connect Sentinel to the Defender portal (Microsoft Learn)](https://learn.microsoft.com/en-us/unified-secops/microsoft-sentinel-onboard)
- [Azure portal retirement timeline (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/sentinel/overview#microsoft-sentinel-in-the-azure-portal-retirement-timeline)
