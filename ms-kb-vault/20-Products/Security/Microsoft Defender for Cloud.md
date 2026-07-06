---
type: product
suite: Azure
category: threat-protection
status: ga
pillars: [Azure, Security]
deployment-model: [cloud]
aliases: [MDC, Defender for Cloud, ASC, Azure Security Center]
related:
  - "[[Microsoft Defender XDR]]"
  - "[[Microsoft Defender for AI]]"
  - "[[Microsoft Defender for Endpoint]]"
  - "[[Microsoft Sentinel]]"
  - "[[Microsoft Purview DSPM for AI]]"
  - "[[Azure Machine Learning]]"
tags: [product, azure, security, cnapp, cspm, cwpp, defender]
url: https://learn.microsoft.com/en-us/azure/defender-for-cloud/
---

# Microsoft Defender for Cloud

> **Microsoft's CNAPP (Cloud Native Application Protection Platform) for Azure, AWS, GCP, and hybrid.** Combines **CSPM** (posture), **DevSecOps** (code-pipeline security across GitHub / Azure DevOps / GitLab), and **CWPP** (workload protection — Servers, Containers, Storage, Databases, Key Vault, App Service, APIs, AI Services). Enabled per-subscription; sub-plans enabled independently; **per-billable-resource consumption pricing** (not per-seat). Alerts and posture findings surface into [[Microsoft Defender XDR]]. Portal migration in progress — some features already live in the Defender portal; more landing over time. (Formerly **Azure Security Center** — the ASC name is deprecated but still appears in older docs.)

*Filed under Security for buyer-conversation navigation; `suite: Azure` reflects technical parentage.*

## What it is

A top-level umbrella product in the Defender family. Unlike the endpoint / email / identity / cloud-apps Defender products (which ship as seat-licensed SKUs under the M365 Defender XDR umbrella), MDC is **Azure-native and cross-cloud, priced per resource, and enabled plan-by-plan on each Azure subscription**. Microsoft positions it explicitly as a CNAPP — one product that covers posture, DevSecOps, and runtime workload protection, with each capability mapped to a specific sub-plan.

**Three pillars** (per Microsoft's current framing):

1. **Cloud Security Posture Management (CSPM)** — misconfigurations, compliance, attack-path analysis, secure score. Foundational CSPM is **free**; advanced capabilities require the paid **Defender CSPM** plan.
2. **Development Security Operations (DevSecOps)** — code-level security across multi-pipeline environments (GitHub, Azure DevOps, GitLab). IaC scanning, exposed-secrets detection, PR annotations, code-to-cloud mapping. Basic recs in free tier; advanced DevOps features (PR annotations, code-to-cloud, attack paths for DevOps) require paid Defender CSPM.
3. **Cloud Workload Protection Platform (CWPP)** — runtime threat detection for VMs, containers, storage, databases, Key Vault, App Service, APIs, and AI services. Each covered by a **separate per-resource-priced Defender plan**.

Plus an adjacent **AI security** slice (AI SPM via Defender CSPM, plus AI threat protection as a separate plan — covered below in the plan list).

## Defender for Cloud plans (all sub-plans)

Eleven plans today (Foundational CSPM as the always-on free baseline plus 10 paid plans), each independently togglable per subscription. Where a plan has its own note, it's linked; otherwise stub-listed here. Tags: **GA** unless noted.

- **Foundational CSPM** — free, enabled by default on any Defender-for-Cloud-onboarded subscription. Asset inventory, secure score, MCSB compliance, recommendations, multi-cloud connect (AWS, GCP), workflow automation, basic DevOps recs. **GA.**
- **Defender CSPM** (paid) — adds **AI security posture (AI SPM)** for Azure AI workloads (separate from Defender for AI Services threat detection — see Not the same as), plus **agentless VM + container + Kubernetes vulnerability scanning, VM secrets scanning, attack path analysis, cloud security explorer (risk hunting), critical assets protection, DSPM + sensitive data scanning, EASM (external attack surface management), API security posture, internet exposure analysis, risk prioritization, governance at scale, regulatory compliance assessments, custom recommendations, serverless protection, ServiceNow integration (Preview), AKS security dashboard (Preview), PR annotations, code-to-cloud mapping (containers + IaC).** **GA.**
- **Defender for Servers** (P1 / P2) — threat detection + advanced defenses for Windows/Linux VMs across Azure, AWS, GCP, and on-premises. P2 adds just-in-time network access, file integrity monitoring, vulnerability assessment, and (for new subscriptions) DNS alerts rolled in. **GA.**
- **Defender for Containers** — environment hardening, vulnerability assessment, runtime protection for Kubernetes (Azure AKS, EKS, GKE, IaaS Arc-enabled clusters). **GA.**
- **Defender for Storage** — malware scanning on blob uploads, storage-specific threat detection, sensitive-data-leakage alerts, Shared Access Signature (SAS) token misuse detection. **GA.**
- **Defender for SQL / Databases** — covers Azure SQL Database, SQL servers on machines, open-source relational databases (PostgreSQL, MySQL, MariaDB), Azure Cosmos DB. Distinct sub-meters per database type. **GA.**
- **Defender for Key Vault** — threat detection on Key Vault access patterns. **GA.**
- **Defender for App Service** — threat detection for Azure App Service web apps and APIs. **GA.**
- **Defender for APIs** — API security posture, vulnerability prioritization, real-time threat detection for APIs managed through Azure API Management. **GA.**
- **Defender for Resource Manager** — detects suspicious ARM operations (unusual role assignments, resource creation patterns). **GA.**
- **[[Microsoft Defender for AI|Defender for AI Services]]** — threat detection for Azure OpenAI + Azure AI Model Inference models (GA) and Microsoft Foundry Agent Service (Preview). Separate note with full depth — see that note for alert catalog, GA/preview breakdown, pricing (per-token), and VAR positioning.

**Not in the main plan table anymore:** **Defender for DNS**. As of 2023-08-01, existing Defender-for-DNS subscriptions can continue as standalone; **new subscriptions get DNS alerts rolled into Defender for Servers P2**. The protection scope didn't change; the billing/bundling did. Watch for grandfathered customers.

## Cost model

- **Per billable resource, consumption-priced. Not per-seat, not bundled in any M365 or E5 SKU.** Each plan meters on specific Azure / AWS / GCP resource types:
  - **Azure billable:** VMs, VM scale sets, classic VMs (excludes deallocated VMs and Databricks VMs), storage accounts with active containers/shares, SQL / PostgreSQL / MySQL / MariaDB / Synapse
  - **AWS billable:** EC2 (excludes deallocated), S3 buckets, RDS instances
  - **GCP billable:** Compute instances / instance groups (excludes non-running), storage buckets (excludes nearline/coldline/archive), Cloud SQL
- **Free tier (Foundational CSPM) is always on** once Defender for Cloud is enabled on the subscription — no hidden cost, no trial countdown. Customers should enable Defender for Cloud on all Azure subscriptions regardless of whether they intend to buy paid plans; the free posture is worth having.
- **Paid plans are independently priced** — current per-resource rates live on the [Defender for Cloud pricing page](https://azure.microsoft.com/pricing/details/defender-for-cloud/). Verify before quoting; Microsoft adjusts these periodically and several plans have had pricing changes post-GA.
- **Defender for AI Services is per-token, not per-resource** — the only plan in the family that meters on data volume rather than resource count. See the Defender for AI note for details.
- **Most plans include a 30-day free trial** when first enabled on a subscription — useful for POVs.
- **Government clouds:** Defender CSPM is available in Azure Government and Azure Government Secret. Individual workload plans (Servers, Containers, etc.) vary — verify per-plan on the support matrix. Defender for AI Services is **commercial only**.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Defender for Cloud** (this note) | Azure-native CNAPP — CSPM + DevSecOps + CWPP across Azure, AWS, GCP, hybrid | [[Microsoft Defender XDR]] | MDC protects **cloud workloads** (VMs, containers, storage, databases, AI services, etc.) at the subscription / resource level. Defender XDR is the **SOC portal** where MDC alerts (and endpoint / email / identity / cloud-apps alerts) get correlated. Complementary, not overlapping. MDC is a *source*; XDR is a *destination*. |
| **MDC's "DSPM" feature** (inside Defender CSPM) | Data Security Posture Management for cloud data — scans Azure/AWS/GCP datastores for sensitive data, maps blast radius | [[Microsoft Purview DSPM for AI]] | Two completely different products sharing the "DSPM" name. **MDC's DSPM** lives inside Defender CSPM and covers the **cloud data estate** (storage, databases, data lakes across Azure/AWS/GCP). **[[Microsoft Purview DSPM for AI]]** is a Purview-family product that covers **AI interaction surfaces** (prompts, Copilot usage) and is licensed via M365 E5 / E5 Compliance. They don't replace each other — customers with both cloud data and AI interaction risk need both. Don't quote one thinking it covers the other's scope. |
| **MDC's "AI SPM"** (inside Defender CSPM) | AI Security Posture Management — discovers gen AI workloads in Azure/AWS/GCP, generates an AI BOM, flags vulnerabilities in AI resources | [[Microsoft Defender for AI]] (the sub-plan, AI threat protection) | **AI SPM** (posture) is part of Defender CSPM — identifies gen AI workloads and their vulnerabilities before they're attacked. **Defender for AI Services** (threat protection) is a separate Defender for Cloud plan — detects attacks against gen AI workloads in real time. Both live under MDC's roof; one is *preventive posture* (CSPM), one is *runtime detection* (CWPP). |
| **Azure Security Center (ASC)** | Old name for Defender for Cloud | MDC | Rebranded. ASC is deprecated. Older Microsoft docs, Azure Policy definitions, and some third-party integrations still say "Azure Security Center" — same product. |
| **[[Microsoft Defender for Endpoint]]** (MDE) | EDR for Windows/macOS/Linux/iOS/Android endpoints — seat-licensed | MDC's Defender for Servers | Defender for Servers **uses MDE** under the hood to protect VMs, with added Azure-native integration (just-in-time access, FIM, vulnerability assessment). MDE is a license; Defender for Servers is a plan that deploys MDE on servers with additional Azure context. Customers sometimes double-license; only Defender for Servers is needed for VM protection. |
| **[[Microsoft Sentinel]]** | Cloud-native SIEM/SOAR | MDC | Sentinel is a separate Azure product that ingests from many sources including MDC. Sentinel = SIEM (multi-source, long-retention, custom analytics, KQL hunting at scale). MDC = CNAPP (workload-specific detection + posture). Customers commonly run both: MDC for cloud posture/CWPP, Sentinel for cross-source SIEM. Alerts from MDC flow into Sentinel. |
| **Wiz / Prisma Cloud / Orca / Lacework / CrowdStrike Falcon Cloud Security** | Competing CNAPPs | MDC | See VAR positioning below — this is the most contested category in the Defender family by a meaningful margin. |

**Rule of thumb:** if the question is "is my Azure (or AWS or GCP) resource configured safely and being attacked" → MDC. If it's "correlate signals across the SOC" → Defender XDR. If it's "run long-retention analytics across all sources" → Sentinel. Many customers need all three.

## Where it surfaces

- **Azure portal** (`portal.azure.com` → Microsoft Defender for Cloud) — primary admin surface for enabling plans, viewing recommendations, managing posture. Still the primary portal for most capabilities as of docs updated 2026-04-19.
- **Microsoft Defender portal** (`security.microsoft.com`) — **migration in progress**: Microsoft is expanding MDC into the unified Defender portal. Some features already live there (alerts, incidents, some posture views). Docs carry a portal-pivot indicator. **Expect customers to see both portals for now**; roadmap is for Defender portal to become the primary over time.
- **Microsoft Defender XDR** — MDC alerts flow into XDR incidents for cross-source correlation (endpoint, email, identity, cloud-apps, cloud).
- **Azure Monitor / Log Analytics** — MDC can continuously export alerts and findings for custom reporting or third-party SIEM.
- **[[Microsoft Sentinel]]** — native Data Connector; MDC alerts land as Sentinel incidents.
- **ServiceNow** (Preview, Defender CSPM only) — native bidirectional ticketing integration.

## Prerequisites

- Azure subscription with Defender for Cloud enabled (Foundational CSPM turns on automatically on enablement; no cost).
- Owner or Contributor role on the subscription to enable paid plans.
- For multi-cloud: AWS account / GCP project connected via the Defender for Cloud multi-cloud connectors (agentless).
- For hybrid: Azure Arc agent on on-premises or other-cloud VMs.
- For DevOps coverage: GitHub / Azure DevOps / GitLab connected via the DevOps connectors.
- Most individual paid plans have their own additional prereqs (e.g., Defender for Containers requires specific cluster roles; Defender for APIs requires API Management) — verify per plan at enablement time.

## Recommended companions

Not prerequisites — but MDC is substantially more useful when paired with these:

- **[[Microsoft Defender XDR]]** — the SOC pane-of-glass; MDC alerts correlate poorly in isolation, well in XDR alongside endpoint / identity / email signals
- **[[Microsoft Sentinel]]** — SIEM for long-retention analytics and cross-source correlation beyond what XDR covers
- **[[Microsoft Defender for Endpoint]]** — for customers who also have endpoint coverage needs; MDC's Defender for Servers uses MDE under the hood so there's operational alignment
- **[[Microsoft Purview DSPM for AI]]** — the M365-side AI governance layer; MDC's AI SPM covers Azure AI workload posture, Purview DSPM for AI covers Copilot / M365 Copilot / third-party AI usage. Both together give full AI security coverage
- **Azure Policy** — MDC's recommendations deploy as Azure Policy assignments; customers already running Azure Policy at scale benefit most

## VAR positioning

- **The headline pitch: MDC is the default CNAPP for any Azure-majority customer.** For customers on Azure (or Azure plus AWS or GCP) buying cloud security tooling, MDC is the native option — tenant-integrated, priced on the Azure meter, alerts flowing directly into Defender XDR and Sentinel, no separate console, no separate policy language. Against pure-play CNAPPs this is the **operational simplification** pitch. Against doing nothing this is **"turn on Foundational CSPM today, it's free, then price the paid capabilities against observed workload posture."**
- **The free-tier-as-wedge move.** Foundational CSPM is genuinely free and reasonably capable on its own (asset inventory, MCSB compliance, secure score, multi-cloud connect). **Always enable it during discovery.** It generates a concrete posture report on the customer's own environment inside a week — which almost always surfaces findings that justify a paid-plan conversation.
- **Plan-by-plan quoting, not all-or-nothing.** Unlike seat-licensed products, MDC plans are enabled independently. A common starting quote is **Defender CSPM + Defender for Servers** — covers posture plus VM workload, which is most customers' biggest attack surface. Add Defender for Containers / Storage / APIs / AI as those workloads grow. Don't try to price all 10 plans at once — customer will bounce on total number without understanding per-resource cost.
- **Pair MDC with Defender XDR for the full SOC story.** MDC alerts in isolation land in the Azure portal and Defender portal, but the real SOC win comes from correlation with Defender for Endpoint / Office / Identity / Cloud Apps inside Defender XDR. For a customer already on M365 E5 (which includes Defender XDR), MDC completes the CNAPP story to round out the cloud side.
- **AI SPM vs Defender for AI vs Purview DSPM for AI — explain the three, pick the one(s) that fit.** Customers with gen AI workloads often need all three: **AI SPM** (part of Defender CSPM) for posture, **Defender for AI Services** (separate plan) for threat detection on Azure AI, **[[Microsoft Purview DSPM for AI]]** (separate E5 product) for governance over M365 Copilot usage. These don't replace each other. Skipping the disambiguation at pitch time burns trust later. See the Defender for AI note and the Purview DSPM for AI note for the drill-in on each.
- **Portal migration caveat.** Microsoft is actively moving MDC features from the Azure portal into the unified Defender portal. **Position as in-flight**: admins should expect both portals during the transition; long-term, Defender portal becomes primary. This matters for customer IT-admin training budgets — don't promise a single-portal experience today.
- **Multi-cloud really works — but verify plan coverage per cloud.** AWS and GCP coverage is GA, via agentless connectors, with most plans covering all three clouds. A handful of capabilities are Azure-only (API security posture, AKS dashboard). For an AWS-or-GCP-heavy customer, MDC is a real alternative to Wiz / Prisma Cloud / Orca — especially if they're on Azure AD / Entra for identity. **Where Microsoft loses multi-cloud deals:** customers with no Azure footprint at all, customers who want CNAPP consoles outside a hyperscaler, customers who weigh vendor neutrality heavily.
- **Competitive landscape — the CNAPP category is the most contested in the Defender family:**
  - **Wiz** — the market-leading CNAPP pure-play. Strong on agentless posture, attack-path graph, and multi-cloud parity. Announced acquisition by Google Cloud in 2024 (~$32B); deal remains in regulatory review through 2025-2026, expected to close. Wins against MDC in multi-cloud-heavy accounts, in accounts with regulatory concerns about Microsoft, and in accounts that hired a dedicated cloud-security team recently (Wiz is often the team's preferred tool). **Most common competitor for MDC in net-new deals.**
  - **Palo Alto Prisma Cloud** — mature CNAPP with strong CWPP heritage (Twistlock acquisition). Wins where customer is Palo Alto shop already; loses on Microsoft-tenant integration depth.
  - **CrowdStrike Falcon Cloud Security** — CrowdStrike's CNAPP extension. Wins in CrowdStrike-shop accounts, especially where EDR is already Falcon. Loses on CSPM depth vs Wiz / MDC.
  - **Orca Security** — strong on agentless posture and "SideScanning" (snapshot-based VM analysis without agents). Wins where customer can't or won't deploy agents; smaller install base in Microsoft shops.
  - **Lacework** — posture + workload runtime, aquired by Fortinet August 2024. Integration trajectory uncertain; use for competitive intelligence only.
  - **Check Point CloudGuard** — CNAPP with strong networking heritage. Wins in Check Point shops.
  - **Aqua Security** — container-security pure-play with broader CWPP. Wins in Kubernetes-heavy customers where container depth matters more than general CNAPP.
  - **Sysdig Secure** — container + CDR (cloud detection and response). Wins on runtime container visibility.
- **Positioning vs those competitors:** Microsoft's differentiator is **tenant-native integration** — MDC alerts flow into the same Defender XDR portal as endpoint / identity / email alerts, posture findings light up the same secure-score surface customers already use for Azure AD / Intune, and billing lives on the Azure meter. For an Azure-majority Microsoft-shop customer that's a significant operational win — **one identity provider, one SIEM pane, one billing relationship, one vendor contract**. **Where Microsoft loses:** net-new deals where the customer has invested in a dedicated cloud-security program, multi-cloud customers with small Azure footprints, or customers with a declared "vendor diversification" stance. Wiz specifically has earned cross-cloud parity in ways MDC hasn't fully matched — honest positioning saves the relationship when the customer is already leaning Wiz.
- **Category-level move: the free Foundational CSPM tier makes MDC the default baseline even for customers who pick a pure-play CNAPP.** Encourage customers to enable Foundational CSPM regardless of their primary CNAPP choice — it's free, it generates a no-cost posture signal on Azure resources, and it provides a fallback telemetry source even if the primary tool is Wiz or Prisma Cloud.

## Related

- [[Microsoft Defender XDR]] — SOC portal destination for MDC alerts
- [[Microsoft Defender for AI]] — MDC sub-plan for gen AI threat detection (separate note — full depth)
- [[Microsoft Defender for Endpoint]] — deployed on VMs under Defender for Servers
- [[Microsoft Sentinel]] — SIEM companion; MDC alerts flow into Sentinel incidents
- [[Microsoft Purview DSPM for AI]] — distinct DSPM product (Purview family, M365 E5 / E5 Compliance); don't confuse with MDC's DSPM feature
- [[Azure Machine Learning]] — covered by AI model security scanning in Defender CSPM

## External links

- [Defender for Cloud overview (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-cloud-introduction)
- [CSPM plan comparison — Foundational vs Defender CSPM](https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-cloud-security-posture-management)
- [Defender for Cloud pricing (Azure)](https://azure.microsoft.com/pricing/details/defender-for-cloud/)
- [Cost calculator (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/defender-for-cloud/cost-calculator)
- [Support matrix for cloud environments](https://learn.microsoft.com/en-us/azure/defender-for-cloud/support-matrix-defender-for-cloud)
