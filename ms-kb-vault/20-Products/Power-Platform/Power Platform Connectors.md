---
type: feature
suite: Power-Platform
tags: [feature, power-platform, integration]
url: https://learn.microsoft.com/en-us/connectors/
---

# Power Platform Connectors

> The integration catalog for [[Power Apps]], [[Power Automate]], and [[Copilot Studio]]. 1,400+ pre-built connectors grouped into two licensed tiers: **Standard** (free with seeded rights) and **Premium** (require a Premium Power Apps / Automate license). Custom connectors sit above both tiers.

## Why this matters for VARs

The standard/premium split is **the** upsell lever for Power Platform. An M365 customer with seeded rights can build toy apps against SharePoint and Outlook — standard connectors only. The moment they need to touch a line-of-business system ([[Salesforce]], SAP, ServiceNow, on-prem SQL), they hit the Premium line and the conversation moves to [[Power Apps Premium]] / [[Power Automate Premium]]. This happens earlier than most customers expect.

## Standard tier (seeded with M365)

Included with M365 SKUs as part of [[Power Platform Seeded Use Rights]]. Covers Microsoft-first surfaces + a curated list of mainstream SaaS.

Examples: SharePoint, Outlook 365, OneDrive for Business, Teams, Planner, To Do, Forms, Excel Online, Power BI (limited), Dataverse for Teams, Twitter/X, RSS, Dropbox, Box, Google Drive, Gmail, Trello, MailChimp.

## Premium tier (requires Premium PA/PA)

Everything else — most line-of-business, most on-prem, most enterprise SaaS. Requires a [[Power Apps Premium]] or [[Power Automate Premium]] license per user (or a per-app / per-flow license for the specific app).

Examples: **Enterprise ERP/CRM** — SAP (ECC + S/4HANA), Oracle, Salesforce, ServiceNow, Workday, NetSuite. **Data** — SQL Server (cloud + on-prem via gateway), Oracle DB, MySQL, Postgres, Snowflake, Databricks, Azure SQL, Azure Data Lake, Azure Synapse. **Integration primitives** — HTTP, HTTPS with Entra, on-premises data gateway, Webhook. **Dataverse** (full Dataverse, not Teams-scoped).

## Custom connectors

For when no pre-built connector exists. Wraps a REST API with a Power Platform-shaped schema (actions, triggers, auth).

- **Creation** — any user on a Premium license can author
- **Use** — same licensing bar as any premium connector (user consuming the custom connector needs Premium PA/PA)
- **Scope** — environment-scoped; ISV connectors can be certified and published to the global catalog

## Connector governance

Admins can block or allow specific connectors per environment via [Data Loss Prevention (DLP) policies](https://learn.microsoft.com/en-us/power-platform/admin/wp-data-loss-prevention). The common pattern: classify each connector as Business, Non-Business, or Blocked; enforce per-environment so no one builds a flow that bridges, say, SharePoint (business) to Dropbox (non-business).

## External links

- [Connector reference](https://learn.microsoft.com/en-us/connectors/connector-reference/)
- [DLP policies in Power Platform](https://learn.microsoft.com/en-us/power-platform/admin/wp-data-loss-prevention)
