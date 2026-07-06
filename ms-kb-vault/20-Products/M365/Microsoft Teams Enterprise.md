---
type: product
suite: M365
category: collaboration
pillars: [Office-365]
deployment-model: [cloud]
aliases: [Teams Enterprise, Microsoft Teams Enterprise standalone]
part-of:
  - "[[Microsoft 365]]"
  - "[[Microsoft 365 Business Standard|Business Standard (no Teams)]]"
  - "[[Microsoft 365 Business Premium|Business Premium (no Teams)]]"
  - "[[Microsoft 365 E3|E3 (no Teams)]]"
  - "[[Microsoft 365 E5|E5 (no Teams)]]"
related:
  - "[[Microsoft Teams]]"
  - "[[Microsoft Teams Phone]]"
  - "[[Teams Premium]]"
  - "[[Microsoft 365 Copilot]]"
  - "[[Exchange Online]]"
  - "[[SharePoint Online]]"
  - "[[OneDrive for Business]]"
vendor: Microsoft
status: ga
tags: [product, m365, collaboration, teams, standalone-sku]
url: https://www.microsoft.com/en-us/microsoft-teams/compare-microsoft-teams-enterprise-options
---

# Microsoft Teams Enterprise

> **Standalone Teams SKU for enterprise customers without a Teams-bundled M365 suite.** The primary consumer is a customer running an **M365 "no Teams" SKU** — either an EEA customer on the EU-unbundled variant (available since 2023) or any customer worldwide after **November 1, 2025**, when Microsoft globalized the "M365 without Teams" option in response to regulatory and competitive pressure. Teams Enterprise is also the right SKU for enterprises using a non-Microsoft office productivity suite (Google Workspace) who want the full enterprise Teams experience without buying M365. List pricing: **$8.55 USD/user/month** on Microsoft's enterprise-plans page (2026). Feature-equivalent to the Teams capability inside M365 E3/E5 — this is *Teams without the rest of the suite*, not a reduced-feature Teams.

## What it is

The enterprise-tier Teams standalone SKU — full Teams capability (chat, meetings, channels, apps, calling platform) without the Office apps, Exchange, SharePoint, OneDrive, Intune, or any other M365 service. Meant as the "add Teams back" option for customers on no-Teams M365 suites, and as the "Teams without M365" option for customers committed to an alternative productivity stack.

**What's included (vs. the Teams capability in an M365 bundle):**

- Full Teams chat, channels, meetings, webinars, Teams apps platform
- Meeting capacity, recording, transcription, live captions, breakout rooms
- Teams Phone capability (the platform; PSTN calling still needs the [[Microsoft Teams Phone]] add-on and a calling-plan or Direct Routing setup)
- Teams Rooms and Teams devices integration
- Admin controls via Teams Admin Center
- Entra ID identity (requires Entra ID tenant — typically included via the base M365 SKU or purchased standalone)

**What's NOT included (the reason this is a distinct SKU):**

- Office apps (Word, Excel, PowerPoint, Outlook) — those stay with your M365 SKU
- Exchange Online mailbox — Teams calendar integration requires Exchange; no-Teams M365 SKUs include Exchange, non-Microsoft-productivity customers need to address calendar separately
- SharePoint Online / OneDrive for Business — Teams channel files and chat file storage require these; again, included in the no-Teams M365 SKU, need separate answer for pure-standalone customers
- The M365 Apps desktop suite, Intune, Purview, Entra ID P1/P2 — none of these ship with Teams Enterprise

## Part of

- ⬆ Suite: [[Microsoft 365]] (sold as a standalone SKU within the M365 family, not a sub-product of a bundle)
- 🎫 Typically paired with a **no-Teams M365 suite** — [[Microsoft 365 Business Standard|Business Standard (no Teams)]], [[Microsoft 365 Business Premium|Business Premium (no Teams)]], [[Microsoft 365 E3|E3 (no Teams)]], [[Microsoft 365 E5|E5 (no Teams)]]
- 🎫 Also viable as a standalone purchase for non-M365 customers (e.g., Google Workspace shops) who want Teams

## Included in licenses

<!-- Populated by enrich.py from reverse links. This is a standalone SKU, so "included in" is effectively itself plus any higher SKUs that bundle Teams Enterprise implicitly (none currently — the "with Teams" M365 SKUs include Teams capability directly, not the Teams Enterprise SKU). -->

## The EU unbundling (now global) — why this SKU exists today

**Timeline:**

- **Pre-2023** — Teams was bundled into every M365/O365 enterprise suite; no way to buy M365 without Teams.
- **October 2023** — In response to European Commission antitrust investigation (driven by Slack's 2020 complaint), Microsoft unbundled Teams **in the EEA and Switzerland**. Two sets of SKUs: "with Teams" (existing) and "no Teams" (new, slightly cheaper, doesn't include Teams). Teams Enterprise standalone became available in the EEA as the "add back" option.
- **April 2024** — Microsoft extended the no-Teams option globally, but initially with complex availability (by market, by contract type).
- **November 1, 2025** — **Globalization** of the unbundling completed. Any M365 customer worldwide can purchase no-Teams variants and add Teams Enterprise separately if desired. This is the current steady state.
- **2026** — Teams Enterprise pricing **$8.55/user/month** on Microsoft's enterprise-plans page; EU-region price increase of €3.72 on Teams Enterprise and Teams EEA in 2026 pricing refreshes (Teams Essentials, F1, and O365 F3 unchanged).

**Customer-level implications:**

- Most customers should stay on "with Teams" SKUs — bundled pricing is still the better deal for the typical case
- Customers with competing collaboration platforms (Slack, Zoom, Google Meet) can now genuinely compare total cost by separating Teams from the M365 bundle and evaluating each independently
- Customers migrating *away* from Teams can buy no-Teams M365 and stop paying for Teams — a real option for the first time
- Customers migrating *to* Teams from a non-Microsoft stack can buy Teams Enterprise without committing to the full M365 suite

## Integrates with

- [[Microsoft Teams]] — the product runs on the same platform; Teams Enterprise is the licensing vehicle, the product experience is identical to the Teams in an M365 bundle
- [[Microsoft Teams Phone]] — PSTN calling add-on; works with Teams Enterprise same as with bundled Teams
- [[Teams Premium]] — advanced meeting features (watermarks, intelligent recap, advanced webinars); add-on, works with Teams Enterprise
- [[Microsoft 365 Copilot]] — Copilot-in-Teams (meeting summarization, chat catch-up, agent-building in the Teams context) requires a separate M365 Copilot license and a compatible base license
- [[Exchange Online]] — required for Teams calendar integration; customers must have an Exchange license via some route (no-Teams M365 suite, standalone Exchange Online Plan 1/2, or federated Google Calendar setup)
- [[SharePoint Online]] / [[OneDrive for Business]] — required for Teams file storage; same sourcing question as Exchange

## Talking points (VAR lens)

- **"No Teams M365 + add Teams Enterprise" is mathematically almost never cheaper than "with Teams" M365 for the typical customer.** The unbundling exists for customers who genuinely don't want or need Teams — not as a cost-optimization play for customers who want Teams. Common buyer mistake: trying to save money by unbundling when they're going to add Teams back anyway. Run the math at quote time.
- **The globalization date to remember is November 1, 2025.** Before that, unbundling was effectively EEA-only in practice. Customers in the US, APAC, LATAM asking "can we buy M365 without Teams?" should be told: *"Yes, worldwide, since November 1, 2025."* This is a genuinely recent change and some account teams still misquote it.
- **Teams Enterprise is the right answer for Google Workspace shops adopting Teams.** A customer running Google Workspace for email/docs but wanting to adopt Teams for meetings/chat can buy Teams Enterprise standalone without committing to M365. Rare but real pattern in the acquiring-company scenario (Microsoft-first acquirer absorbs a Google-shop target).
- **Teams Enterprise does NOT include Teams Phone PSTN calling — that's a separate add-on.** Common confusion: customers buying "Teams Enterprise" thinking they're getting calling. They're getting the calling *platform* (Teams is the phone system), but PSTN connectivity requires [[Microsoft Teams Phone]] + either a Microsoft Calling Plan or Direct Routing to the customer's carrier.
- **Entra ID is an unstated prerequisite.** Teams Enterprise requires an Entra tenant. If the customer is genuinely standalone (no M365 at all), they need to source Entra separately — usually via Entra ID Free (included with a paid Microsoft subscription of any kind) or Entra ID P1/P2 for advanced identity features. Sanity-check identity at quote time.
- **Customers in the EEA should expect ongoing pricing volatility on this SKU.** The 2026 +€3.72 Teams Enterprise/EEA price increase is the first of what are likely to be several adjustments as Microsoft tunes the unbundled pricing model against the bundled offering. EUR price lists publish in July. Expect the next adjustment in the July 2026 / July 2027 price cycles.
- **Standalone Teams SKUs are generally exempt from the December 2025 M365 bundling changes.** When the July 2026 repackaging (MDO P1 + Intune Suite subset into E3/E5, plus Cloud PKI / Security Copilot into E5) affects bundle pricing, Teams Enterprise and Teams Essentials were **not** included in those updates — their pricing has been more stable. Useful fact when customers ask "is Teams going to change again?"

## External links

- [Compare Teams Enterprise options (Microsoft)](https://www.microsoft.com/en-us/microsoft-teams/compare-microsoft-teams-enterprise-options)
- [Teams service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/teams-service-description)
- [Microsoft 365 licensing and Teams (unbundling details)](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates)
- [Teams add-on licensing (Phone, Premium)](https://learn.microsoft.com/en-us/microsoftteams/teams-add-on-licensing/microsoft-teams-add-on-licensing)
