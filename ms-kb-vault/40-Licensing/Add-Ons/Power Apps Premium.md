---
type: license
suite: Power-Platform
sku-family: Power Apps
price-usd: 20.00
billing: per-user-per-month
aliases: [Power Apps Per User, PAP, Power Apps Premium license]
prerequisites: []
compatible-addons:
  - "[[Power Automate Premium]]"
tags: [license, addon, power-platform, low-code]
url: https://www.microsoft.com/en-us/power-platform/products/power-apps/pricing
---

# Power Apps Premium (license)

> Standalone per-user [[Power Apps]] license that unlocks unlimited **canvas + model-driven apps**, unlimited [[Power Pages]] websites for the licensed user, premium connectors (SAP, ServiceNow, Salesforce, Oracle, SQL Server, etc.), custom connectors, and production [[Microsoft Dataverse|Dataverse]]. **$20/user/month** (drops to **$12/user/month at 2,000+ new user licenses**). Formerly marketed as "Power Apps per user plan" — renamed to Premium when the SKU consolidated.

**Price:** $20.00 /user/month (annual billing). **Volume tier:** $12.00 /user/month at **2,000+ *new* user licenses** — a 40% concession on net-new seats. Important: the volume tier applies to new licenses, not retroactively to existing seats on renewal, so plan the renewal math accordingly. _List price verified 2026-04-26 against the [Microsoft Power Apps pricing page](https://www.microsoft.com/en-us/power-platform/products/power-apps/pricing)._
**Prerequisites:** None — PAP stands alone. Users typically already hold [[Microsoft 365 E3]] / [[Microsoft 365 E5]] or another M365 SKU for seeded Power Apps rights, but that's not a licensing prerequisite for PAP itself.
**Channels:** CSP/NCE, EA (+EAS, SCE) [as "Power Apps Premium (User SL)"], MCA-E [as "Power Apps Premium (User SL)"], EES [as "Power Apps Premium (User SL)" Additional Product], Web Direct. **NOT in MPSA or OVOVS** under the current "Power Apps Premium" name. MPSA still publishes the legacy "Power Apps plan (User SL)" and "Power Apps per app plan" only — MPSA customers attach via the legacy SKU name (functionally equivalent to PAP) or route new purchases through MCA-E / CSP. The 2,000-seat volume SKU appears in MCA Product Terms as **"Power Apps plan (2000 Seat Minimum) (User SL)"** — sometimes ordered separately from base PAP.

**Cross-agreement notes:** PAP is "Additional Product" wherever it appears — explicit per-user attach required (not bundled into any base SKU). True-Up Eligible in EAEASSCE for both Power Apps and Power Automate (rare for non-base SKUs — supports the maker-rollout-first-then-true-up pattern). The Power Apps SKU family is mid-rename across Product Terms: the renamed **"Power Apps Premium (User SL)"** sits alongside legacy **"Power Apps plan (User SL)"** in EAEASSCE / MCA / EES; both publish in parallel for renewal continuity. EAEASSCE also lists **"Power Apps Per App"** and **"Power Apps per app plan"** in parallel — same dual-naming pattern. For new quotes, lead with "Power Apps Premium" naming; for renewing customers, expect line items using whichever SKU name was on the prior agreement. Bundled-in detection: **NOT bundled in any M365 / D365 base SKU** — those carry only seeded Power Apps rights ([[Power Platform Seeded Use Rights]]). Crossing seeded boundaries (premium connectors, custom connectors, production Dataverse) requires PAP or per-app.

## VAR positioning

- **Always start with the seeded-use-rights conversation — don't over-sell.** The #1 customer question is "do we need to buy something?" — 95% of the time, the answer sits in [[Power Platform Seeded Use Rights]]. Customers building apps with SharePoint/Teams/Outlook as the data source using standard connectors only are still inside seeded territory. PAP kicks in when they need SAP, Salesforce, ServiceNow, SQL Server, Oracle, custom connectors, or production Dataverse.
- **Per-app vs Premium economics — break-even at 4 apps.** [[Power Apps]] per-app is $5/user/app/month (one app per license). Break-even vs PAP's $20 is at **4 apps per user**. Customers with one or two specific apps should go per-app (cheaper per-seat); makers building a multi-app portfolio should go Premium (one SKU covers all). **Channel caveat:** per-app was removed from the Jan 2026 Licensing Guide — **EA renewals and CSP remain orderable; new MPSA / Web Direct blocked**. For greenfield quotes, Premium is the safer long-term bet.
- **PAYG fit:** Pay-as-you-go is $10/active user/app/month billed through an Azure subscription — only users who actually open the app in a month are billed. Good fit for seasonal / low-engagement apps where per-user seats over-buy (e.g., a quarterly compliance-attestation app that 80% of users never launch). Requires an active Azure commitment with billing configured.
- **The 2,000-seat volume tier is *new-license only*.** A customer with 1,800 existing PAP seats renewing can't just drop to $12 — the concession applies to **net-new** licenses on orders of 2,000+. Implication: the $12 tier is most useful for greenfield enterprise rollouts and large department expansions, not retroactive discount math on existing fleets. Customers in the 1,500–1,800 seat range considering expansion should model a 200–500 net-new order crossing the 2,000 threshold to capture the concession on the expansion tranche.
- **Copilot-era capabilities (2026).** The current pricing page markets PAP as including **agentic features in apps** and **Microsoft 365 Copilot chat in apps**. Historically PAP sold on the connectors story; the 2026 positioning layers Copilot / agent integration on top. Worth surfacing to customers still evaluating on the old connectors-only frame.
- **⚠ AI Builder credits and licensing are shifting in two phases.** The 5,000 AI Builder service credits per user per month currently seeded in PAP **are scheduled for removal in November 2026**. Separately, since **November 1, 2025**, new AI Builder capacity add-ons can only be purchased as renewals or true-ups by *existing* customers — **new customers must buy Copilot Credits** for AI Builder consumption instead. In practice, AI Builder features consume AI Builder credits first, then overflow to Copilot Credits if any are assigned. Post-November 2026: seeded credits go away; customers rely on existing AI Builder add-ons (existing customers only) or Copilot Credits (everyone). Consult the current licensing guide for the customer's specific path at quote time. Customers being quoted *because of* the included AI Builder entitlement are exposed — flag the date in deal notes.
- **Common misconception:** customers treat "Power Apps Premium" as a separate product from "Power Apps." It's not — Premium is the license tier that lights up production capabilities on the same [[Power Apps]] product. "Power Apps vs Premium" evaluations are really "seeded rights vs paid rights" conversations.

## Step-up paths

- ⬆ Dataverse capacity add-ons — once PAP users consume the included 250 MB database + 2 GB file per seat, capacity add-ons scale storage (database / file / log) on top
- ⬆ Power Pages authenticated-user / page-view add-ons — external-facing portal scenarios (anonymous or external authenticated users) require capacity add-ons on top of the licensed-user Power Pages inclusion
- ⬆ Copilot Credits (new customers) or AI Builder capacity add-on renewals (existing customers) — for AI-heavy scenarios at scale, and the only paths for AI Builder consumption post-November 2026

## Compatible add-ons

- 🎫 Dataverse storage add-ons — database / file / log capacity (1 GB increments)
- 🎫 AI Builder capacity add-ons (existing customers, renewal/true-up only) or Copilot Credits (new customers) — for AI-heavy scenarios at scale
- 🎫 Power Pages authenticated-user / page-view add-ons — for external-facing portal scale-out
- 🎫 [[Power Automate Premium]] — stacks freely; different entitlement surface (flows vs apps)

## Bundled in

- ❌ Power Apps Premium is **not** bundled into any M365 or D365 SKU. M365 SKUs include **seeded** Power Apps rights (see the Seeded Use Rights note) — standard connectors only, scoped to in-context M365 data, Dataverse for Teams only. Crossing any seeded line requires PAP or a per-app license.

## Includes (key features)

- Unlimited canvas + model-driven apps per licensed user
- **Unlimited Power Pages websites for the licensed user** — external-facing scenarios (anonymous or external authenticated users) require authenticated-user / page-view capacity add-ons
- **Premium connectors** — SAP, ServiceNow, Salesforce, Oracle DB, SQL Server, Snowflake, and 700+ others
- **Custom connectors** — wrap any REST API (internal LOB systems, third-party SaaS lacking a prebuilt connector)
- **On-premises data gateway** — connect to on-prem databases and file shares from cloud apps
- **Production Dataverse** — standalone environments, custom tables, external sharing (not Dataverse-for-Teams scope-limited)
- **Dataverse per-user capacity: 250 MB database + 2 GB file storage** (pooled at tenant); capacity add-ons available for scale
- AI Builder service credits: **5,000 credits/user/month** — ⚠ **scheduled for removal in November 2026**; see VAR positioning for the post-November-2026 path (Copilot Credits for new customers; existing customers may renew AI Builder add-ons)
- **Agentic features in apps** (2026 addition per pricing page)
- **Microsoft 365 Copilot chat in apps** (2026 addition per pricing page)

## Best for

- Makers + power-users building business apps requiring premium connectors, custom APIs, or production Dataverse
- Enterprises standardizing on Power Apps as a first-class low-code surface (not point-solution PAYG deployments)
- Greenfield enterprise rollouts + large net-new departmental expansions at 2,000+ seat scale — the volume tier makes per-seat economics dramatically better
- Teams graduating from Dataverse-for-Teams to full Dataverse — PAP is the natural bridge

## External links

- [Power Apps pricing (Microsoft)](https://www.microsoft.com/en-us/power-platform/products/power-apps/pricing)
- [Power Platform Licensing Guide](https://go.microsoft.com/fwlink/?linkid=2085130)
- [Power Apps licensing FAQ (Microsoft Learn)](https://learn.microsoft.com/en-us/power-platform/admin/powerapps-flow-licensing-faq)
