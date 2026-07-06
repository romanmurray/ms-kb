---
type: license
suite: Power-Platform
sku-family: Power Automate
price-usd: 15.00
billing: per-user-per-month
aliases: [Power Automate Per User, PAuP, Power Automate Premium license, Power Automate per user with attended RPA]
prerequisites: []
compatible-addons:
  - "[[Power Apps Premium]]"
tags: [license, addon, power-platform, automation, rpa]
url: https://www.microsoft.com/en-us/power-platform/products/power-automate/pricing
---

# Power Automate Premium (license)

> Standalone per-user [[Power Automate]] license that unlocks unlimited cloud flows with **premium + custom connectors**, **one attended RPA bot** (Power Automate Desktop), **Process Mining**, and **production [[Microsoft Dataverse|Dataverse]] capacity**. **$15/user/month**. Formerly "Power Automate per user plan" / "Power Automate per user with attended RPA" — consolidated into Premium. **Does NOT include unattended RPA** — that requires Power Automate Process at $150/bot/month (capacity license detailed on the Power Automate product note).

**Price:** $15.00 /user/month (annual billing). _List price verified 2026-04-26 against the [Microsoft Power Automate pricing page](https://www.microsoft.com/en-us/power-platform/products/power-automate/pricing)._
**Prerequisites:** None — PAuP stands alone. Users typically already hold [[Microsoft 365 E3]] / [[Microsoft 365 E5]] or another M365 SKU for seeded Power Automate rights, but that's not a licensing prerequisite for PAuP itself.
**Channels:** CSP/NCE, EA (+EAS, SCE) [as "Power Automate Premium (User SL)"], MCA-E [as "Power Automate Premium (User SL)"], EES [as "Power Automate Premium (User SL)" Additional Product], Web Direct. **NOT in MPSA or OVOVS** under the current "Power Automate Premium" name. MPSA still publishes legacy "Power Automate per user with attended RPA plan (User SL)" and "Power Automate per user (User SL)" only — MPSA customers attach via the legacy SKU name (functionally equivalent to PAuP) or route new purchases through MCA-E / CSP.

**Cross-agreement notes:** PAuP is "Additional Product" wherever it appears — explicit per-user attach required. True-Up Eligible in EAEASSCE for both Power Automate and Power Apps (supports the maker-rollout-first-then-true-up pattern). The Power Automate SKU family is mid-rename across Product Terms: **"Power Automate Premium (User SL)"** sits alongside legacy **"Power Automate per user with attended RPA plan (User SL)"** and **"Power Automate per user (User SL)"** in EAEASSCE / MCA / EES; all three publish in parallel for renewal continuity. For new quotes, lead with "Power Automate Premium" naming; for renewing customers, expect line items using whichever SKU name was on the prior agreement. **Capacity-license companions** ([[Power Automate]] product note covers detail): Power Automate Process ($150/bot/mo), Hosted Process ($215/bot/mo), Process Mining add-on ($5,000/tenant/mo), unattended RPA add-on, AI Builder capacity add-on, Dataverse capacity. Bundled-in detection: **NOT bundled in any M365 / D365 base SKU** — those carry only seeded Power Automate rights ([[Power Platform Seeded Use Rights]]). Crossing seeded boundaries (premium connectors, custom connectors, on-prem gateway, RPA) requires PAuP or per-flow.

## VAR positioning

- **Always start with the seeded-use-rights conversation — don't over-sell.** Same as [[Power Apps Premium|Power Apps]]: the #1 customer question is "do we need to buy something?" and the answer lives in [[Power Platform Seeded Use Rights]]. Simple approvals, notifications, and Teams-internal flows using standard connectors stay seeded. PAuP kicks in when the customer needs premium connectors (SAP, Salesforce, ServiceNow, SQL Server, Oracle), custom connectors, the HTTP action, on-prem gateway, or any RPA.

- **Attended vs unattended RPA is the #1 misframing.** Premium includes **1 attended bot** per licensed user — the user must be signed in and the bot runs on their registered machine, either full-screen or picture-in-picture alongside their normal work. **Unattended RPA** (bot runs on a server with no user logged in) is NOT included — it requires **Power Automate Process** at $150/bot/month, a capacity license detailed on the [[Power Automate]] product note. Customers evaluating "can we automate X overnight without a user signed in?" are outside PAuP scope and need to budget Process licenses separately.

- **A Premium user is still required in Process-heavy deployments.** Per Microsoft Learn: "Allocation of a Process license to a machine (required by the unattended mode) still pre-requires the machine was registered by a Power Automate Premium user." Implication — you **can't** build a pure Process-only unattended-RPA deployment. At least one Premium user is needed for machine registration, desktop-flow authoring, and portal monitoring (several Power Automate portal pages — workqueue, machine list, desktop flow list — are Premium-only). When scoping an unattended-RPA engagement, always add at least one Premium seat as part of the core platform team.

- **Process Mining bundled is an underrated differentiator.** PAuP includes full Process Mining + Task Mining with 50 MB data storage per license (pooled up to 100 GB/tenant). This was previously sold as a separate **$5,000/tenant/month** add-on (Power Automate Process Mining, formerly Minit) — **~$60k/year tenant spend**. Process Mining is the discovery tool that precedes RPA — *where are our inefficiencies?* — and bundling it into the per-user license turns pre-RPA process discovery from a ~$60k/year tenant spend into a per-seat cost. Worth leading with in customer conversations about process improvement, not just automation.

- **Per-user vs per-flow economics.** A $15/mo Premium seat is cost-effective when the user is *authoring their own flows* across many scenarios. For one critical automation used by many people (e.g., a shared approval flow triggering HR workflows for 200 staff), a single Power Automate Process license at $150/mo on that flow is dramatically cheaper than 200 × $15 Premium seats — because Process licenses the *flow*, not the triggerers. Always model both shapes before quoting: per-user Premium for "many authors, many flows"; per-flow Process for "one flow, many users."

- **Action limits matter for heavy flows.** Premium allocates 40k daily actions per user; Process allocates 250k per license and can stack up to 10 licenses on a single cloud flow (adding 250k daily actions each). Customers building chatty integrations (iterating over large SharePoint lists, looping on each row in a database query) can hit user limits fast — the fix is either Process stacking on the flow, a redesign to reduce action count, or moving the trigger to a Process-licensed flow. Diagnose via the Power Platform admin center request reports before prescribing.

- **⚠ AI Builder credits and licensing are shifting in two phases.** The 5,000 AI Builder service credits per user per month currently seeded in PAuP **are scheduled for removal in November 2026**. Separately, since **November 1, 2025**, new AI Builder capacity add-ons can only be purchased as renewals or true-ups by *existing* customers — **new customers must buy Copilot Credits** for AI Builder consumption instead. In practice, AI Builder features consume AI Builder credits first, then overflow to Copilot Credits if any are assigned. Post-November 2026: seeded credits go away; customers rely on existing AI Builder add-ons (existing customers only) or Copilot Credits (everyone). Consult the current licensing guide for the customer's specific path at quote time.

- **Common misconception:** customers conflate "Power Automate Premium," "Power Automate Process," and "Power Automate Desktop." **Premium** = per-user license for authoring cloud flows + 1 attended RPA bot. **Process** = per-flow / per-bot capacity license for unattended RPA and flow-level entitlement. **Desktop** = the Power Automate Desktop client application (free to install on Windows, but attended execution requires Premium and unattended requires Process). All three are needed in a mature RPA deployment.

## Step-up paths

- ⬆ Power Automate Process ($150/bot/month) — unattended RPA capacity license; per-flow or per-bot (detailed on the Power Automate product note)
- ⬆ Power Automate Hosted Process ($215/bot/month) — Microsoft-hosted VM; no on-prem VM management
- ⬆ Dataverse capacity add-ons — when PAuP users consume the included 250 MB database + 2 GB file per seat, capacity add-ons scale storage on top
- ⬆ Copilot Credits (new customers) or AI Builder capacity add-on renewals (existing customers) — for AI-heavy scenarios at scale, and the only paths for AI Builder consumption post-November 2026

## Compatible add-ons

- 🎫 Power Automate Process — stacks on top as the unattended-RPA capacity license (detailed on the Power Automate product note)
- 🎫 AI Builder capacity add-ons (existing customers, renewal/true-up only) or Copilot Credits (new customers) — for AI-heavy automations
- 🎫 Dataverse storage add-ons — database / file / log capacity (1 GB increments)
- 🎫 [[Power Apps Premium]] — pairs for end-to-end app+flow builds

## Bundled in

- ❌ Power Automate Premium is **not** bundled into any M365 or D365 SKU. M365 SKUs include **seeded** Power Automate rights (see the Seeded Use Rights note) — standard connectors only, scoped to in-context M365 data. D365 seats seed Power Automate scoped to that D365 app's data. Crossing any seeded line requires PAuP.

## Includes (key features)

- Unlimited cloud flows per licensed user (within daily action limits — **40k actions/user/day**)
- **Premium connectors** — SAP, ServiceNow, Salesforce, Oracle DB, SQL Server, Snowflake, and 700+ others
- **Custom connectors** — wrap any REST API
- **On-premises data gateway** — connect to on-prem databases and file shares
- **1 attended RPA bot** — Power Automate Desktop attended mode (full-screen or picture-in-picture); user must be signed in
- **Process Mining + Task Mining** — 50 MB data storage per license (pooled up to 100 GB/tenant); full process + task mining capabilities
- **Business process flows** — guided multi-step process UI for D365 / Dataverse scenarios
- **Dataverse per-user capacity: 250 MB database + 2 GB file storage** (pooled at tenant)
- AI Builder service credits: **5,000 credits/user/month** — ⚠ **scheduled for removal in November 2026**; see VAR positioning for the post-November-2026 path (Copilot Credits for new customers; existing customers may renew AI Builder add-ons)

## Best for

- Makers building cloud flows across multiple business systems (premium connectors, custom APIs, on-prem data)
- Organizations starting an RPA practice with attended automation (user-supervised desktop bots) before investing in unattended infrastructure
- Customers using Process Mining for pre-RPA process discovery — PAuP turns what was a ~$60k/year separate spend into a per-user cost
- Core automation platform teams — at least one Premium seat is required in any Process-heavy deployment for machine registration, desktop-flow authoring, and portal access

## External links

- [Power Automate pricing (Microsoft)](https://www.microsoft.com/en-us/power-platform/products/power-automate/pricing)
- [Types of Power Automate licenses (Microsoft Learn)](https://learn.microsoft.com/en-us/power-platform/admin/power-automate-licensing/types)
- [AI Builder licensing overview (Microsoft Learn)](https://learn.microsoft.com/en-us/ai-builder/administer-licensing)
- [Power Platform Licensing Guide](https://go.microsoft.com/fwlink/?linkid=2085130)
