---
type: product
suite: M365
category: employee-experience
pillars: [Office-365]
deployment-model: [cloud]
status: ga
in-skus: [M365-E3, Viva-Suite]
aliases: [Viva, Microsoft Viva, Microsoft Viva platform]
part-of:
  - "[[Microsoft 365]]"
included-in:
  - "[[Microsoft Viva Suite]]"
related:
  - "[[Viva Connections]]"
  - "[[Viva Engage]]"
  - "[[Viva Insights]]"
  - "[[Viva Learning]]"
  - "[[Viva Glint]]"
  - "[[Viva Pulse]]"
  - "[[Viva Goals]]"
  - "[[Viva Topics]]"
  - "[[Microsoft 365 Copilot]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft Teams]]"
  - "[[SharePoint Online]]"
tags: [product, m365, viva, umbrella, employee-experience]
url: https://learn.microsoft.com/en-us/viva/microsoft-viva-overview
---

# Microsoft Viva

> **Microsoft's employee-experience portfolio.** Not a single product — an umbrella covering ~7 modules across three functional groupings: **Communications & Communities** ([[Viva Connections]] intranet, [[Viva Engage]] enterprise social), **Workplace Analytics & Feedback** ([[Viva Insights]] analytics + Copilot Dashboard, [[Viva Glint]] HR-led engagement surveys, [[Viva Pulse]] manager-led pulse surveys), and **Learning** ([[Viva Learning]]). Most modules ship a free or limited tier with any commercial M365/O365 SKU and a paid premium tier through the [[Microsoft Viva Suite|Viva Suite license]] ($12 /user/month) or as $2–$4 standalone module SKUs. **[[Viva Goals]] retired December 31, 2025**; **[[Viva Topics]] retired February 22, 2025** (capabilities absorbed into [[Microsoft 365 Copilot]] grounding).

## What it is

Microsoft Viva is the employee-experience platform Microsoft launched in February 2021 by re-platforming and re-branding several existing products onto a unified employee-experience surface (mostly inside [[Microsoft Teams]]):

- **[[Viva Insights]]** absorbed **MyAnalytics** (personal productivity nudges) and **Workplace Analytics** (manager/leader analytics), and is now also the home of the **Microsoft Copilot Dashboard**.
- **[[Viva Engage]]** is the rebrand of **Yammer** (2022) — the enterprise social network is now the Engage app inside Teams.
- **[[Viva Glint]]** absorbed the standalone **Glint** product LinkedIn acquired in 2018 — Microsoft inherited it via LinkedIn and re-branded it under Viva in 2022.
- **[[Viva Connections]]** turns a [[SharePoint Online]] home site into a personalized intranet experience surfaced inside Teams.
- **[[Viva Learning]]** aggregates LinkedIn Learning, Microsoft Learn, and third-party LMS content into a single learning hub in Teams.
- **[[Viva Pulse]]** added manager-led short-form pulse surveys as a distinct product from the HR-led Glint platform.

When a customer says "we need Viva," the first job is to figure out **which module** they actually mean — the buyer, the price, the deployment depth, and the value-realization timeline differ dramatically across the portfolio. The umbrella name masks these differences.

### The Viva functional groupings

Microsoft has shuffled the marketing taxonomy several times (the original "Connection / Insight / Purpose / Growth" four-pillar framing has effectively been retired alongside Viva Goals). The most stable grouping today maps to how the modules are licensed and sold in the [Product Terms](https://www.microsoft.com/licensing/docs/products/) (April 2026):

**1. Communications & Communities** — keep employees connected, informed, and able to participate in company conversation. Modules: [[Viva Connections]] (intranet / home site), [[Viva Engage]] (enterprise social, formerly Yammer). The premium tier of these is sold standalone as the **Viva Employee Communications and Communities** SKU (~$2 /user/month) — the "Viva Engage Premium" feature set (leadership corner, advanced analytics, campaigns) is what this SKU unlocks.

**2. Workplace Analytics & Feedback** — measure how the organization works and how employees feel. Modules: [[Viva Insights]] (behavioral telemetry + Copilot Dashboard), [[Viva Glint]] (HR-led enterprise engagement surveys), [[Viva Pulse]] (manager-led tactical pulse surveys). The premium tier of Insights is sold standalone as the **Viva Workplace Analytics and Employee Feedback** SKU (~$4 /user/month); Glint and Pulse are sold under their own SKUs.

**3. Learning** — formal and informal upskilling delivered inside Teams. Modules: [[Viva Learning]]. Standalone SKU at ~$4 /user/month.

> **Vocabulary note:** when reading Microsoft Product Terms, "Microsoft Viva (User SL)" is the **Suite** itself (the $12 bundle), not a single module. The individual module SKUs are named with their functional group ("Employee Communications and Communities," "Workplace Analytics and Employee Feedback," "Insights," "Learning," "Pulse," "Glint") — the marketing names ("Viva Engage Premium," "Viva Insights Premium") aren't always the contractual SKU names.

## Portfolio

| Functional grouping | Module | Primary capability | Free / bundled tier | Premium licensing anchor |
|---|---|---|---|---|
| **Communications & Communities** | [[Viva Connections]] | Personalized intranet inside Teams (SharePoint home site, dashboards, news feed) | Available with any M365 SKU that includes [[SharePoint Online]] | [[Microsoft Viva Suite]] (no per-feature premium SKU sold separately at retail) |
| | [[Viva Engage]] | Enterprise social network (Yammer rebrand) — communities, Storyline, leadership corner | Engage core (Communities, basic posts) ships in most M365/O365 SKUs | [[Microsoft Viva Suite]] **or** Viva Employee Communications and Communities standalone (~$2 /user/month) for leadership corner, advanced analytics, campaigns |
| **Workplace Analytics & Feedback** | [[Viva Insights]] | Personal productivity nudges + manager/leader analytics + **Microsoft Copilot Dashboard** | Personal tier free in any M365/O365 with Exchange Online; Copilot Dashboard base access free | [[Microsoft Viva Suite]] **or** Viva Workplace Analytics and Employee Feedback standalone (~$4 /user/month). **Also bundled in [[Microsoft 365 Copilot]]** via two Workplace Analytics service plans |
| | [[Viva Glint]] | Enterprise employee-engagement surveys (HR-led, scientifically validated) | ❌ No free tier — always paid | [[Microsoft Viva Suite]] **or** Viva Glint standalone (~$2 /user/month list) |
| | [[Viva Pulse]] | Manager-led lightweight pulse surveys (research-backed templates) | ❌ No free tier | [[Microsoft Viva Suite]] **or** Viva Pulse standalone (~$2 /user/month) |
| **Learning** | [[Viva Learning]] | Aggregated learning hub in Teams (LinkedIn Learning + Microsoft Learn + 3rd-party LMS content) | Lite version (basic search across free Learn + tenant-uploaded SharePoint content) ships in most M365 SKUs | [[Microsoft Viva Suite]] **or** Viva Learning standalone (~$4 /user/month) for LinkedIn Learning catalog, LMS integrations, custom learning paths |

### Retired modules (do not quote)

| Module | Retirement | Replacement path |
|---|---|---|
| [[Viva Topics]] | February 22, 2025 | Knowledge surfacing absorbed into [[Microsoft 365 Copilot]] grounding and [[Microsoft Search]] |
| [[Viva Goals]] | December 31, 2025 | No direct Microsoft replacement — third-party OKR (Lattice, Quantive, WorkBoard) or lightweight tracking via [[Microsoft Lists]] / [[Microsoft Planner]]. Microsoft removed Viva Goals from the April 13, 2026 Product Terms Availability tables. |

## Cost model

Viva is **not one SKU** — pricing depends on which module(s) the customer needs. Four licensing paths:

**1. [[Microsoft Viva Suite|Viva Suite]] bundle ($12 /user/month).** Premium tier of every current Viva module (Connections + Engage premium + Insights premium + Learning premium + Glint + Pulse + Amplify). Requires a base M365/O365 SKU (any Business Basic+ / F1+ / E1+ qualifies). Sold as "Microsoft Viva (User SL)" in Product Terms.

**2. Individual module standalone SKUs.** For customers who want one or two modules, not the full bundle. List prices (verified 2026-04-26):
- Viva Insights premium (Workplace Analytics and Employee Feedback): ~$4 /user/month
- Viva Learning premium: ~$4 /user/month
- Viva Engage premium (Communications and Communities): ~$2 /user/month
- Viva Glint: ~$2 /user/month list
- Viva Pulse: ~$2 /user/month
- ❌ Viva Connections — no separate premium SKU (Connections premium features come only via the Suite bundle)
- ❌ Viva Amplify — no public list price (preview / Suite-only at the time of this note)

**3. Free / bundled tier in base M365/O365 SKUs.** Per Product Terms Availability section, every commercial M365 / O365 SKU (Business Basic / Business Standard / Business Premium / F1 / F3 / E3 / E5 + Office 365 F3 / E1 / E3 / E5) includes:
- Viva Connections (rides on SharePoint Online)
- Viva Engage core (Communities, basic posts — no leadership corner / campaigns)
- Personal Viva Insights (the free tier — focus time, briefing emails, wellbeing nudges; requires Exchange Online)
- Viva Learning lite (basic search across free Microsoft Learn + tenant SharePoint content)

**4. [[Microsoft 365 Copilot]] (~$30 /user/month) bundles paid Viva Insights.** The Copilot license adds two "Workplace Analytics" service plans that unlock the full Viva Insights feature set — Copilot customers get paid Insights without buying the Suite or Insights standalone. **No other Viva module is included** in the Copilot license — Engage premium, Learning premium, Glint, and Pulse all still require Suite or standalone purchase.

### Suite-vs-standalone decision math

The Suite is **$12/user/month** total. Standalone module costs add up:
- Insights ($4) + Learning ($4) + Glint ($2) + Engage premium ($2) = **$12** — exactly the Suite price
- Add Pulse: standalone path becomes **$14** — Suite cheaper
- Drop one module from the four-module path: standalone becomes **$10** — standalone cheaper

**Rule of thumb:** if the customer wants **3+ paid Viva modules**, the Suite is cheaper than standalone (or equal at exactly four). If they want **1–2 modules**, standalone is cheaper. **Pulse has no separate retail standalone path at most channels** — the practical way to get Pulse is via the Suite, which pulls more customers to the Suite once Pulse enters scope.

### Microsoft 365 Copilot vs Viva Suite positioning

This is the most-asked Viva quoting question for 2026. The two products **overlap on Viva Insights** but otherwise serve different purposes:

- **Copilot includes paid Viva Insights** (via two "Workplace Analytics" service plans the Copilot SKU adds) — Copilot customers do **not** need to also buy Viva Suite or Viva Insights standalone to get manager/leader analytics or the full Copilot Dashboard feature set.
- **Copilot does NOT include any other Viva module.** A Copilot customer who also wants Engage premium, Learning premium, Glint, or Pulse must still buy the Suite or those standalone SKUs.
- **Customer who wants only Insights + Copilot:** buy Copilot ($30) — Insights is included. Don't add the Suite ($12 incremental) just for Insights.
- **Customer who wants Copilot + 3+ Viva modules:** Copilot ($30) + Viva Suite ($12) = $42/user/month. The Suite still pays for itself for the non-Insights modules; the Insights piece is a duplicate entitlement (no refund or discount for the overlap).
- **Customer who wants Glint or Pulse without Copilot:** Suite ($12) is the cleanest path — Glint standalone and Pulse standalone are both narrow SKUs and the Suite math kicks in if any third module is in scope.

## Where it surfaces

- **[[Microsoft Teams]]** — the primary surface for almost every Viva module: Connections home dashboard, Engage social, Insights personal/manager apps, Learning hub, Pulse for managers, Glint survey delivery
- **Microsoft Viva web app** — `viva.microsoft.com` for some modules; admin and analytics tasks for Insights / Glint
- **[[Microsoft Outlook]]** — Viva Insights personal-tier nudges, briefing emails, focus-time booking; Glint survey invitations
- **[[SharePoint Online]]** — home-site is the Connections backbone; Learning content and Engage Stories surface in SharePoint
- **[[Microsoft 365 Admin Center]]** — license assignment, service health for Viva modules
- **Power BI** — leader/organizational Insights dashboards render in embedded Power BI; Glint reporting exports to PBIX

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Viva** (this note) | Umbrella for ~7 employee-experience modules | "Viva Suite" license SKU | The umbrella is the **product family**; the Suite is the **$12 license bundle** that unlocks premium tier of every module |
| [[Microsoft Viva Suite]] (license) | $12 /user/month bundle license SKU | Microsoft Viva (the umbrella) | Buying the Suite gives a customer "all of Viva premium," but Viva itself is broader (free tiers ship in every M365 SKU without the Suite) |
| [[Viva Insights]] | Behavioral analytics + Copilot Dashboard | [[Microsoft 365 Copilot]] | Copilot is a generative-AI assistant; Insights is the **measurement surface** for whether Copilot is paying off. Copilot bundles Insights but Insights is also sold standalone and via Suite |
| [[Viva Glint]] | HR-led enterprise engagement surveys | [[Viva Pulse]] | Glint = annual / lifecycle / always-on, scientifically validated, **HR-owned**. Pulse = weekly / tactical / manager-led, **manager-owned**. Customers commonly buy both |
| [[Viva Engage]] | Enterprise social network (Yammer rebrand) | [[Microsoft Teams]] channels | Engage is **company-wide community / leadership amplification**; Teams channels are **team-scoped collaboration**. The most common confusion for IT teams shutting Yammer down — the answer is "it didn't go away, it became Engage in Teams" |
| [[Viva Learning]] | Aggregated learning hub in Teams | [[LinkedIn Learning]] | LinkedIn Learning is a **content library** (the videos themselves); Viva Learning is the **aggregation layer** that surfaces LinkedIn Learning + Microsoft Learn + 3rd-party LMS content inside Teams. They're complementary purchases |
| [[Viva Connections]] | Personalized intranet inside Teams | [[SharePoint Online]] home site | Connections **rides on** a SharePoint home site; the Connections experience is the Teams-app surface for that home site, with personalized cards and dashboards. SharePoint is the substrate; Connections is the experience |
| [[Viva Goals]] | OKR management module | Microsoft Viva (the current umbrella) | **Retired December 31, 2025.** Don't quote. Customers who built workflows on Goals must migrate to a third-party OKR product or lightweight tracking |
| [[Viva Topics]] | Knowledge / topic-card surfacing | [[Microsoft 365 Copilot]] | **Retired February 22, 2025.** Capabilities absorbed into Copilot grounding and Microsoft Search. Don't quote |

**Rule of thumb:** "Viva" without a module name is ambiguous — always ask which job (communications, surveys, analytics, learning) before pricing. The Suite is the right answer when 3+ modules are in scope; for 1–2 modules, standalone is cheaper unless Pulse is one of them.

## VAR positioning

- **Viva is famously underused.** Most customers paid for E5 (or bought the Suite as an attach) and never enabled the modules. **Always quote with an adoption-services attachment** (Microsoft FastTrack, partner enablement, exec sponsorship plan). Without enablement, Viva is shelfware — and the customer notices at renewal time.
- **The leading question on every Viva quote: "which module?"** "We need Viva" means wildly different things — HR wants Glint, the comms team wants Connections + Engage, the Copilot lead wants Insights for adoption measurement, the L&D team wants Learning. The umbrella name masks these. Slow down and identify the concrete job before pricing.
- **Two recent retirements to surface proactively.** Viva Topics (February 22, 2025 — capabilities into Copilot) and Viva Goals (December 31, 2025 — no direct replacement). Customers expecting either capability in a fresh Viva Suite quote will be surprised at provisioning. Mention both upfront on Viva Suite renewals.
- **Suite-vs-Copilot is the most-confused 2026 quoting question.** Copilot bundles Viva Insights premium but **nothing else**. A customer who wants Insights + Copilot should buy Copilot only. A customer who wants Copilot + Glint + Engage premium needs Copilot + Suite (the Insights piece overlaps but there's no discount for the duplication).
- **No Viva module is included in M365 E3 / E5 / E7 beyond the free tier.** A frequent VAR misquote: claiming the Suite is part of E5. It's not. E3 / E5 customers get Connections, Engage core, personal Viva Insights, and Learning lite — nothing in the premium / paid tier. The Suite is always an additional purchase. Per Product Terms (April 2026), only [[Microsoft 365 Copilot]] (separately) bundles a paid Viva module.
- **Glint requires a professional-services engagement.** Survey design, question selection, manager enablement, launch — typically a 2-3 month engagement separate from the Microsoft license. Don't quote Glint as "turn it on and go." Microsoft has separately licensed **Viva Glint Professional Services** (e.g., 1,000-license minimum for People Science Essentials; 40,000-license minimum for Customer Success Platinum) for this scope of work.
- **Pulse-vs-Glint is the most-asked product question.** Pulse is the **manager's** tool — short, tactical, weekly. Glint is the **HR department's** tool — long, strategic, enterprise-wide, scientifically validated. They don't substitute; customers who care about employee feedback usually buy both.
- **Engage premium ≠ a separate "Viva Engage Premium" SKU at retail.** The premium feature set (leadership corner, advanced analytics, campaigns) is sold under the **Viva Employee Communications and Communities** SKU in Product Terms (~$2 /user/month) or via the Suite bundle. Don't quote a "Viva Engage Premium" SKU by name — Microsoft sellers will look for the Communications and Communities SKU instead.
- **Competitive landscape — by module, not the umbrella:**
  - **Engagement surveys (Glint):** Qualtrics EmployeeXM, Workday Peakon, Culture Amp, Gallup Q12, SurveyMonkey Enterprise. Glint wins on price + bundled-into-Suite math; loses on best-of-breed reporting depth and HR-team familiarity vs Qualtrics.
  - **Pulse surveys (Pulse):** Officevibe, Lattice, 15Five, Culture Amp lite. Pulse wins on Teams-native delivery + Suite bundling; loses on manager-coaching depth and standalone SaaS UX maturity.
  - **Intranet (Connections):** SharePoint home site customizations directly, Simpplr, Staffbase, Unily, LumApps, Workvivo (now Zoom), Akumina. Connections wins on Teams-native + zero-incremental-cost-with-SharePoint; loses on intranet-CMS depth (page authoring, persona targeting) vs pure-play vendors.
  - **Enterprise social (Engage):** Workplace from Meta (shutdown August 2025 → Workvivo), Workvivo, Slack, Mattermost. Workplace's shutdown made Engage the default Microsoft-shop answer in 2025. Engage wins on Teams integration; loses on consumer-grade UX vs Slack Connect.
  - **Learning (Learning):** Cornerstone OnDemand, Workday Learning, SAP SuccessFactors LMS, Docebo, 360Learning, LinkedIn Learning standalone. Viva Learning is an **aggregation layer**, not a full LMS — wins as a content-discovery surface; loses against full LMS systems for compliance training tracking, certification management, and instructor-led-training scheduling.
  - **Workplace analytics / Copilot ROI (Insights):** Microsoft has the wedge here — no third-party tool ingests the same M365 telemetry depth (mailbox, calendar, Teams) under Microsoft's enterprise data-handling terms. Closest analogues: ActivTrak (more endpoint-monitoring than analytics), Microsoft Workplace Analytics' pre-Viva-rebrand ecosystem of partners.
- **Buyer-persona heuristic — which module to lead with by audience:**
  - **HR / People Operations / CHRO** — lead with **Glint** (engagement surveys); Pulse and Learning attach naturally
  - **Comms / Internal Communications team** — lead with **Connections** + **Engage** (intranet + leadership amplification)
  - **L&D / Talent Development** — lead with **Learning** (LinkedIn Learning integration is the wedge)
  - **Manager population (line managers)** — lead with **Pulse** (manager-owned tactical surveys); the Suite if their org also wants Glint
  - **IT / M365 admin (Copilot rollout owner)** — lead with **Insights** + Copilot Dashboard for adoption measurement; this conversation often surfaces Copilot ROI more clearly than the Copilot product itself
  - **Executive sponsor / C-suite** — lead with the **Insights leader dashboards** (org-network analysis, wellbeing trends) + Glint executive scorecards
- **Adoption-services attach is the deal-maker.** Of the deals where Viva delivers measurable value at renewal, almost all involve a partner-led enablement engagement at quote time. Position Viva Suite as a license + services bundle by default.

## Related

**Viva modules**
- [[Viva Connections]] — personalized intranet (Teams + SharePoint home site)
- [[Viva Engage]] — enterprise social network (Yammer rebrand)
- [[Viva Insights]] — workplace analytics + Microsoft Copilot Dashboard
- [[Viva Learning]] — Teams-based learning hub
- [[Viva Glint]] — HR-led engagement surveys (LinkedIn Glint heritage)
- [[Viva Pulse]] — manager-led pulse surveys
- [[Viva Goals]] — **retired December 31, 2025**, no direct Microsoft replacement
- [[Viva Topics]] — **retired February 22, 2025**, capabilities absorbed into [[Microsoft 365 Copilot]] grounding

**Licensing and neighboring products**
- [[Microsoft 365 Copilot]] — bundles paid Viva Insights via Workplace Analytics service plans (no other Viva module included)
- [[Microsoft 365 E5]] — base SKU; includes free tiers of Viva modules but **not** the Suite
- [[Microsoft Teams]] — primary surface for nearly every Viva module
- [[SharePoint Online]] — home-site substrate for Viva Connections

> The **[[Microsoft Viva Suite]] license SKU** (the $12 /user/month bundle that unlocks premium tier of every module) is captured via the `included-in:` frontmatter field above, not in this list — the umbrella product and the bundle license share the same name in the vault.

## External links

- [Microsoft Viva platform overview](https://learn.microsoft.com/en-us/viva/microsoft-viva-overview)
- [Viva licensing FAQ (Microsoft Learn)](https://learn.microsoft.com/en-us/viva/microsoft-viva-licensing-faq)
- [Microsoft Viva pricing](https://www.microsoft.com/en-us/microsoft-viva/pricing)
- [Microsoft Viva product page](https://www.microsoft.com/en-us/microsoft-viva)
