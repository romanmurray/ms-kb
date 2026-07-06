---
type: product
suite: M365
category: productivity
pillars: [Office-365]
deployment-model: [cloud]
in-skus: [M365-Business-Basic, O365-E1]
aliases: [Lists, Microsoft Lists, SharePoint Lists]
part-of:
  - "[[Microsoft 365]]"
related:
  - "[[SharePoint Online]]"
  - "[[Microsoft Teams]]"
  - "[[Power Automate]]"
  - "[[Power Apps]]"
  - "[[Microsoft Excel]]"
included-in:
  - "[[Microsoft 365 Apps for Business]]"
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 Business Standard]]"
  - "[[Microsoft 365 Business Premium|Premium]]"
  - "[[Microsoft 365 F1]]"
  - "[[Microsoft 365 F3]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5|E5]]"
  - "[[Microsoft 365 E7|E7]]"
  - "[[Office 365 E1]]"
  - "[[Office 365 E3]]"
  - "[[Office 365 E5|E5]]"
  - "[[Office 365 F3]]"
tags: [product, m365, tracking]
url: https://support.microsoft.com/lists
---

# Microsoft Lists

> Information-tracking app built on [[SharePoint Online]] lists infrastructure. Used for issue trackers, asset registries, contact lists, event schedules, content reviews — anything more structured than Excel and lighter than a Power App. The Lists-vs-Excel-vs-Dataverse decision conversation comes up constantly in SMB and mid-market accounts.

## What it is

Microsoft Lists is a UI surface over SharePoint Online lists. Every list is a SharePoint list at the storage layer; the Lists app, the Lists tab in Teams, and SharePoint list views are three faces of the same data.

Surfaces:

- **Lists web app** — at lists.microsoft.com or m365.cloud.microsoft/launch/lists; cross-site list browser
- **Lists in SharePoint sites** — at site-collection level; the original list home
- **Lists in [[Microsoft Teams]]** — Lists tab in a channel, attached to a list in the channel's SharePoint site
- **Lists Mobile (iOS, Android)** — touch-first
- **Personal lists** — for personal Microsoft accounts at lists.live.com (separate consumer experience; not the commercial Lists app)

## Capability primitives

- **Column types** — text / number / date / person / lookup / managed-metadata / hyperlink / image / location / calculated / yes-no / choice
- **Views** — grid / list / calendar / gallery / board (kanban-style); per-user or shared
- **Templates** — pre-built lists for issue tracking, employee onboarding, asset manager, content scheduler, recruitment tracker, travel requests
- **Conditional formatting** — JSON-based formatting on rows and columns
- **Validation rules** — column-level and list-level formula validation
- **Forms** — auto-generated forms for new-item entry; customizable in [[Power Apps]]
- **Comments** — per-item discussion thread
- **Rules** — no-code automation: "When X column changes to Y, send email to Z" (subset of [[Power Automate]] without leaving Lists)
- **[[Power Automate]] integration** — full workflow automation on item events

## Capacity limits

- Up to **30 million items per list** (technical maximum)
- **5,000-item view threshold** — list views over 5K items require column indexes or filtered views to avoid throttling. The most common Lists scaling pain point; surfaces in customer scenarios with audit logs, ticket queues, asset registries.
- Up to **10 GB attachments per item**

## Part of

- ⬆ Suite: [[Microsoft 365]]

## Included in licenses

- 🎫 [[Microsoft 365 Apps for Business]]
- 🎫 [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard]] / [[Microsoft 365 Business Premium|Premium]]
- 🎫 [[Microsoft 365 F1]] / [[Microsoft 365 F3]]
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5|E5]] / [[Microsoft 365 E7|E7]]
- 🎫 [[Office 365 E1]] / [[Office 365 E3]] / [[Office 365 E5|E5]] / [[Office 365 F3]]

Any SKU that includes SharePoint Online includes Lists.

## Lists vs Excel vs Dataverse — decision tree

The single most common Lists conversation:

| Question | Pick |
|---|---|
| Many people editing the same data live with conflict-aware presence | **Lists** |
| Quick numerical analysis, charting, formulas across cells | **[[Microsoft Excel]]** |
| Strong typing, relations between entities, business rules across tables | **Dataverse** (via [[Power Apps]] / [[Dynamics 365]]) |
| Casual structured tracking (issues, contacts, assets, schedules) | **Lists** |
| < ~5K items, mostly read-only, computed columns | **Excel** is fine — and faster to build |
| > 100K items with relational integrity, deep workflow | **Dataverse** — Lists hits the 5K-view throttle and lacks relations |
| Need a custom UI beyond grid + form | **Lists ↗ [[Power Apps]] customized form** or full Power App over Dataverse |

**Default decision pattern:** Lists is the no-code, default-included option. It's bundled in every M365 commercial SKU. Excel is the wrong tool when multiple people edit concurrently or you need formal validation. Dataverse is the right tool when relations, transactions, or large-scale business rules matter — but it requires Power Apps premium licensing per user. Customers reaching for "we need a database" before evaluating Lists usually overspend.

## Integrates with

- [[SharePoint Online]] — Lists IS SharePoint Lists at the storage layer; site-level lists are first-class
- [[Microsoft Teams]] — Lists tab in a channel surfaces a list inside Teams
- [[Power Automate]] — full workflow automation; the Lists Rules feature is a subset
- [[Power Apps]] — customize Lists item forms; build a richer app surface over a list
- [[Microsoft Excel]] — bidirectional: Excel-import generates a list; "Export to Excel" pulls list data
- Microsoft Search — list items are indexed and searchable across SharePoint

## Talking points

- Lists is **the same data** as SharePoint lists, presented through a different UI. Customers asking "Lists or SharePoint lists?" should hear "they're the same thing — just different ways to view and navigate them."
- The 5,000-item view threshold is the most common scaling pain point; index columns or filtered views fix it. Customers approaching ~50K items in a list should consider whether Dataverse is structurally a better fit.
- Personal Lists (lists.live.com) is consumer-only — different identity, different storage, no relation to the commercial Lists app. Don't conflate.
- Lists is the right answer for **structured tracking with shared editing** in customer scenarios where teams currently use shared Excel files; the migration is low-effort and fixes concurrent-edit pain.
- Customers asking for ticketing / issue-tracking systems often don't need ServiceNow / Jira; a templated Lists implementation can solve smaller-scale workflows. Position Lists before recommending a paid third-party tool.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Lists (this note)** | UI app over SharePoint lists | SharePoint lists | Lists is a different UI on the same data; not a separate product. |
| **Personal Lists (lists.live.com)** | Consumer-only Lists experience | Microsoft Lists (commercial) | Personal Microsoft account, separate storage, free. Not the commercial Lists. |
| **[[Microsoft Excel]]** | Spreadsheet | Lists | Excel is for analysis and computation; Lists is for shared structured tracking. Concurrent edits and validation are Lists territory. |
| **Dataverse** | Relational data platform | Lists | Dataverse provides typed columns, relations, transactional consistency, scaled storage; requires [[Power Apps]] premium licensing. Lists is no-code, included; Dataverse is engineered, paid. |
| **[[Power Apps]] canvas / model-driven apps** | Custom app development | Lists | Power Apps adds a custom UI + business logic; Lists is the no-code default. Lists ↗ Power Apps is a real upgrade path when complexity grows. |
| **Smartsheet / Airtable** | Third-party trackers | Lists | Lists' differentiator is bundle economics + Microsoft 365 integration + Teams embedding. Smartsheet/Airtable have richer template ecosystems and deeper view types. |

## External links

- [Microsoft Lists help & learning](https://support.microsoft.com/lists)
- [Lists app and SharePoint lists](https://learn.microsoft.com/en-us/sharepoint/lists)
- [List view threshold and indexes](https://support.microsoft.com/en-us/office/manage-large-lists-and-libraries-b8588dae-9387-48c2-9248-c24122f07c59)
