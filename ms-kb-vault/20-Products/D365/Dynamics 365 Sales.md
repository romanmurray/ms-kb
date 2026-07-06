---
type: product
suite: D365
category: crm
pillars: [Dynamics-365]
deployment-model: [cloud]
in-skus: [D365-Sales]
aliases: [D365 Sales]
tags: [product, d365, crm, sales]
url: https://learn.microsoft.com/en-us/dynamics365/sales/
---

# Dynamics 365 Sales

> CRM for sellers — pipeline, accounts, opportunities, quotes, conversation intelligence. Four tiers: Professional → Enterprise → Premium (adds Sales Insights AI) and Microsoft Relationship Sales (Enterprise + LinkedIn Sales Navigator).

## Tiers
- 🎫 **Sales Professional** — $65/user/month (paid yearly) — core SFA: leads, accounts, contacts, opportunities, Outlook integration
- 🎫 **Sales Enterprise** — $105/user/month (paid yearly) — full CRM: custom apps, advanced workflows, Power BI templates
- 🎫 **Sales Premium** — $150/user/month (paid yearly) — Enterprise + Sales Insights (conversation intelligence, predictive scoring, relationship analytics). [[Sales in Microsoft 365 Copilot]] is bundled at this tier *and* separately included with any [[Microsoft 365 Copilot]] license (Oct 2025+) — Premium's remaining vs-Enterprise differentiator is Sales Insights, not Copilot.
- 🎫 **Microsoft Relationship Sales** — $162/user/month (paid yearly) — Sales Enterprise + LinkedIn Sales Navigator Advanced Plus Edition. Not displayed on the consolidated D365 Sales pricing page; verify via quoting tools at gate time.

> Prices verified against [Sales pricing page](https://www.microsoft.com/en-us/dynamics-365/products/sales), April 2026. Relationship Sales not on consolidated page; price reflects the [[40-Licensing/D365/Dynamics 365 Sales|Sales license note]] (verified against quoting tools). Licensing details (channels, server-use-rights carve-outs, cross-agreement notes) on the same license note.

## Attach pricing
Subsequent qualifying D365 apps for the same user attach at **$20/user/month** (universal D365 CRM-side attach rate per MCA Product Terms — the highest-priced license is the Base, every full user must have a Base, attaches qualify against the Base).

## Built on
- [[Microsoft Dataverse]]
- Surfaces in [[Microsoft Outlook]] / [[Microsoft Teams]] via [[Sales in Microsoft 365 Copilot]]

## Where it surfaces
- Sales Hub web app — primary seller workspace (sales.dynamics.com)
- Outlook add-in — track emails, create leads from messages, work opportunities without leaving the inbox
- Microsoft Teams — Sales-in-Copilot chat, deal rooms (channel-per-opportunity pattern), call recording integration
- Mobile app (iOS / Android) — pipeline + activity capture for field sellers
- [[Sales in Microsoft 365 Copilot]] — Copilot in Outlook/Teams surfacing pipeline summaries, meeting prep, follow-up drafts
- Power BI — Sales Analytics templates (pipeline / forecast / activity workspaces)
- LinkedIn Sales Navigator — only in the Microsoft Relationship Sales tier; standalone Sales Navigator subscriptions stay separate
- Power Platform / [[Microsoft Dataverse]] — custom apps, automated workflows, custom entities (Enterprise tier and above)

## Not the same as
| Product | What it is | Relationship |
|---|---|---|
| [[Sales in Microsoft 365 Copilot]] | The Outlook/Teams Copilot layer for sellers — meeting prep, email drafting, opportunity summaries | Different product. Bundled into [[Microsoft 365 Copilot]] at no additional cost as of October 2025 (legacy "Copilot for Sales" $40 SKU retired). D365 Sales is the CRM record-keeping system; Sales-in-Copilot is the surface for working that record from Outlook/Teams. |
| Salesforce Sales Cloud | The category leader head-to-head | Salesforce dominates head-to-head. D365 Sales wedge is M365 attach + Power Platform extensibility + Microsoft-shop preference + a materially lower per-seat list (Enterprise $105 vs SF Sales Cloud Enterprise $165). |
| HubSpot Sales Hub | SMB / lower-mid-market sweet spot, freemium-anchored | D365 Sales targets mid-market and enterprise where Power Platform extensibility and M365 integration matter; HubSpot wins under ~50 seats. |
| Microsoft Relationship Sales | A *tier* of D365 Sales (Enterprise + LinkedIn Sales Navigator Advanced Plus) | Not a separate product. Frequently misquoted as one. Verify $162 list against quoting tools at gate time — figure not on consolidated pricing page. |
| Microsoft "Copilot for Sales" / "Microsoft Sales Copilot" / "Viva Sales" | Legacy names for the Outlook/Teams Copilot for sellers | Retired and folded into Sales-in-M365-Copilot in October 2025. Customers still using these names mean Sales-in-M365-Copilot now. |
| [[Sales Qualification Agent]] | Autonomous top-of-funnel lead qualification agent (GA April 2026; renamed from "Sales Development Agent" Ignite 2025 demo) | Different product class. Metered via [[Copilot Credits]], not bundled with D365 Sales seats. |
| Pipedrive / Zoho CRM / Insightly | Low-cost SMB CRMs | D365 is structurally over-spec'd for sub-50-seat deployments. Don't pitch against these; redirect to [[Dynamics 365 Business Central]]-CRM-light or sit out. |

## Talking points (VAR lens)
- **Premium-vs-Enterprise post-October-2025.** Premium's remaining differentiator vs Enterprise is *Sales Insights* (conversation intelligence, predictive scoring, relationship analytics) — not Copilot. Re-quote any Premium customer who's already on M365 Copilot: they may be paying for Copilot twice.
- **Sales Premium $150 + M365 Copilot $30 stack is common.** Premium adds the Sales Insights AI; M365 Copilot adds Sales-in-Copilot for free. Many enterprise customers carry both intentionally; some carry both unintentionally.
- **Universal $20 D365 attach.** CRM-side D365 attach rate per MCA Product Terms — Sales is often the highest-priced license (the Base), with [[Dynamics 365 Customer Service|Customer Service]] / [[Dynamics 365 Field Service|Field Service]] / [[Dynamics 365 Customer Insights|Customer Insights]] Attach dropping in at $20.
- **Microsoft Relationship Sales $162.** Not on the consolidated pricing page; verify at quote time. Price drift caught April 2026 ($135 stale → $162 current). Includes LinkedIn Sales Navigator Advanced Plus per seat — for customers wanting Navigator without a CRM commitment, the standalone LinkedIn Sales Navigator SKU is more flexible.
- **Sales Qualification Agent (GA April 2026).** Autonomous agent for top-of-funnel qualification. Metered via [[Copilot Credits]] (Commit Units or PAYG against an Azure subscription) — plan a second cost line when agents are in scope; don't bundle into the seat budget.
- **Channel availability.** MCA / EA / EAEASSCE / MPSA all carry D365 Sales — verify the per-tier per-channel matrix on the [[40-Licensing/D365/Dynamics 365 Sales|Sales license note]].
- **Industry-cloud wrappers don't add core Sales functionality.** [[Microsoft Cloud for Healthcare]] / [[Microsoft Cloud for Financial Services]] / [[Microsoft Cloud for Retail]] / [[Microsoft Cloud for Nonprofit]] layer industry data models + sample journeys on D365 Sales — they don't replace it.
- **Competitive landscape.** Salesforce Sales Cloud (category leader), HubSpot Sales Hub (SMB-mid freemium), Zoho CRM (low-cost), Pipedrive (sales-focused SMB), SugarCRM, Oracle CX Sales (legacy enterprise), SAP Sales Cloud (SAP-shop wedge), Creatio (low-code wedge), Freshsales (mid). D365 Sales wins on M365 attach, Power Platform extensibility, and Microsoft-shop preference; loses on out-of-the-box ergonomics and ecosystem breadth to Salesforce.

## Related agents
- [[Sales Qualification Agent]] — autonomous lead qualification (GA April 2026; renamed from "Sales Development Agent" demoed at Ignite 2025)

## External links
- [D365 Sales pricing](https://www.microsoft.com/en-us/dynamics-365/products/sales-pricing)
- [D365 Sales docs](https://learn.microsoft.com/en-us/dynamics365/sales/)
