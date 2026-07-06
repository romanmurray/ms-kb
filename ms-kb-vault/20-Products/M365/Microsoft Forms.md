---
type: product
suite: M365
category: productivity
pillars: [Office-365]
deployment-model: [cloud]
in-skus: [M365-Business-Basic, O365-E1, O365-F3]
aliases: [Forms, Microsoft Forms]
part-of:
  - "[[Microsoft 365]]"
related:
  - "[[Microsoft Teams]]"
  - "[[SharePoint Online]]"
  - "[[Power Automate]]"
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
tags: [product, m365, surveys-quizzes-polls]
url: https://support.microsoft.com/forms
---

# Microsoft Forms

> Surveys, quizzes, and polls — web-first form builder bundled in essentially every commercial M365/O365 SKU. Useful for lightweight feedback collection, training quizzes, event RSVPs, and Teams in-meeting polling.

## What it is

A web-based form authoring tool. Authors build a form from a browser at forms.office.com (no desktop client); respondents fill out the form in a browser, the Forms mobile app, or via embedded Teams polls. Responses flow into a tabular view with one-click Excel export and per-question summary charts.

Three form types:

- **Forms** — surveys for feedback / data collection / event registration
- **Quizzes** — multiple-choice / text / math (Education) questions with auto-graded scoring
- **Polls in Teams** — lightweight live-meeting polls authored inline in Teams; data persists back to Forms

## Part of

- ⬆ Suite: [[Microsoft 365]]

## Included in licenses

- 🎫 [[Microsoft 365 Apps for Business]]
- 🎫 [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard]] / [[Microsoft 365 Business Premium|Premium]]
- 🎫 [[Microsoft 365 F1]] / [[Microsoft 365 F3]]
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5|E5]] / [[Microsoft 365 E7|E7]]
- 🎫 [[Office 365 E1]] / [[Office 365 E3]] / [[Office 365 E5|E5]] / [[Office 365 F3]]

Also includes a free consumer tier for personal Microsoft accounts (smaller response limits).

## Capacity limits (commercial tier)

- Up to **400 forms per user**
- Up to **200 questions per form**
- Up to **5 million responses per form** (commercial tier; consumer tier is 1,000)

These are Microsoft-published current limits; verify before quoting against very-large response-volume scenarios.

## Education tier

- **Math quizzes** — formula entry and equation handling for STEM scenarios
- **Branching logic** — different question paths based on prior answers
- **Anonymous response option** — supported across commercial tiers; customer-feedback default

## Integrates with

- [[Microsoft Teams]] — Forms tab in channels; in-meeting polls; quiz distribution to a Team
- [[SharePoint Online]] — Forms web-part embeds a form on a SharePoint page; responses flow to a SharePoint list via Power Automate
- [[Power Automate]] — "When a new response is submitted" trigger drives downstream workflows (email approval, Teams post, list write)
- [[Microsoft Excel]] — one-click "Open in Excel" for response tabular view

## Talking points

- Forms is bundled in essentially every commercial M365/O365 SKU including F1 — it's a default-included surface, not an add-on conversation.
- "Microsoft Forms Pro" is the **retired** brand; the successor is [[Dynamics 365 Customer Voice]] (separately licensed) for customers who outgrew Forms' analytics. Don't position Forms Pro to net-new customers.
- Forms ↔ SharePoint Lists ↔ Power Apps is a real ladder of authoring depth: Forms for ad-hoc surveys, Lists for structured tracking, Power Apps for full applications. Customers who hit Forms' question-count or branching limits should look at [[Power Apps]] forms.
- Anonymous responses are supported but data lineage is limited (no respondent identity captured). For regulated audit scenarios, identified responses or [[Dynamics 365 Customer Voice]] are the right tools.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Forms (this note)** | Lightweight survey/quiz/poll authoring | Customer Voice / Power Apps forms | Forms is no-code, web-first, included in every M365 SKU. Suited for ad-hoc data collection. |
| **[[Dynamics 365 Customer Voice]]** | Enterprise feedback management with sentiment + lifecycle tracking | Forms | Customer Voice is the successor to retired Forms Pro; separately licensed; integrates with [[Dynamics 365]] CRM data. For NPS / CSAT / customer-feedback programs at scale. |
| **Power Apps forms** | Custom-coded forms inside [[Power Apps]] applications | Forms | Power Apps forms are part of full applications, with Dataverse storage and complex business logic. Higher authoring effort; deeper capability. |
| **SharePoint list forms** | Default forms generated for SharePoint lists | Forms | SharePoint list forms are tied to a list's columns; customizable via [[Power Apps]]. Different surface. |
| **Forms Pro** | Retired brand | Forms / Customer Voice | Discontinued; successor is Customer Voice. Do not position to new customers. |

## External links

- [Microsoft Forms help & learning](https://support.microsoft.com/forms)
- [Forms admin and licensing](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-forms-service-description)
