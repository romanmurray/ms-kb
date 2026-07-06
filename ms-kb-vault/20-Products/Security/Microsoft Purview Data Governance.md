---
type: product
suite: Security
category: data-governance
pillars: [Security, Azure]
deployment-model: [cloud, hybrid]
status: ga
aliases: [Purview DG, Microsoft Purview Data Map, Microsoft Purview Unified Catalog, Microsoft Purview Data Catalog, Purview Data Governance]
related:
  - "[[Microsoft Purview]]"
  - "[[Microsoft Fabric]]"
  - "[[Power BI]]"
  - "[[Microsoft Dataverse]]"
  - "[[Azure SQL]]"
  - "[[Azure Synapse Analytics]]"
  - "[[Azure Storage]]"
  - "[[Azure Data Lake Storage]]"
  - "[[Microsoft Purview Information Protection]]"
  - "[[Microsoft Purview Data Loss Prevention]]"
  - "[[Microsoft Entra ID]]"
tags: [product, security, purview, data, data-governance, data-catalog]
url: https://learn.microsoft.com/en-us/purview/data-governance-overview
---

# Microsoft Purview Data Governance

> **Cross-cloud data catalog and governance platform** for the data-engineering / data-governance audience. Three components — **Unified Catalog** (end-user data discovery), **Data Map** (scanning + classification engine), **Data Estate Insights** (catalog health + governance posture analytics) — with consumption-priced (Azure-billed) capacity units rather than per-user M365 licensing. Successor to Azure Purview / Azure Data Catalog. Part of the **Data Security and Governance pillar of [[Microsoft Purview]]**, but lives in a separate licensing and pricing world from the M365-side Purview compliance products.

## What it is

Data Governance is Microsoft's answer to the **data-catalog** category: where in the org's data estate is the customer-PII / financial-reporting / regulated-clinical / commercially-sensitive data; what's its lineage; who owns it; what classifications apply; what should the policy be. Targets the data-engineering and data-governance audience (often org-wide CDOs and data-stewardship teams), not the M365-side compliance audience that the rest of the Purview family serves.

The most-asked question is what differentiates Data Governance from the rest of Microsoft Purview:

- **Microsoft Purview Data Governance** (this note) — cross-cloud / cross-platform data catalog. Targets Azure / AWS / GCP / Snowflake / Databricks / on-prem SQL data sources. Consumption-priced (Azure-billed). For data-engineering and data-governance teams.
- **Microsoft Purview** (the umbrella) — M365-side compliance / data-security / risk products (DLP, MIP, IRM, eDiscovery, Audit, Communication Compliance, etc.). Per-user licensed (E3 / E5 / E5 Compliance / Purview Suite). For security and compliance teams.

The shared "Microsoft Purview" branding came from Microsoft consolidating the Azure-side data catalog (Azure Purview, ~2020) and the M365-side compliance products (formerly "Microsoft 365 Compliance") under one Purview umbrella in 2022. This is the single most confusing branding in the Microsoft portfolio — same name, different audiences, different licensing, different deployment.

## Three-component architecture

Data Governance has three top-level components:

### Unified Catalog

The **end-user discovery surface**. Where data analysts, BI authors, and data scientists go to:

- **Search** for data assets across the registered estate ("find me sales data for FY26 EMEA")
- **Browse** by domain / business glossary / classification
- **Discover lineage** (where did this dataset come from, what feeds it, what consumes it)
- **Read documentation** (steward-owned descriptions, business-glossary terms, certified vs sandbox state)
- **Request access** (provisioning workflow integrated with [[Microsoft Entra ID]])

Replaces the legacy Azure Purview Data Catalog UI; Unified Catalog is the strategic experience as of 2024-2025.

### Data Map

The **scanning + classification engine**. Background-runs across registered data sources and:

- **Scans** schemas (table / column / view metadata; for unstructured: file metadata + sampled content)
- **Classifies** content against built-in (~200 sensitive-information types) + custom classifiers
- **Builds lineage** by parsing ETL pipelines (ADF / Synapse / Fabric / Databricks notebooks, Power BI semantic models, parsed SQL views)
- **Surfaces metadata** to Unified Catalog for end-user discovery
- **Exposes APIs** (Apache Atlas-compatible) for third-party tool integration

The Data Map is the engine; the Unified Catalog is the windshield. Customers don't interact with the Data Map directly — they configure scans, then consume the result through the Catalog.

### Data Estate Insights

The **governance posture analytics**. Dashboards and reports over the catalog itself:

- **Stewardship coverage** — % of assets with assigned owner, % with description, % with classification
- **Classification distribution** — how much of the estate carries which sensitivity labels
- **Lineage coverage** — % of assets with traced upstream / downstream
- **Trend reporting** — week-over-week movement on the above

For CDOs and data-governance leads measuring the maturity of the program. Less for end-users.

## Supported data sources

Data Governance is **cross-cloud + cross-platform** by design — its differentiator over Microsoft-only catalogs:

### Azure-native sources (deepest support)

- [[Azure SQL]] (DB / Managed Instance / Synapse SQL pools)
- [[Azure Synapse Analytics]]
- Azure Cosmos DB (SQL / Mongo / Cassandra / Gremlin / Table APIs)
- [[Azure Storage]] (Blob, Files)
- [[Azure Data Lake Storage]] Gen1 + Gen2
- Azure Database for PostgreSQL / MySQL / MariaDB
- Azure Cognitive Search
- Azure Data Factory + Azure Synapse pipelines (lineage source)
- [[Microsoft Fabric]] (Fabric items appear in Unified Catalog natively; tighter integration than non-Fabric sources)

### Microsoft 365 sources

- [[Power BI]] tenant (semantic models, reports, dashboards)
- [[Microsoft Dataverse]]
- M365 file content (via Information Protection signal layering)

### Third-party cloud sources

- Snowflake (deep — schema + classification + lineage)
- Databricks (Unity Catalog integration; lineage via notebooks)
- AWS S3, RDS (PostgreSQL, MySQL, Oracle, SQL Server)
- AWS Redshift, DynamoDB, Athena
- Google Cloud BigQuery, Cloud Storage, Cloud Spanner
- Oracle (cloud + on-prem)
- SAP S/4HANA, SAP ECC, SAP BW
- Salesforce (Service / Sales Cloud objects)
- Looker, Tableau (BI-tool catalog ingest)

### On-prem sources

- SQL Server (on-prem)
- Oracle (on-prem)
- Teradata
- File shares (SMB, NFS) — via self-hosted integration runtime
- SAP on-prem

The **self-hosted integration runtime** (the same runtime concept as Azure Data Factory) is the bridge for on-prem and air-gapped sources. Customers run the runtime inside their network; it handles the crawl and pushes metadata back to the Data Map in Azure.

## Cost model

Consumption-priced through the Azure subscription — **fundamentally different from M365 Purview compliance products** which are per-user-licensed.

### Capacity-unit metering

Data Governance bills against three component meters:

- **Data Map vCore-hour** — the scanning engine's compute consumption. Customer pays for vCore-hours during active scans. Typical volume: scan-time × source-count × scan-frequency. Largest cost driver for most deployments.
- **Storage** — metadata storage in the Data Map. Lower-cost meter; scales with assets-tracked.
- **Per-API call** — Apache Atlas API egress, used for external-tool integration. Smaller meter.

Rough sizing: a 10-TB enterprise estate with weekly scans over ~50 sources typically lands in the low thousands per month, but verify against the [Data Governance pricing calculator](https://azure.microsoft.com/en-us/pricing/calculator/?service=microsoft-purview) at quote time — Microsoft updates the rate cards multiple times per year.

### Reserved capacity discount

Annual reservation on Data Map vCore typically saves 30-40% vs PAYG. Customers with steady-state scanning workloads should reserve; one-off / discovery deployments stay on PAYG.

### Free Microsoft Purview Account starter

Microsoft includes 1 free account per tenant for evaluation; small customers can land their initial Data Map within the free tier before any consumption applies. Details vary; verify on the Azure pricing page.

## Microsoft Fabric integration

Fabric items (Lakehouses, Warehouses, KQL databases, semantic models, pipelines) appear natively in the Unified Catalog without separate scan configuration — Fabric pushes metadata to Data Governance directly via the OneLake governance integration. For customers on [[Microsoft Fabric]], this is the strategic story: "your Fabric estate is governed by Data Governance from day one; bring AWS / Snowflake / on-prem in over time."

## Where it surfaces

- **Microsoft Purview portal** — `purview.microsoft.com` → Data Governance (primary admin + Unified Catalog + Data Estate Insights UI). Distinct nav from the M365-side Purview compliance products in the same portal.
- **Azure portal** — `portal.azure.com` → Microsoft Purview accounts (account creation + capacity management; the compute side).
- **Self-hosted integration runtime** — Windows Service deployed inside customer network for on-prem source crawling.
- **Apache Atlas REST API** — programmatic catalog access, BI-tool integration, custom-classifier configuration.
- **PowerShell + ARM templates** — IaC for Purview account + scan + policy provisioning.
- **Microsoft Fabric** — Fabric portal items surface in Unified Catalog without separate registration.

## Talking points

- **It's the data-catalog product, NOT the M365-compliance umbrella.** Lead with this for any customer asking about "Microsoft Purview" — the brand spans two completely different products with different audiences, licensing, and deployment. For data-engineering / data-governance buyers, Data Governance is the right product. For compliance / security buyers, the M365 Purview compliance suite is the right product. Don't conflate.
- **Consumption-priced, not per-user.** Customers expecting to "add Data Governance to their E5 license" are surprised — the product is Azure-billed against capacity units, separate from any M365 SKU. Walk through the consumption calculator at quote time; the rough-sizing question is "how many sources × how many TB × how often do you scan."
- **Cross-cloud + cross-platform breadth is the wedge.** Microsoft-only catalogs (Fabric Catalog, Power BI Datasets) cover Microsoft estate only. Data Governance covers AWS / GCP / Snowflake / Databricks / Oracle / SAP / on-prem alongside Azure. For customers with multi-cloud estates, this is real differentiation.
- **Where Purview Data Governance is comparatively weakest.** Honest VAR positioning: among Microsoft's portfolio, Data Governance is the product that competes with the strongest specialist incumbents (Collibra, Alation, Atlan). Microsoft leads on Azure-native depth + Fabric integration + bundled-with-Microsoft-account-team economics; loses on **catalog UX maturity**, **business-glossary depth**, **stewardship workflow richness**, **lineage parsing accuracy** (especially across non-Azure sources). For Microsoft-shop customers, Data Governance is good enough; for serious data-governance programs at multi-cloud enterprises, customers often standardize on Collibra or Alation.
- **Fabric integration is the strategic upsell to existing Fabric customers.** Customers buying [[Microsoft Fabric]] get Data Governance integration for free at the metadata-push level; the upsell motion is "you're already getting Fabric items catalogued — extend to your AWS + on-prem estate."
- **Self-hosted runtime is real services scope.** On-prem source crawling requires customer-network runtime deployment, network exception authoring, service-account permissioning, ongoing runtime maintenance. Real partner services scope. Don't quote Data Governance to a regulated customer without scoping the self-hosted runtime services component.
- **Custom-classifier + business-glossary services pitch.** Out-of-the-box ~200 sensitive-information classifiers cover the common patterns (PII / payment / health). Customers in regulated industries (insurance underwriting, pharma R&D, legal services) need custom classifiers tuned to their vocabulary + business glossaries authored by stewardship teams. Multi-quarter services engagement; recurring opportunity.
- **Apache Atlas API enables tool ecosystem.** Customers running Informatica / Talend / dbt / DataHub / Acryl / OpenMetadata / Marquez can integrate Data Governance via the Atlas API — Microsoft positions Data Governance as the cataloging substrate, not the only tool. Useful for Microsoft-shop customers who want to keep some specialist tools.
- **Competitive landscape:**
  - **Collibra** — long-time category leader; deepest stewardship workflow; richest business glossary; broadest connector library; strong in regulated financial services + life sciences. Microsoft loses on workflow richness + glossary depth + cross-platform-tooling maturity; wins on Azure / Fabric depth + Microsoft-account-team economics. For dedicated data-governance program at multi-cloud enterprise: Collibra. For Microsoft-centric estate: Data Governance.
  - **Alation** — modern challenger; strong on UX + active metadata + behavioral analytics (who uses which datasets); collaborative tagging. Microsoft loses on UX + active-metadata depth; wins on bundled-with-Azure economics + Fabric integration.
  - **Atlan** — newer cloud-native catalog; strong on developer-friendly + API-first + collaborative-workflow; deep Snowflake + dbt + BigQuery integration. Targets modern data stack customers. Microsoft Data Governance loses on modern-data-stack depth + API ergonomics; wins on Microsoft-shop + Fabric path.
  - **Informatica EDC + Cloud Data Governance** — Informatica is the integration / ETL incumbent that extends to data catalog. Strong in customers already standardized on Informatica for data integration. Microsoft loses on integration-platform breadth; wins on Azure-native + Microsoft-stack economics.
  - **DataHub (LinkedIn open-source) + Acryl Cloud** — open-source / managed-OSS catalog; popular with engineering-led data teams; strong API surface. Microsoft loses on developer-DIY ergonomics; wins on enterprise-supportability.
  - **Apache Atlas (open-source)** — the API standard Microsoft Data Governance speaks. Open-source self-host option. Microsoft Data Governance is essentially a managed Atlas with extensions; for customers wanting OSS, self-hosted Atlas is the path; for managed, Data Governance.
  - **AWS Glue Data Catalog + Lake Formation** — the AWS-native option; tight integration with AWS data services. Microsoft Data Governance wins for cross-cloud customers; Glue wins for AWS-pure shops. Most enterprises with multi-cloud estates run Data Governance for the catalog layer + AWS Glue for AWS-internal cataloguing.

## Not the same as

| Microsoft Purview Data Governance is... | Not... | Why it matters |
|---|---|---|
| The **data catalog** product (data engineers, data governance teams) | The M365-side Purview compliance umbrella (DLP / MIP / IRM / eDiscovery / Audit / Communication Compliance) | Different audience, different licensing, different deployment, different audience. Same brand. The single most confusing Microsoft naming. |
| Consumption-priced (Azure capacity units) | Per-user M365 licensing | Customer pays for scan compute + metadata storage + API calls, not per seat. Sizing question is data-volume × scan-frequency × source-count, not headcount. |
| Cross-cloud (Azure + AWS + GCP + Snowflake + Databricks + on-prem + SAP + Salesforce) | Microsoft-only catalog | The cross-cloud breadth is the wedge against Fabric Catalog / Power BI Datasets / SQL Server-only catalogs. |
| Three components: Unified Catalog (end-user) + Data Map (engine) + Data Estate Insights (analytics) | One single feature | Customers can buy Catalog without Insights at lower consumption profile; the product is component-modular at the metering level. |
| Successor to Azure Purview / Azure Data Catalog | Brand-new offering | Same product line; rebrand + UX evolution + Fabric integration. Existing Azure Purview customers continue forward; pre-2024 framings need refresh in customer talk-tracks. |
| Collibra / Alation / Atlan / Informatica EDC / DataHub / Acryl / AWS Glue | Microsoft Data Governance's competitive lane | Different vendors, different scopes. Microsoft's wedge: Azure-native + Fabric integration + Microsoft-account-team economics. Where Microsoft loses: stewardship workflow, business-glossary depth, modern-data-stack ergonomics. Comparatively weakest of all Microsoft Purview products against specialist incumbents. |
| Self-hosted integration runtime for on-prem | Cloud-only crawler | On-prem / air-gapped sources require customer-network runtime; real services scope. Don't quote on-prem Data Governance without runtime deployment + maintenance services. |
| Apache Atlas API surface | Proprietary-API-only | Atlas API is the industry catalog API standard; Data Governance speaks Atlas. Enables third-party tool integration. |

**Rule of thumb:** Data Governance = *data catalog for the data-engineering audience*. The other Purview products (DLP / MIP / IRM / eDiscovery / Audit / Communication Compliance / DSPM / Compliance Manager) are *compliance products for the security-and-compliance audience*. Same brand, different products, different audiences, different licensing.

## Related

- [[Microsoft Purview]] — umbrella portfolio; Data Governance is in the Data Security and Governance pillar
- [[Microsoft Fabric]] — Fabric items surface in Unified Catalog without separate scan configuration
- [[Power BI]] — semantic models / reports / dashboards register in Unified Catalog
- [[Microsoft Dataverse]] — registers as a data source
- [[Azure SQL]] — primary Azure data source
- [[Azure Synapse Analytics]] — primary Azure data source + lineage source
- [[Azure Storage]] — primary Azure data source (Blob + Files)
- [[Azure Data Lake Storage]] — primary Azure data source (Gen1 + Gen2)
- [[Microsoft Purview Information Protection]] — sensitivity-label signal source layered into the Catalog
- [[Microsoft Purview Data Loss Prevention]] — DLP policies can target catalog-discovered classifications
- [[Microsoft Entra ID]] — identity layer for catalog access + access-request workflow

## External links

- [Data Governance overview (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/data-governance-overview)
- [Unified Catalog overview](https://learn.microsoft.com/en-us/purview/concept-unified-catalog)
- [Data Map overview](https://learn.microsoft.com/en-us/purview/concept-data-map)
- [Supported data sources](https://learn.microsoft.com/en-us/purview/microsoft-purview-connector-overview)
- [Pricing calculator](https://azure.microsoft.com/en-us/pricing/calculator/?service=microsoft-purview)
- [Microsoft Purview product page](https://www.microsoft.com/en-us/security/business/microsoft-purview)
