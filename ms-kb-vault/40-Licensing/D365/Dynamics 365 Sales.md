---
type: license
suite: D365
sku-family: Sales
aliases: [D365 Sales license, Dynamics 365 Sales license]
compatible-addons:
  - "[[Microsoft 365 Copilot]]"
  - "[[Power BI Pro]]"
  - "[[Power Apps]]"
best-for-roles:
  - "[[Sales Professional]]"
best-for-industries:
  - "[[Manufacturing]]"
  - "[[Financial Services]]"
  - "[[Retail]]"
includes-products:
  - "[[Dynamics 365 Sales]]"
tags: [license, d365, sales]
url: https://www.microsoft.com/en-us/dynamics-365/products/sales
---

# Dynamics 365 Sales (licensing)

> Four tiers: Professional, Enterprise, Premium (adds [[Sales in Microsoft 365 Copilot|Sales Copilot capability]] + Sales Insights), Relationship Sales (Enterprise + LinkedIn Sales Navigator). Per-user licensing across the board.

**Tiers & price (per user/month):**
- **Sales Professional:** $65 — core SFA (accounts, contacts, leads, opportunities)
- **Sales Enterprise:** $105 — full CRM: custom apps, advanced workflows, Power BI templates
- **Sales Premium:** $150 — Enterprise + [[Sales in Microsoft 365 Copilot|Sales Copilot capability]] + Sales Insights (conversation intelligence, predictive scoring)
- **Relationship Sales:** $162 — Sales Enterprise + LinkedIn Sales Navigator

**Subsequent qualifying app:** $20/user/month (the universal D365 attach rate for CRM-side apps; per MCA Product Terms "Prerequisites for Base and Attach user subscription licenses": the highest-priced license is the Base, every full user must have a Base license, attaches must qualify against the Base).

**Channels:** CSP/NCE, Web Direct (MCA-E), MPSA (USGCC tagged on Sales Enterprise + Sales Enterprise Device SL), EA/EAS/SCE (USGCC tagged on Sales Enterprise + Device SL), EES (Student Offering — academic-priced). **Not in OVOVS Availability** (D365 cloud SLs are not sold via Open Value).
**Cross-agreement notes:**
- **Microsoft Relationship Sales** = D365 Sales Enterprise + LinkedIn Sales Navigator Advanced Plus Edition; Navigator is sole-use for that subscription per MCA Product Terms.
- **Sales Professional** has reduced server use rights (no on-prem server install rights via the D365 Plan / Customer Engagement Plan path) — Sales Enterprise/Premium do get server use rights via those plans.
- **OVOVS exclusion** (per MCA): customers licensed for D365 online services through Open License / Open Value / OVS do **not** get D365 server use rights regardless of tier.
- **Prices verified** against the live D365 Sales pricing page (April 2026). Relationship Sales tier not displayed on the consolidated public pricing page; verify against quoting tools at gate time.

## VAR positioning
- **The CRM default quote.** Sales is Microsoft's flagship CRM SKU. Customers evaluating Salesforce Sales Cloud, HubSpot Sales Hub, Pipedrive, or Zoho CRM are the primary comparison set.
- **Premium vs Enterprise now rests on Sales Insights, not Copilot.** As of October 2025 the sales Copilot capability is bundled into [[Microsoft 365 Copilot]] at no additional cost (see [[Sales in Microsoft 365 Copilot]]) — there is no longer a standalone "Copilot for Sales" SKU to stack. Premium's remaining value-add vs Enterprise is **Sales Insights** (conversation intelligence, predictive scoring, relationship analytics). Default-quote Premium when those analytics are in scope; Enterprise is sufficient when the customer has M365 Copilot and doesn't need the analytics layer.
- **Sales Qualification Agent framing.** Sales Premium exposes [[Sales Qualification Agent]] capabilities (GA April 2026; renamed from the "Sales Development Agent" demoed at Ignite 2025). Two documented modes — Research-only and Research-and-engage. Metering runs on Copilot Credits separately from D365 Sales seat licenses, so plan for a distinct cost line when SQA is in scope.
- **Relationship Sales vs standalone Navigator.** Relationship Sales at $162 includes LinkedIn Sales Navigator. Buying Enterprise ($105) + standalone Sales Navigator separately is typically comparable or more expensive, depending on Navigator tier. Relationship Sales wins when the customer was going to buy both anyway.
- **vs Salesforce Sales Cloud.** The Microsoft angle: M365 integration ([[Sales in Microsoft 365 Copilot]] is included with any M365 Copilot license — no Einstein-style AI add-on line), Dataverse integration with [[Dynamics 365 Customer Service]] / [[Dynamics 365 Customer Insights]] / [[Dynamics 365 Marketing]] (now Journeys), and Sales Insights analytics bundled in Premium rather than Einstein-billed-on-top. Salesforce's counter: app ecosystem depth, AppExchange, and mindshare among sales ops leaders.

## Step-up paths
- **Professional → Enterprise** — when custom apps, advanced workflows, or Power BI templates become requirements.
- **Enterprise → Premium** — the default path when Sales Insights (conversation intelligence, predictive scoring, relationship analytics) is in scope. Since the Copilot capability itself is now bundled in [[Microsoft 365 Copilot]], Premium is no longer the path for "getting Copilot" — it's the path for the analytics layer on top.
- **Enterprise → Relationship Sales** — when LinkedIn Sales Navigator is already in the customer's stack or being considered.

## Compatible add-ons
- 🎫 [[Microsoft 365 Copilot]] — required to light up [[Sales in Microsoft 365 Copilot]] for the seller (the Copilot capability itself is included in M365 Copilot at no additional cost; the M365 Copilot license is the prerequisite)
- 🎫 LinkedIn Sales Navigator — can be bought standalone or via Relationship Sales bundle
- 🎫 [[Power BI Pro]] — custom reporting beyond built-in templates
- 🎫 [[Power Apps]] — custom entities / low-code extensions on the Sales Dataverse

## Includes (products)
- [[Dynamics 365 Sales]]

## Includes (key features)
Grouped by tier:

**Professional**
- Core SFA: leads, accounts, contacts, opportunities
- Outlook integration
- Basic reporting

**Enterprise (adds to Pro)**
- Custom apps + custom entities
- Advanced workflows (business process flows, rules)
- Power BI embedded templates

**Premium (adds to Enterprise)**
- Sales in Microsoft 365 Copilot (tier-bundled; also included with any Microsoft 365 Copilot license as of October 2025)
- Sales Insights:
  - Conversation intelligence (call transcription + analysis)
  - Predictive lead + opportunity scoring
  - Relationship analytics
- Sales Qualification Agent access (GA April 2026; renamed from "Sales Development Agent" demoed at Ignite 2025) — metered on Copilot Credits, not the seat license

**Relationship Sales (Enterprise + LinkedIn Sales Navigator)**
- All Enterprise features
- LinkedIn Sales Navigator (integrated)
- InMail credits
- Lead recommendations from LinkedIn
- Does NOT include Sales Insights (that's Premium); the Copilot capability itself is available via a separate Microsoft 365 Copilot license

## Best for
- **Roles:** [[Sales Professional]]
- **Industries:** [[Manufacturing]] B2B, [[Financial Services]], [[Retail]] B2B, professional services, technology
- **Company size:** sub-50-person sales teams on Professional; enterprise sales orgs on Enterprise/Premium/Relationship Sales

## External links
- [D365 Sales pricing](https://www.microsoft.com/en-us/dynamics-365/products/sales-pricing)
- [D365 Sales docs](https://learn.microsoft.com/en-us/dynamics365/sales/)
