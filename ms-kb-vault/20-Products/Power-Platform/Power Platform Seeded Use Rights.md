---
type: feature
suite: Power-Platform
related-features:
  - "[[Power Apps Premium]]"
  - "[[Power Automate Premium]]"
  - "[[Power Platform Connectors]]"
  - "[[Microsoft Dataverse]]"
tags: [feature, power-platform, licensing]
url: https://go.microsoft.com/fwlink/?linkid=2085130
---

# Power Platform Seeded Use Rights

> Most [[M365]] and [[D365]] SKUs include **limited** [[Power Apps]] and [[Power Automate]] rights. Understanding what's seeded vs what requires a premium license is the single most important Power Platform licensing conversation — almost every VAR-fielded "do I need to buy something?" question resolves here.

## Why this matters

Customers assume "we have M365, so we have Power Platform." They do — but only for a narrow slice. Anything interesting (premium connectors, custom APIs, production Dataverse, unattended RPA, external portals) lives above the seeded line. This note documents the line.

## What M365 SKUs seed

Commercial [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 F1]] / [[Microsoft 365 F3]] / [[Office 365 E1]] / [[Office 365 E3]] / [[Office 365 E5]] / [[Microsoft 365 Business Basic|Business Basic]] / [[Microsoft 365 Business Standard|Business Standard]] / [[Microsoft 365 Business Premium|Business Premium]] include:

- **[[Power Apps]]** — run and create canvas apps using **standard connectors only**, scoped to "in-context" use of M365 data (SharePoint, Outlook, Teams, OneDrive, Planner, etc.)
- **[[Power Automate]]** — run and create cloud flows using **standard connectors only**
- **[[Microsoft Dataverse|Dataverse for Teams]]** — a scoped-down Dataverse environment inside each Team; no production Dataverse, no external sharing
- **Standard [[Power Platform Connectors]]** — full catalog of standard-tier connectors

## What D365 SKUs seed

Each [[D365]] app license includes Power Apps + Power Automate rights **scoped to that D365 app's data and processes**:

- Build + run apps and flows that extend the D365 app (e.g., a [[Dynamics 365 Sales]] user can build a flow that triggers on opportunity changes)
- Use premium connectors that read/write **that D365 app's Dataverse tables** — but NOT for general-purpose LOB integration
- Dataverse capacity scoped to the D365 app's data

The scoping is narrower than it looks. A flow that reads from D365 Sales AND posts to SharePoint can ride D365's seeded rights; a flow that reads from D365 Sales AND pushes to Salesforce needs Premium PA because it's mixing business processes across systems.

## What requires Premium PA / PA

Crossing any of these lines requires [[Power Apps Premium]] ($20/user/month) or [[Power Automate Premium]] ($15/user/month):

- **Premium connectors** — SAP, ServiceNow, Salesforce, Oracle DB, SQL Server, Snowflake, and 700+ others — see [[Power Platform Connectors]]
- **Custom connectors** — wrapping any non-Microsoft REST API
- **HTTP / on-prem data gateway** — the primitives for bespoke integration
- **Production Dataverse** — standalone environments, external sharing, apps not scoped to a Team or D365
- **Unattended RPA** — Power Automate Process plan (per bot/flow, $150/bot/month)
- **External-facing sites** — [[Power Pages]] has its own per-site licensing model

## The "runs out fast" reality

The seeded tier is genuinely useful for simple approvals, list-driven apps, and Teams-internal workflows. It stops being useful the moment a business process touches:

- Any LOB system that isn't Microsoft
- On-prem databases (even SQL Server on a Windows VM)
- Any workflow requiring a custom API call
- Any app that needs to be shared with external users

Most customers who say "Power Platform isn't working for us" have actually outgrown the seeded tier and don't realize they need Premium. This is almost always the right first diagnosis.

## Related

- [[Power Apps Premium]] — the premium per-user upgrade for makers
- [[Power Automate Premium]] — the premium per-user upgrade for flow builders
- [[Power Platform Connectors]] — standard vs premium connector breakdown
- [[Microsoft Dataverse]] — Dataverse for Teams vs production Dataverse split

## External links

- [Power Platform Licensing Guide](https://go.microsoft.com/fwlink/?linkid=2085130)
- [What's included with Microsoft 365 licenses (Power Platform)](https://learn.microsoft.com/en-us/power-platform/admin/powerapps-flow-licensing-faq)
