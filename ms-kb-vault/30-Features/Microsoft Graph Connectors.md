---
type: feature
category: platform
in-skus: [SharePoint-Server]
aliases: [Microsoft 365 Copilot connectors, Graph connectors, Copilot connectors]
provided-by:
  - "[[Microsoft Search]]"
included-in:
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 Business Standard]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 F1]]"
  - "[[Microsoft 365 F3]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Office 365 E1]]"
  - "[[Office 365 E3]]"
  - "[[Office 365 E5]]"
  - "[[Office 365 F3]]"
related-features:
  - "[[Microsoft Graph]]"
tags: [feature, platform, search, copilot-grounding, content-indexing]
url: https://learn.microsoft.com/en-us/microsoft-365/copilot/connectors/overview
---

# Microsoft Graph Connectors

> Ingest external content (file shares, SaaS apps, third-party systems) into the Microsoft Graph index so it surfaces in Microsoft Search and Microsoft 365 Copilot alongside native M365 content. **Product name is in transition.** Microsoft rebranded these from "Graph connectors" to **"Microsoft 365 Copilot connectors"** in the Copilot era — learn.microsoft.com URLs, page titles, and service identifier (`ms.service: copilot-connectors`) all use the Copilot name now. The underlying API is still `Microsoft Graph connectors API`, and VARs still recognize "Graph connectors," so the technical name persists where the product name has moved on. Two connector types today: **synced connectors** (GA — crawl and index external content into Microsoft Graph; 100+ prebuilt for Box, Dropbox, Google Drive, Confluence, ServiceNow, Salesforce, Dynamics 365, SAP, Workday, Zendesk, Jira, and more) and **federated connectors (early access preview, Frontier program + Targeted release members only)** — live [[Model Context Protocol|MCP]]-based fetch with no indexing, read-only, OAuth 2.0, subject to change.

## Provided by

- [[Microsoft Search]] — the primary, always-on surface for indexed connector content. Every eligible M365/O365 tenant gets connector results in Microsoft Search across Office.com, SharePoint, Outlook, Teams, and Bing (work account). Search is also the substrate Microsoft 365 Copilot grounds on, so indexing to Search is what lights up Copilot grounding downstream — but the Copilot surface itself requires the Microsoft 365 Copilot add-on (described under Included in licenses below).

## Related features

- [[Microsoft Graph]] — the unified API and index substrate that connectors write into. Graph Connectors are the third-party-content ingestion path into the Graph; the Graph is what Copilot, Microsoft Search, Copilot Studio, and Viva Insights all read from.

## Included in licenses

Per Microsoft's current connector prerequisites doc (April 2026): **all organizations with Microsoft 365 licenses can access Copilot connectors and surface results in Microsoft Search**. Microsoft-built synced connectors are included at no additional cost; partner connectors may carry their own ISV fees for the external SaaS side. Microsoft has stopped surfacing explicit tenant-wide item quotas, per-connection item caps, or connection-count limits on the public licensing/prerequisites pages — verify current operational quotas with Microsoft account team or via the connection itself at deploy time, since prior public limits (50M tenant index quota, 5M items per connection, 30 connections per tenant) are no longer authoritative on Microsoft Learn.

### Tier 1 — Deploy connectors and surface content in Microsoft Search (universal across M365 SKUs)

- 🎫 [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard]] / [[Microsoft 365 Business Premium]]
- 🎫 [[Microsoft 365 F1]] / [[Microsoft 365 F3]]
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]]
- 🎫 [[Office 365 E1]] / [[Office 365 E3]] / [[Office 365 E5]]
- 🎫 [[Office 365 F3]]
- 🎫 Microsoft 365 A3 / A5, Office 365 A3 / A5 (education — same access path as commercial)

### Tier 2 — Surface connector content in Copilot grounding and Copilot Chat agents

The Microsoft Search surface is universal across M365 SKUs. The **Copilot surfaces are gated separately**:

- **Microsoft 365 Copilot add-on** — grounds Copilot responses on connector-indexed content in the M365 Copilot app, Teams, Outlook, and Copilot Chat agents. **Semantic search** across the index also requires at least one Copilot license in the tenant.
- **Copilot Studio license** or **pay-as-you-go usage billing** — grounds Copilot Chat agents on connector data without the full M365 Copilot app grounding.

⚠ **Government cloud availability — verify with Microsoft Learn at plan time.** Microsoft Learn no longer publishes a clear GCC / GCC High / DoD eligibility statement on the connectors prerequisites page. Older Microsoft Search licensing pages historically called out a GCC carveout (M365 G5 eligible for the flat tenant quota; G1/G3 still required the legacy Extra Graph Connector Capacity add-on), but Microsoft removed that page and consolidated to the simpler prerequisites doc. For mixed commercial-plus-GCC customers, route to the deal desk to confirm current GCC connector eligibility and whether legacy capacity add-ons remain purchasable.

⚠ **VAR framing — connectors are the grounding story for "Copilot doesn't see our SaaS data."** Every Copilot proposal hits "but it doesn't know about our Salesforce / ServiceNow / Confluence" within the first 15 minutes of discovery. Copilot connectors are the answer, and they're **available to deploy on any eligible M365 tenant** — the Copilot add-on only gates *where the indexed content appears* (Copilot grounding and Chat agents), not whether the pipeline runs. Partners can demo the full external-data → Microsoft Search pattern *before* the Copilot license commitment, making connector deployment a natural pre-Copilot readiness motion. **Two deployment frictions remain:** (1) the **AI administrator** role is required to configure connectors in the M365 admin center, (2) **prebuilt connectors need credentials into the source system** (Google Workspace Super Admin, Confluence admin, ServiceNow service account), so the customer's platform team has to participate in setup. Scope that into the Copilot readiness conversation — connector deployment is rarely a pure-Microsoft-side effort.

## External links

- [Microsoft 365 Copilot connectors overview (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoft-365/copilot/connectors/overview)
- [Prerequisites for deploying connectors](https://learn.microsoft.com/en-us/microsoft-365/copilot/connectors/prerequisites)
- [Connectors gallery — prebuilt catalog](https://learn.microsoft.com/en-us/microsoft-365/copilot/connectors/connectors-gallery)
