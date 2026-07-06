---
type: product
suite: M365
category: employee-experience
pillars: [Office-365]
deployment-model: [cloud]
in-skus: [Viva-Suite]
aliases: [Viva Insights, MyAnalytics, Workplace Analytics]
part-of:
  - "[[Microsoft Viva Suite]]"
  - "[[Microsoft 365]]"
  - "[[Microsoft 365 Copilot]]"
related:
  - "[[Microsoft Outlook]]"
  - "[[Microsoft Teams]]"
  - "[[Microsoft 365 Copilot]]"
  - "[[Viva Glint]]"
vendor: Microsoft
status: ga
tags: [product, m365, viva, analytics, copilot]
url: https://learn.microsoft.com/en-us/viva/insights/
---

# Viva Insights

> Productivity, wellbeing, and work-pattern analytics with three distinct audiences — **personal** (free in every M365 subscription), **manager/leader** (paid, via [[Microsoft Viva Suite]] or standalone), and **organizational** (the former "Workplace Analytics" tier). Home of the **Microsoft Copilot Dashboard** — the canonical measurement surface for M365 Copilot adoption, productivity impact, and agent usage. Copilot Dashboard base access is **free** for any M365/O365 business or enterprise tenant with active Exchange Online; **enhanced features** (benchmarks, intelligent summaries, agent-related insights, scoped group-level data, delegation, survey data) unlock at a **50-license threshold** — either 50 Copilot seats or 50 Viva Insights seats. The [[Microsoft 365 Copilot]] license also **includes Viva Insights** (added via two "Workplace Analytics" service plans), so Copilot customers get the full Insights feature set automatically.

## What it is

A Microsoft 365 analytics product that turns Outlook, Teams, and other M365 telemetry into actionable insights at three levels:

**1. Personal insights (free tier).** The Viva Insights app inside Teams and Outlook surfaces individual-focused nudges — protect focus time, reduce after-hours email, suggest meeting shortening, track commitments, briefing emails before meetings. Available to any user with an M365 or O365 license with Exchange Online active. No admin setup beyond enabling the app.

**2. Manager and leader insights (paid — Viva Suite or Viva Insights standalone).** Aggregated views for managers (team collaboration patterns, after-hours work distribution, focus-time protection) and leaders (org-wide wellbeing, communication patterns, organizational network analysis). **Aggregation safeguards** — minimum group sizes (typically 10 users) to prevent individual re-identification. Leader dashboards are what Microsoft originally sold as "Workplace Analytics."

**3. Organizational analytics (advanced).** Custom queries, org-network analysis, benchmarking against similar companies, custom research templates. The deepest tier, typically used by HR analytics teams and internal consultants.

**4. The Microsoft Copilot Dashboard.** A dedicated Power BI–style dashboard (surfaced inside Viva Insights) for measuring Copilot adoption across the tenant — assigned seats, active users, feature usage breakdown (Chat vs. Teams summarization vs. Outlook summarization vs. Word drafting), hours of reported productivity impact, ROI narratives. Microsoft's official product for Copilot success measurement.

## Part of

- ⬆ Suite: [[Microsoft Viva Suite]] (bundle) — full Viva Insights features included
- 📦 Also included in: [[Microsoft 365 Copilot]] (Microsoft added Viva Insights via two "Workplace Analytics" service plans — Copilot customers automatically get paid Viva Insights without buying it separately)
- 🎫 Available standalone as **Viva Insights** / **Viva Insights Premium** — ~$4 USD/user/month list price
- 📦 Personal insights (the free tier) ship inside any [[Microsoft 365]] or Office 365 business/enterprise SKU with Exchange Online — no separate purchase required

## Included in licenses

<!-- Populated by enrich.py from reverse links. Expected targets: Microsoft Viva Suite (full features), Microsoft 365 Copilot (full features via Workplace Analytics service plans), Microsoft 365 E3/E5 (personal tier + free Copilot Dashboard base). -->

## The three-tier access model (buyer reference)

| Tier | License | Features | Copilot Dashboard |
|---|---|---|---|
| **Personal** (free) | Any [[Microsoft 365]] / O365 business/enterprise + Exchange Online | Personal focus, wellbeing nudges, briefing emails, meeting effectiveness suggestions | **Base access** — free; requires no additional SKU |
| **Manager/leader** (paid) | [[Microsoft Viva Suite]] OR Viva Insights standalone (~$4/user/mo) | Team analytics, leader dashboards, org-network analysis, Workplace Analytics templates | **Enhanced** features once tenant has ≥50 Viva Insights licenses |
| **Copilot customer** (bundled) | [[Microsoft 365 Copilot]] (~$30/user/mo) | Full Viva Insights feature set + Copilot-specific measurement surfaces | **Enhanced** features once tenant has ≥50 Copilot licenses |
| **Organizational** (advanced) | Viva Suite + configured admin role | Custom queries, external benchmarks, ONA at org scale | Full admin surface |

**The 50-license threshold** is the single most important licensing rule to remember — it's what separates basic Copilot Dashboard (everyone gets it) from the enhanced version that actually answers the question "is Copilot paying for itself?"

## The Microsoft Copilot Dashboard

Lives inside Viva Insights but licensing is **independent of a Viva Insights paid seat**. Three tiers of access:

- **Base (free)** — any M365/O365 business or enterprise tenant with active Exchange Online gets the dashboard. Shows aggregate Copilot adoption data (assigned, active, basic feature usage). **No Viva Insights purchase required**, **no Copilot purchase required**.
- **Enhanced (50-license threshold)** — agent-related insights, external benchmarks, intelligent written summaries of dashboard findings, scoped group-level data (slice by department / office), delegation support, survey data integration. Unlocked automatically once a tenant has **50+ Copilot licenses** assigned **or** **50+ Viva Insights licenses** assigned.
- **Advanced (Copilot-licensed users only)** — some features restricted to users who themselves have a Copilot license assigned (individual-level granularity, user-perspective views).

**Why this matters:** a customer piloting Copilot with 20 seats gets the free base dashboard but not benchmarks or scoped slicing — two of the most useful features for pilot-to-production business-case building. Common VAR conversation: *"Your pilot needs to scale to 50 Copilot seats to unlock the measurement tools that justify scaling Copilot to 500 seats."*

## Integrates with

- [[Microsoft Outlook]] — meeting insights, briefing emails, focus-time booking
- [[Microsoft Teams]] — the Viva Insights Teams app is the primary personal-tier surface; manager/leader dashboards also available in Teams
- [[Microsoft 365 Copilot]] — Copilot Dashboard is the measurement surface; Copilot seats automatically include Viva Insights features
- [[Viva Glint]] — survey data flows into Viva Insights leader dashboards as wellbeing / engagement signal
- Power BI — leader/organizational dashboards render in an embedded Power BI surface; custom query exports as PBIX

## Talking points (VAR lens)

- **Viva Insights is the "where Copilot ROI gets measured" product.** Every Copilot deal sooner or later hits the "is this paying for itself?" question. The answer lives in the Copilot Dashboard. If a customer is buying Copilot, Viva Insights is already included in their Copilot license — **make sure they turn it on.** The single biggest Copilot-adoption failure mode is a customer who bought seats, never enabled measurement, and now can't renew because they can't prove impact.
- **The 50-license threshold is a real conversation driver.** A 20-seat Copilot pilot sees base dashboard only — no benchmarks, no agent insights, no group-level slicing. Frame for the customer: *"Scale to 50 seats to unlock the measurement tools that will justify scaling beyond 50."* It's a legitimate argument to move from exec-only pilot to broader rollout.
- **Personal tier is in every M365 SKU — most customers have never turned it on.** Personal Viva Insights (focus time, briefing emails, wellbeing nudges) ships free in every E3/E5/Business Standard/Premium. A surprising number of customers paid for E3/E5 for years and never enabled the Viva Insights Teams app. Easy win in a "what are we leaving on the table" conversation.
- **Copilot Dashboard base access is license-threshold-free — push this hard with Copilot-evaluating customers.** Customers evaluating M365 Copilot often ask "how would we measure it?" — the free base dashboard is available *before* they buy a single Copilot seat. They can see historical baselines (meeting patterns, email volume, focus-time distribution) that will be the "before" picture for their Copilot ROI story.
- **Standalone Viva Insights is a rare quote — Copilot eats it.** Pre-Copilot, Viva Insights standalone (~$4/user/mo) was a common mid-tier add-on. Post-Copilot, it's been largely absorbed: customers buying Copilot get Viva Insights included, customers not buying Copilot usually don't prioritize standalone Insights. It still exists as a SKU for Copilot-skeptical-but-wellbeing-curious customers, but it's not a volume line.
- **Leader/organizational features hit HR and analytics teams, not IT.** The buyer for the advanced tiers isn't the Microsoft admin — it's the HR analytics lead, the Chief People Officer, or the internal consulting/ops team running organizational network analysis. These are different conversations with different evaluation criteria. Wellbeing pilots often land with HR; IT's role is configuration and data-governance setup.
- **Data-governance and privacy questions come up fast — have answers ready.** Aggregation thresholds (minimum 10 users per group in most views), admin role segmentation, opt-out mechanics, works-council / GDPR data protection: these all come up when rolling out leader/organizational tiers. Have a concrete privacy-safeguards sheet ready for the first customer meeting, not the third.

## External links

- [Viva Insights documentation](https://learn.microsoft.com/en-us/viva/insights/)
- [Microsoft Copilot Dashboard overview](https://learn.microsoft.com/en-us/viva/insights/org-team-insights/copilot-dashboard)
- [Viva Insights licensing FAQ](https://learn.microsoft.com/en-us/viva/insights/personal/overview/licenses)
- [Viva Suite and standalone pricing](https://www.microsoft.com/en-us/microsoft-viva/pricing)
