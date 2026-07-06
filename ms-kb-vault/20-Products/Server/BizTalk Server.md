---
type: product
suite: Server
category: integration
status: ga
pillars: [Azure]
deployment-model: [on-prem]
aliases: [Microsoft BizTalk Server, BizTalk, BizTalk 2020, BizTalk Server 2020, BizTalk 2016, BizTalk 2013, BTS]
related:
  - "[[Azure Logic Apps]]"
  - "[[Azure Service Bus]]"
  - "[[Azure API Management]]"
  - "[[Azure Functions]]"
  - "[[Microsoft Power Automate]]"
  - "[[Windows Server]]"
  - "[[SQL Server]]"
  - "[[Software Assurance]]"
  - "[[Volume Licensing]]"
  - "[[Visual Studio]]"
tags: [product, server, on-prem, integration, sunset]
url: https://learn.microsoft.com/en-us/biztalk/install-and-config-guides/biztalk-server-2020-whats-new-and-installation
---

# BizTalk Server

> **Microsoft's on-premises enterprise integration / B2B / EDI platform** — message broker, orchestration engine, EAI / ETL adapters, business rules, and BAM (Business Activity Monitoring) running on customer-owned [[Windows Server]] hosts with a [[SQL Server]] back-end. **BizTalk Server 2020 is the final version** — Microsoft has confirmed no future BizTalk releases. Mainstream support runs through **April 11, 2028**, extended support through **April 9, 2030**, with all sales and support ending in 2030. Microsoft's named successor is **[[Azure Logic Apps]] / Azure Integration Services** — the migration story explicitly preserves BizTalk maps, schemas, rules, and custom code, plus 1,400+ connectors. Customers running BizTalk in 2026 have a clear, predictable runway to plan modernization; new integration projects should default to Azure Integration Services.

## What it is

BizTalk Server is the **on-premises** integration platform Microsoft built for line-of-business EAI, B2B / EDI exchange, and process orchestration across heterogeneous enterprise systems. The classic BizTalk shape — pipelines + ports + adapters in front of a **MessageBox** SQL database, with **orchestrations** (XLANG/s long-running workflows) consuming and producing messages, **maps** (XSLT-based) transforming between schemas, the **Business Rules Engine (BRE)** evaluating policy, and **BAM** capturing process telemetry — has been Microsoft's enterprise-integration anchor since the early 2000s and remains widely deployed in regulated, supply-chain, and large-enterprise IT estates.

In 2026 BizTalk customers fall into three patterns: (1) running mature, mission-critical integration estates with deep adapter / EDI investment that haven't yet been re-platformed; (2) running BizTalk specifically for healthcare (HL7 / X12 837 / 270/271), retail (X12 / EDIFACT trading-partner exchange), or financial-services (SWIFT, FIX) workloads where the BizTalk Accelerator products do real work; (3) running BizTalk as the integration backbone for SAP, Oracle, JD Edwards, PeopleSoft, or Siebel adapter-driven scenarios. **All three patterns now have a defined migration window — Microsoft's commitment is the runway to 2030, not a path beyond it.**

## Lifecycle and the 2030 commitment

| Listing | Mainstream end | Extended end | End of support |
|---|---|---|---|
| **BizTalk Server 2020** *(final version — Branch / Standard / Enterprise / Developer editions)* | **April 11, 2028** | **April 9, 2030** | **April 10, 2030** |
| **BizTalk Server 2016** | retired Jan 11 2022 | retired Jan 12 2027 | extended-support remaining; no new investment |
| **BizTalk Server 2013 / 2013 R2** | retired | retired | unsupported |
| **BizTalk Server 2010 / 2009 / 2006 R2 / 2006 / 2004 / 2002 / 2000** | retired | retired | unsupported |

Microsoft's October 2025 lifecycle update **extended BizTalk Server 2020 mainstream support from January 9, 2024 to April 11, 2028** — a multi-year runway extension specifically intended to give customers time to plan the move to Azure Integration Services. The accompanying Microsoft commitment was unambiguous: **BizTalk Server 2020 will be the final version of BizTalk Server.** No new versions will be released. **April 10, 2030 is the actual end** — security updates and technical assistance stop. There is **no paid ESU program** for BizTalk Server.

The practical 2026 calendar:
- **Today through April 11, 2028** — mainstream support: security + non-security updates, customer-facing fixes.
- **April 11, 2028 through April 9, 2030** — extended support: security updates only (paid hotfix program available for non-security defects).
- **April 10, 2030 onward** — fully unsupported. Vulnerabilities discovered after that date will not be patched.

## Editions

| Edition | Positioning | Notes |
|---|---|---|
| **Enterprise** | Production at scale; unlimited cores, all adapters, all features | High-end; per-core licensing under Volume Licensing. Channel pricing in 2025–2026 has consistently been north of $11K/core; **no public MSRP** — quote at order time through EA / MCA-E / CSP / Open Value. |
| **Standard** | Mid-market production; capped at 5 applications and 5 trading partners | Per-core licensing; channel pricing typically ~$5K–$6K/core. Caps make it unsuitable for sprawling estates. |
| **Branch** | Hub-and-spoke deployments — small remote / branch BizTalk nodes feeding a central Standard / Enterprise hub | Per-core licensing at low end; rare in greenfield 2026 sales. |
| **Developer** | Free; non-production use only | Available via Visual Studio Subscriptions ([[Visual Studio Enterprise]] dev/test entitlement, [[MSDN Platforms]]); **not** for production. |

**Software Assurance is the relevant attach** for BizTalk customers — provides version-rights protection (which now matters less because there are no future versions), License Mobility for moving qualifying licenses to authorized cloud hosting partners, and Problem Resolution Support. **License Mobility is real** — BizTalk Server licenses can move to authorized hosters via the [[Software Assurance]] License Mobility program, useful for customers consolidating from self-hosted to third-party-hosted before a wider Azure migration.

## Architecture

- **MessageBox database** — the SQL Server table-driven message store at the heart of every BizTalk farm. Messages flow through pipelines into the MessageBox, are subscription-routed to orchestrations or send ports, and exit via outbound pipelines. **Concurrent MessageBox load is the typical scaling bottleneck** in heavy-throughput estates.
- **Pipelines** — receive / send pipeline stages (decode, disassemble, validate, party resolution / encode, assemble, encrypt). Custom pipeline components written in C#.
- **Ports + adapters** — receive ports / locations and send ports glued to adapters. Native adapters cover HTTP / HTTPS, SOAP, WCF, REST, FTP / SFTP, FILE, MQSeries, MSMQ, POP3, SMTP, SQL, Oracle DB, ODBC, SAP, Siebel, PeopleSoft, JD Edwards EnterpriseOne / OneWorld, MQ, plus the EDI adapters for X12 / EDIFACT / HL7.
- **Orchestrations (XLANG/s)** — long-running workflows expressed as visual schedules; persist state to SQL between dehydration / rehydration cycles. The deepest BizTalk discriminator vs message-broker-only competitors.
- **Maps** — XSLT-driven schema transformations between source and target XML schemas. The largest reusable artifact category in most BizTalk migrations.
- **Business Rules Engine (BRE)** — declarative policy evaluation (forward-chaining inference engine over fact sets); rules versioned and deployable independent of orchestrations.
- **BAM (Business Activity Monitoring)** — process-instrumentation framework feeding SQL Analysis Services cubes for end-to-end visibility (tracking activities through orchestrations).
- **Host instances** — Windows-service execution containers hosting send / receive / orchestration / processing work; isolated per security boundary or scaling axis.
- **Trading-partner management (TPM)** — B2B party / agreement / envelope configuration UI for X12 / EDIFACT trading partner relationships.
- **ESB Toolkit** — additional patterns (itinerary-based routing, exception handling, UDDI integration); ships with BizTalk and unlocks more flexible service composition.
- **BizTalk Accelerators** — purpose-built schema + map + pipeline packs for **HL7** (healthcare), **SWIFT** (financial), **EDI / EDIFACT** (cross-industry B2B), **Rosetta Net** (manufacturing supply chain). Add-on SKUs.
- **MessageBox + Tracking + DTA + ESB Management + BAM Primary Import + SSO** — the SQL database set behind a BizTalk farm; clustered or AlwaysOn for HA. Always-On AGs supported since BizTalk 2016 CU3.

## Where it surfaces

- **BizTalk Server Administration Console (BTAD)** — MMC snap-in; daily driver for ops / deployment / monitoring.
- **BizTalk Group Hub** — consolidated query / message-state browser inside the admin console.
- **Visual Studio integration** — orchestration / map / schema / pipeline designers ship as a Visual Studio extension; BizTalk 2020 supports [[Visual Studio]] 2019 (newer VS versions require additional setup).
- **PowerShell BizTalk module** — automation surface for deployment, host instance management, party configuration.
- **BAM Portal** — web surface for business-process telemetry (the visibility surface for BAM cubes).
- **SSO Configuration Manager** — Enterprise Single Sign-On configuration, centrally storing credentials for adapter use.
- **WCF Service Publishing Wizard** — exposes orchestrations / schemas as WCF services.
- **EDI / Trading Partner Management UI** — inside the admin console; agreement and envelope authoring.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **BizTalk Server** (this note) | On-prem enterprise integration / EAI / B2B / EDI platform; subscription-license, runs on customer Windows Server + SQL | [[Azure Logic Apps]] | **Azure Logic Apps is the named cloud successor** — Microsoft's modern integration platform with reusable maps / schemas / rules / custom code from BizTalk and 1,400+ connectors. PaaS-shape; Microsoft runs the OS / runtime / scaling. **Use Logic Apps for new integration work; use BizTalk only for in-flight estates with a defined sunset window.** |
| **[[Azure Logic Apps]]** | Cloud-native workflow orchestration + integration platform | BizTalk | Multiple deployment shapes: **Consumption** (true serverless / pay-per-execution); **Standard** (single-tenant, scale-out, supports stateful + stateless workflows, runs locally for dev); **Hybrid** (run Standard runtime on-prem or in any Kubernetes for data-residency / latency reasons). The Hybrid + Standard models are the credible BizTalk replacements for customers who need BizTalk-shape (long-running, stateful, transactional) workloads. |
| **[[Azure Service Bus]]** | Cloud message broker (queues + topics + subscriptions; FIFO + sessions + scheduled delivery + dead-lettering) | BizTalk MessageBox | Service Bus replaces the **messaging layer** of BizTalk; Logic Apps replaces the **orchestration / mapping layer**. **Together** Service Bus + Logic Apps cover the BizTalk surface area for cloud-resident workloads. |
| **[[Azure API Management]]** | API gateway (rate limiting, auth, transformation, developer portal, policies) | BizTalk WCF / REST publishing | APIM replaces the **API publishing / management** layer of BizTalk (WCF Service Publishing Wizard, REST adapter, edge gateway concerns). Pair with Logic Apps for BizTalk-style behind-the-gateway integration logic. |
| **[[Azure Functions]]** | Serverless code execution; triggers + bindings | BizTalk custom pipeline components | Functions covers BizTalk's **custom-code** seam (custom pipeline components, custom adapters, helper code). Use alongside Logic Apps Standard for the lighter-weight bits of a BizTalk-replacement architecture. |
| **[[Microsoft Power Automate]]** | Citizen-developer workflow + RPA platform inside [[Microsoft 365]] / [[Power Platform]] | BizTalk for "simple workflows" | **Power Automate is not a BizTalk replacement** for enterprise integration. Power Automate fits citizen-dev approval workflows, lightweight SaaS-to-SaaS connectors, and document / list automation in M365 — overlap with Logic Apps at the low end, but **lacks the transactional / stateful / high-throughput / B2B / EDI behaviors** that justify BizTalk in the first place. **Don't pitch Power Automate as a BizTalk replacement** — it's the wrong shape for nearly every BizTalk workload. |
| **Azure Integration Services (AIS)** | Marketing umbrella covering Logic Apps + Service Bus + API Management + Functions + Event Grid + Data Factory + on-prem Data Gateway | BizTalk Server | AIS is the **named replacement architecture** — the umbrella term Microsoft uses for the Logic Apps + Service Bus + APIM + Functions composition that replaces BizTalk's monolithic server. |
| **[[Azure Data Factory]]** | Cloud ETL / ELT data movement and transformation orchestrator | BizTalk for "data integration" | ADF is the **batch-data-movement** answer (data warehousing, lake hydration, large-table copy at scale). BizTalk's strength was **transactional message integration** (one message at a time, business-event-driven). They overlap on transformation but address different problem shapes. |
| **MSMQ / RabbitMQ / Kafka / IBM MQ** | Message-broker-only platforms | BizTalk MessageBox | Pure brokers; no built-in mapping / orchestration / EDI / BRE. Customers standardizing on Kafka or RabbitMQ for new work typically pair with code-based orchestration (Camel, Flink, custom services) rather than a BizTalk-replacement product. |
| **MuleSoft Anypoint / Boomi / TIBCO BusinessWorks / IBM App Connect / webMethods** | Third-party integration platforms | BizTalk | Real competitors in the enterprise-integration market — overlap with BizTalk's full surface (mapping + orchestration + adapters + B2B). Customers migrating off BizTalk who don't want Azure Integration Services typically evaluate one of these. **MuleSoft is the most common alternative** in Microsoft-shop accounts that have committed to a non-Microsoft cloud. |

**Rule of thumb:** in 2026, **Azure Logic Apps + Azure Integration Services is Microsoft's named successor**. Logic Apps Standard (or Hybrid for on-prem residency) handles orchestration; Service Bus handles the messaging substrate; API Management handles the gateway; Functions handles custom code; Event Grid handles event-driven fan-out. The architecture decomposes BizTalk's monolithic server into independently-scalable cloud services.

## Migration to Azure Integration Services

Microsoft's published migration story explicitly preserves BizTalk artifacts:

- **BizTalk maps** — XSLT-based maps port to Logic Apps **Liquid templates** or to Logic Apps' built-in **XSLT mapper** (which can consume the BizTalk map XSLT directly with light adjustment).
- **BizTalk schemas** — XSD schemas reused as-is in Logic Apps Standard's integration account.
- **BizTalk Business Rules Engine (BRE)** — Logic Apps **Rules Engine** (built on Microsoft RulesEngine open source) ports BRE policies; Microsoft has published a BRE-to-Rules-Engine migration guide.
- **Custom .NET pipeline components / custom adapters** — port to Azure Functions or to Logic Apps Standard custom code actions.
- **EDI / X12 / EDIFACT / AS2 / Trading Partner Management** — Logic Apps **Integration Account** + **Trading Partner Manager** carry forward the B2B surface; X12 / EDIFACT / AS2 / RosettaNet artifacts ported via the integration account UI.
- **HL7 healthcare** — handled by **Azure Health Data Services + Logic Apps**; healthcare-specific schemas and 837 / 270 / 271 mapping carry forward.
- **Orchestrations (XLANG/s)** — the **highest-friction migration artifact**. No automated XLANG/s → Logic Apps converter exists today; orchestrations re-implement as Logic Apps stateful workflows. Customers with hundreds of orchestrations should expect a multi-quarter services engagement.
- **Adapters** — Logic Apps' **1,400+ connectors** cover most enterprise system targets directly (SAP, Oracle, Salesforce, ServiceNow, Workday, Dynamics, etc.); adapters that don't exist as connectors typically port to Function-based custom integrations.

**The realistic migration shape is phased** — Microsoft's own guidance is "start with new workloads on Azure Integration Services while incrementally modernizing existing BizTalk deployments." Greenfield integration work goes to AIS today; in-flight BizTalk estates run alongside through 2030 and migrate workload-by-workload.

## VAR positioning

- **The 2030 reality is unambiguous and dated.** BizTalk Server 2020 is the **final version** — Microsoft's October 2025 lifecycle update was explicit. April 10, 2030 is the actual end. There is **no paid ESU program**. Customers running BizTalk in 2026 have a four-year runway to plan the migration to Azure Integration Services. **Every BizTalk conversation in 2026 is also a migration conversation** — even if the answer is "we keep BizTalk for the existing estate and use AIS for new work," that's still a migration plan.
- **Don't quote BizTalk for new integration projects.** Microsoft's stance is unambiguous — new BizTalk estates today will face migration before they fully amortize. Greenfield integration goes to **[[Azure Logic Apps]] Standard** (or **Hybrid** for on-prem / sovereign data-residency requirements), with [[Azure Service Bus]] for messaging, [[Azure API Management]] for the gateway, [[Azure Functions]] for custom code, and Azure Health Data Services for HL7. Quote the BizTalk extended-support window (2028–2030) only for customers consciously running down an existing investment.
- **Renew Software Assurance to preserve License Mobility through the migration window.** Customers planning to migrate BizTalk workloads to Azure (or to a partner-hosted environment) need active [[Software Assurance]] for **License Mobility** to authorized hosting partners. Lapsed SA loses that mobility right and forces re-purchase. **Renew SA on BizTalk through 2028 even if no new BizTalk versions are coming** — the License Mobility entitlement is the reason.
- **Migration is a multi-quarter services engagement, not a tool run.** Microsoft's official guidance acknowledges schemas, maps, BRE policies, and EDI artifacts port relatively cleanly; **orchestrations are the friction point** — XLANG/s does not auto-convert to Logic Apps stateful workflows. Customers with deep orchestration estates (40+ orchestrations or complex compensation logic) should plan for a multi-quarter migration with iterative re-implementation. **Quote the migration as a services engagement** with a clear inventory phase first.
- **Orchestration estate inventory is the first project step.** Before quoting any specific migration, customers need a real inventory: how many orchestrations, how complex (compensation, transactions, correlation sets, dehydration patterns), how many maps, how many schemas, what adapter mix, what trading partner agreements, what BAM dependencies. **Frame the inventory phase as a paid discovery engagement** — typical 4–8 weeks for a mid-size estate. Skipping discovery makes the migration estimate fiction.
- **Healthcare HL7 customers have a defined Microsoft path.** Azure Health Data Services + Logic Apps + the FHIR data plane is Microsoft's named successor for HL7 / X12 837 / 270 / 271 workloads — including the de-identification, FHIR mapping, and bulk export pipelines. Quote AHDS specifically for healthcare BizTalk estates running the BizTalk HL7 Accelerator.
- **Trading-partner-management migrations are real work.** Customers with 100+ trading partners (typical for retail / manufacturing supply chain) face significant agreement re-authoring in Logic Apps Integration Account. Trading partner identifiers, envelope configuration, AS2 cert management, X12 / EDIFACT version mappings — all need to be re-modeled. **Inventory trading-partner counts early** in any retail / manufacturing migration scope.
- **MuleSoft / Boomi / TIBCO are the credible non-Microsoft alternatives.** Customers committed to AWS or GCP (rather than Azure) typically evaluate **MuleSoft Anypoint** as the Microsoft-shop-friendly alternative; **Boomi** for SaaS-heavy mid-market; **TIBCO BusinessWorks** for enterprise-integration shops with existing TIBCO investment. **For Microsoft-shop accounts on Azure, AIS is the path of least friction** — but be honest about the alternatives when the customer is multi-cloud.
- **Don't pitch Power Automate as a BizTalk replacement.** [[Microsoft Power Automate]] is great for citizen-dev workflows, M365 automation, and lightweight SaaS connectivity — and overlaps with Logic Apps at the low end — but **lacks the transactional, high-throughput, stateful, B2B / EDI behaviors** that justify BizTalk in the first place. Customers asking "can we just use Power Automate?" need the diagnosis: if they're asking that, their workload is probably already too small to need BizTalk. The answer for genuinely BizTalk-shape workloads is **Logic Apps Standard**, not Power Automate.
- **Competitive landscape:**
  - **[[Azure Logic Apps]] (Microsoft, cloud)** — the named successor and the dominant migration destination for Microsoft-shop accounts. Standard / Hybrid deployment models cover stateful, on-prem, and sovereign scenarios.
  - **MuleSoft Anypoint Platform (Salesforce, cloud + on-prem)** — broadest enterprise-integration competitor; strong API-first messaging; common destination for AWS-resident or multi-cloud customers; expensive list pricing.
  - **Boomi (Boomi, cloud)** — SaaS-first low-code integration platform; strong for SaaS-heavy mid-market; lighter on B2B / EDI than BizTalk or MuleSoft.
  - **TIBCO BusinessWorks (Cloud Software Group)** — enterprise-integration platform with deep messaging heritage (TIBCO EMS, Rendezvous); common in financial-services accounts.
  - **IBM App Connect Enterprise (IBM, cloud + on-prem)** — IBM's evolution of WebSphere MQ Integration Bus; common in IBM-shop enterprises.
  - **webMethods (Software AG, cloud + on-prem)** — long-standing integration platform; mature B2B / EDI capabilities.
  - **Apache Camel + Spring Integration / open-source brokers (Kafka, RabbitMQ, ActiveMQ Artemis)** — code-first integration with no commercial platform; common in development-led organizations and where licensing cost is the dominant constraint.
- **Position vs alternatives:** for Microsoft-shop accounts running on Azure, **Azure Logic Apps + Azure Integration Services** is Microsoft's named successor, the lowest-friction migration path, and the platform Microsoft is investing in long-term. For multi-cloud or AWS-committed customers, **MuleSoft** is typically the non-Microsoft alternative worth evaluating side-by-side. **For everyone, the migration timeline question is the same** — start planning in 2026, work in phases through 2028, finish by 2030.

## Related

- [[Azure Logic Apps]] — Microsoft's named cloud successor; Standard / Hybrid models cover BizTalk-shape workloads
- [[Azure Service Bus]] — cloud message broker; replaces BizTalk MessageBox for messaging-only patterns
- [[Azure API Management]] — API gateway; replaces BizTalk WCF / REST publishing
- [[Azure Functions]] — serverless code; replaces BizTalk custom pipeline components and custom adapters
- [[Microsoft Power Automate]] — citizen-dev workflow; **not** a BizTalk replacement for enterprise integration
- [[Windows Server]] — required host OS for BizTalk Server farms
- [[SQL Server]] — required back-end (MessageBox + Tracking + DTA + BAM databases)
- [[Software Assurance]] — License Mobility for moving BizTalk licenses to authorized hosting partners during the migration window
- [[Volume Licensing]] — BizTalk Server is sold exclusively through Microsoft Volume Licensing programs (EA / MCA-E / CSP / Open Value)
- [[Visual Studio]] — IDE host for BizTalk's orchestration / map / schema / pipeline designers (BizTalk 2020 + VS 2019)

## External links

- [BizTalk Server 2020 lifecycle (Microsoft Learn)](https://learn.microsoft.com/en-us/lifecycle/products/biztalk-server-2020)
- [Microsoft BizTalk Server Product Lifecycle Update — Oct 2025 (Microsoft Tech Community)](https://techcommunity.microsoft.com/blog/integrationsonazureblog/microsoft-biztalk-server-product-lifecycle-update/4478559)
- [BizTalk Server 2020 — what's new and installation (Microsoft Learn)](https://learn.microsoft.com/en-us/biztalk/install-and-config-guides/biztalk-server-2020-whats-new-and-installation)
- [Why move from BizTalk Server to Azure Logic Apps? (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/logic-apps/biztalk-server-migration-overview)
- [Migration approaches: BizTalk Server to Azure Logic Apps (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/logic-apps/biztalk-server-migration-approaches)
- [BizTalk Server 2020 roadmap (Microsoft aka link)](https://aka.ms/Biztalk2020roadmap)
