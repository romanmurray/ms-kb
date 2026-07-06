---
type: product
suite: D365
category: crm
pillars: [Dynamics-365]
deployment-model: [cloud]
in-skus: [D365-Customer-Service]
aliases: [D365 CS, Customer Service]
related:
  - "[[Dynamics 365 Contact Center]]"
  - "[[Dynamics 365 Field Service]]"
  - "[[Service in Microsoft 365 Copilot]]"
tags: [product, d365, crm]
url: https://learn.microsoft.com/en-us/dynamics365/customer-service/
---

# Dynamics 365 Customer Service

> Service-side CRM — case management, knowledge base, queues, SLA tracking, omnichannel routing. Three tiers: Professional → Enterprise → Premium. Premium bundles [[Dynamics 365 Contact Center]] (Full) plus base Copilot Credit capacity for four included autonomous agents.

## Tiers
- 🎫 **Customer Service Professional** — $50/user/month (paid yearly) — basic case management, knowledge base, email/web routing
- 🎫 **Customer Service Enterprise** — $105/user/month (paid yearly) — full CRM-side service: omnichannel routing, custom apps + Power BI templates, advanced workflows
- 🎫 **Customer Service Premium** — $195/user/month (paid yearly) — Enterprise + bundled [[Dynamics 365 Contact Center]] (Full) + base Copilot Credit capacity for four included agents ([[Case Management Agent]], [[Customer Intent Agent]], [[Customer Knowledge Management Agent]], [[Quality Evaluation Agent]]). [[Service in Microsoft 365 Copilot]] is separately included with any [[Microsoft 365 Copilot]] license (Oct 2025+) — distinct from the Premium agent bundle.

> Prices verified against [Customer Service pricing page](https://www.microsoft.com/en-us/dynamics-365/products/customer-service), April 2026. Licensing details (channels, attach math, MPSA Premium-tier exclusion, cross-agreement notes) on [[40-Licensing/D365/Dynamics 365 Customer Service|the Customer Service license note]].

## Current offers
- 🔥 **40% channel promo — Oct 1 2025 – Jun 30 2026.** Applies to CS Premium + Contact Center SKUs. CSP and EA channels only; not stackable. Lead pricing lever for anything in the CS-Premium / Contact-Center family through Q2 2026.

## Attach pricing
Subsequent qualifying D365 apps for the same user attach at **$20/user/month** (universal D365 CRM-side attach rate per MCA Product Terms). Distinct from the [[Dynamics 365 Contact Center]]-on-CS-Enterprise attach (~$90), which is a Contact-Center-specific rate on top of the generic $20 attach framework.

## Built on
- [[Microsoft Dataverse]]

## Where it surfaces
- Customer Service workspace — primary agent surface (modern unified-interface app)
- Customer Service Hub — legacy unified-interface app; coexists with workspace
- Outlook — case-from-email, case activities surface in agent's inbox
- Microsoft Teams — omnichannel agent surface, supervisor dashboards, Teams-as-a-channel for internal escalation
- Mobile app (iOS / Android) — supervisor monitoring + agent on-the-go
- [[Copilot Studio]] / Power Virtual Agents — chatbot-to-agent escalation flows; intent routing
- Knowledge base authoring — rich-text articles, SharePoint-backed, AI-suggested article matching
- Power BI — Customer Service Analytics workspace (case volume / SLA compliance / agent productivity)
- Native Customer Service Copilot in workspace — case-summary, similar-case search, draft email/chat

## Not the same as
| Product | What it is | Relationship |
|---|---|---|
| [[Dynamics 365 Contact Center]] | Standalone CCaaS — voice + digital channels + IVR + agent-assist Copilot | Contact Center is the **channels and voice infrastructure** that delivers conversations into Customer Service (or into Salesforce / ServiceNow / Zendesk). Different product, separately sold. CS Premium **bundles** Contact Center Full; CS Enterprise can attach Contact Center for ~$90/u/mo. |
| Salesforce Service Cloud | Category leader, head-to-head competitor | Salesforce dominates head-to-head. CS wedge is M365 attach + Power Platform extensibility + Microsoft-shop preference. CS Enterprise $105 vs SF Service Cloud Enterprise $165 list — material price gap. |
| ServiceNow Customer Workflows | ITSM-native vendor expanding into CRM | ServiceNow Customer Service Management Pro is the head-to-head SKU; common evaluation in customers already running ServiceNow ITSM. CS wedge is M365 + Power Platform; ServiceNow wedge is workflow-platform consistency. |
| Zendesk Suite | SMB and lower-mid-market support sweet spot | Zendesk leads in support-ticket simplicity + lower per-seat list. CS targets mid+enterprise where Power Platform attach and case-management depth matter. |
| [[Service in Microsoft 365 Copilot]] | Copilot in Outlook/Teams for service agents on **third-party** stacks | Different buyer. For customers running Salesforce / ServiceNow / Zendesk who want Microsoft's Copilot layer in Outlook/Teams. Not a CRM. Bundled into [[Microsoft 365 Copilot]] at no additional cost (Oct 2025+); legacy "Copilot for Service" $50 SKU retired. |
| [[Dynamics 365 Field Service]] | Mobile workforce dispatch + technician management | Different product, common attach. Case-to-dispatch handoff is the typical CS+FS workflow. CS handles the desk-agent case; FS handles the on-site technician. |
| Customer Service Voice (legacy) | Standalone voice SKU before the 2024 Contact Center re-platform | Retired. Customers asking about it are pointing at what's now Contact Center Voice. Redirect explicitly. |
| The four bundled agents (Case Management / Customer Intent / Customer Knowledge Management / Quality Evaluation) | Autonomous agents bundled as a CS Premium-tier benefit | Not separately-licensed products at the CS-seat level — bundled with Premium. Autonomous use **beyond bundled capacity** is metered via [[Copilot Credits]]; plan for two cost lines when agent volume is real. |

## Talking points (VAR lens)
- **40% channel promo Oct 1 2025 – Jun 30 2026.** Applies to CS Premium + Contact Center SKUs. CSP and EA channels only; not stackable with other discounts. Lead pricing lever for anything in the CS-Premium / Contact-Center family through Q2 2026.
- **CS Premium $195 attractive when Contact Center Full is in scope.** Contact Center Full standalone is $110, so net Premium lift over Enterprise is $90/u/mo for Contact Center + four bundled agents. Typically the right answer for omnichannel-from-day-one deployments.
- **CS Enterprise → Contact Center attach ~$90/u/mo.** A Contact-Center-specific discounted rate, distinct from the universal $20 D365 multi-app attach. Not on consolidated marketing page; verify against quoting tools at gate time.
- **Universal $20 D365 attach.** Subsequent qualifying D365 apps for the same user attach at $20/u/mo per MCA Product Terms — CS commonly attaches alongside Sales in CRM-stack deployments.
- **MPSA exclusion of CS Premium.** CS is in MPSA per the [[40-Licensing/D365/Dynamics 365 Customer Service|Customer Service license note]], but the Premium tier is excluded — caveat on MPSA quotes.
- **Customer Service Voice retirement.** Customers asking about the legacy Voice SKU should be redirected to Contact Center Voice tier (channel/quoting motion only, not on consolidated marketing page).
- **Industry-cloud wrappers don't add CS core functionality.** [[Microsoft Cloud for Healthcare]] / [[Microsoft Cloud for Financial Services]] layer industry data models, branch templates, and compliance journeys on top of CS; they don't replace it.
- **The "do you also need Contact Center" question is the leading question on every CS Enterprise quote.** Voice-in-scope → attach Contact Center Full or quote CS Premium. Digital-only → attach Contact Center Digital (~$95) or stay CS Enterprise.
- **Four-agent bundle in Premium runs on [[Copilot Credits]] beyond bundled capacity.** Plan for Commit Units or PAYG-against-an-Azure-subscription as a second cost line — agents themselves are not a flat per-seat charge.
- **Competitive landscape.** Salesforce Service Cloud (category leader head-to-head), ServiceNow Customer Workflows (ITSM-adjacent), Zendesk Suite (SMB-mid), Freshworks Freshdesk (mid), Oracle Service Cloud (legacy), SAP Service Cloud (SAP-shop wedge), Kustomer (Meta-acquired-then-divested 2023), Genesys + a CRM (CCaaS partner pattern that competes against Contact-Center+CS). CS wins on M365 attach + Power Platform extensibility; loses on out-of-the-box ergonomics + ecosystem breadth to Salesforce.

## Related
- [[Dynamics 365 Contact Center]] — standalone CCaaS bundled into CS Premium; can also be attached to CS Enterprise at a discounted rate
- [[Dynamics 365 Field Service]] — case-to-dispatch handoff for on-site service work
- [[Service in Microsoft 365 Copilot]] — Copilot in Outlook/Teams for service agents on third-party stacks (not additive to Contact Center, which has Copilot agent assist built in)

## External links
- [D365 Customer Service pricing](https://www.microsoft.com/en-us/dynamics-365/products/customer-service)
- [D365 Customer Service docs](https://learn.microsoft.com/en-us/dynamics365/customer-service/)
