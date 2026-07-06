---
type: product
suite: M365
category: employee-experience
pillars: [Office-365]
deployment-model: [cloud]
status: ga
in-skus: [Viva-Suite]
aliases: [Viva Learning, Microsoft Viva Learning]
part-of:
  - "[[Microsoft Viva Suite]]"
  - "[[Microsoft 365]]"
related:
  - "[[Microsoft Teams]]"
  - "[[Microsoft Outlook]]"
  - "[[SharePoint Online]]"
  - "[[Viva Connections]]"
  - "[[Microsoft 365 Copilot]]"
  - "[[Viva Insights]]"
  - "[[Microsoft Viva Suite]]"
  - "[[Microsoft 365 E5]]"
tags: [product, m365, viva, learning, lms]
url: https://learn.microsoft.com/en-us/viva/learning/
---

# Viva Learning

> **Microsoft's learning hub inside [[Microsoft Teams]].** The Learning pillar of [[Microsoft Viva Suite|Viva]] — an **aggregation layer**, not a full LMS. Surfaces content from LinkedIn Learning, Microsoft Learn, third-party content providers (Pluralsight, Coursera, Skillsoft, edX, Udemy Business, Go1), and the customer's own SharePoint files / corporate LMS into a unified Teams app for search, assignment, and tracking. **Lite tier** (search across free Microsoft Learn + tenant-uploaded SharePoint content) ships in nearly every commercial M365/O365 SKU. **Premium tier** (LinkedIn Learning catalog access, deep LMS integrations, learning paths, manager-led recommendations, completion tracking) unlocks via the [[Microsoft Viva Suite]] bundle ($12 /user/month) or the **Viva Learning** standalone SKU (~$4 /user/month). **LinkedIn Learning content requires its own LinkedIn Learning seat license** — Viva Learning surfaces it but does not include it.

## What it is

Viva Learning is a **content-discovery and learning-experience surface inside Teams** — not a full Learning Management System (LMS). The distinction matters: Viva Learning aggregates content from many sources and provides a unified search / assignment / tracking experience, but it does NOT replicate the full back-office LMS feature set (compliance training enforcement, certification management, instructor-led-training scheduling, complex curricula). Most enterprise customers run Viva Learning **alongside** an existing LMS (Cornerstone, SuccessFactors LMS, Workday Learning, Saba) — Viva Learning is the employee-facing surface; the LMS remains the system of record for compliance and certifications.

The product replaced the older **Microsoft 365 Learning Pathways** (an open-source SharePoint-based learning template Microsoft maintained). Viva Learning generally available since 2022 (post-Yammer-style rebrand from preview).

### Aggregation, not creation

Viva Learning's value proposition is **finding and assigning content that already exists** — Microsoft did not build a content library. Three categories of content sources:

**1. Native Microsoft content (free).** Microsoft Learn (`learn.microsoft.com`) modules — Microsoft 365, Azure, Power Platform, Dynamics 365, Microsoft Security training. Surfaces directly in Viva Learning search; available in the lite tier with no incremental purchase.

**2. Tenant-owned content (free, customer-provided).** Content stored in SharePoint Online — videos, documents, training pages — auto-indexed into Viva Learning search. Customers can curate their own internal learning collections without external content licensing.

**3. Third-party paid content providers (separate license required).** The premium tier integrates with major commercial learning libraries:
- **LinkedIn Learning** — the deepest integration (single-sign-on, native search, course-completion sync). **Requires a LinkedIn Learning seat license** ($30–40 /user/month list, separately purchased) — Viva Learning does NOT include LinkedIn Learning content access.
- **Pluralsight** — technical / developer content; native integration
- **Coursera for Business** — university courses; native integration
- **Skillsoft / Skillsoft Percipio** — corporate compliance and skills content
- **edX for Business** — university partner courses
- **Udemy Business** — broad practical-skills content
- **Go1** — content aggregator (rolls up dozens of smaller libraries)
- **edcast / Cornerstone Content / OpenSesame** and ~20+ other providers via partner connectors

**4. Customer LMS / external systems integration.** Premium tier integrates with:
- **Cornerstone OnDemand** — bidirectional content + assignment
- **SAP SuccessFactors LMS** — content surfacing + assignment-tracking sync
- **Saba (Cornerstone)** — content + completion sync
- **Workday Learning** — limited integration; primarily content-surfacing
- **Docebo** — content + assignment
- **Custom LMS via API** — generic Learning Provider API for tenant-specific connectors

## Lite tier vs Full Viva Learning (lite-vs-full delta)

| | Lite (free in M365/O365 SKUs) | Full / Premium (Viva Suite or standalone) |
|---|---|---|
| Microsoft Learn content search | ✅ | ✅ |
| Tenant SharePoint content search | ✅ | ✅ |
| Browse / search interface in Teams | ✅ | ✅ |
| Bookmark courses | ✅ | ✅ |
| LinkedIn Learning content (with separate LinkedIn Learning license) | ❌ | ✅ |
| Third-party content provider integrations (Pluralsight / Coursera / Skillsoft / etc.) | ❌ | ✅ |
| LMS bidirectional integrations (Cornerstone / SuccessFactors / Saba) | ❌ | ✅ |
| **Learning paths** — multi-course curriculum sequencing | ❌ | ✅ |
| **Manager-led recommendations** — managers assign content to direct reports | ❌ | ✅ |
| **Featured content sets** — admin-curated featured collections per audience | Limited | ✅ |
| **Completion tracking + reporting** for assigned content | ❌ | ✅ |
| **Power BI reporting** on tenant-wide learning activity | ❌ | ✅ |
| **Mandatory training assignment** with deadline tracking | ❌ | ✅ |
| Microsoft Graph Learning API access | Limited | ✅ |

**Practical effect:** the lite tier is essentially a search-and-bookmark surface for Microsoft Learn; **most of the value-driving Viva Learning features require the premium tier.** Customers who hear "Viva Learning is included free" should be set straight — they have a search box, not an enterprise learning platform.

## Learning paths and assignment workflows (premium)

The premium tier turns Viva Learning into a coordinated learning-program surface, not just a content directory:

- **Learning paths** — admins or managers compile a sequence of courses (mixing LinkedIn Learning, Microsoft Learn, third-party, and SharePoint content) into a single path. Useful for new-hire onboarding, role transitions, and skills-development tracks.
- **Audience-targeted recommendations** — admins can target featured content sets to specific Entra groups (department, location, role) so users see relevant courses on their Teams home screen.
- **Manager-led recommendations** — line managers can recommend specific courses to their direct reports via the Teams Engage / Outlook flow; the recommendation includes a note and a deadline.
- **Mandatory training** — admins assign required learning to audiences with completion deadlines and escalation alerts. **Note:** Viva Learning's mandatory-training capability is lighter than a full LMS — for compliance-grade training enforcement (regulated industries, audit requirements), customers typically continue using their LMS as the system of record and use Viva Learning for discovery / promotion only.
- **Completion tracking** — for content assigned through Viva Learning, completion sync flows back to the source platform (LinkedIn Learning marks complete, third-party LMS receives completion event). For SharePoint-hosted content, Viva Learning maintains its own completion records.

## Cost model

Two paths:

**Lite tier — included in nearly every commercial M365/O365 SKU.** Per [Product Terms](https://www.microsoft.com/licensing/docs/products/) (April 2026), Viva Learning lite is available with: M365 Business Basic / Business Standard / Business Premium / F1 / F3 / E3 / E5; Office 365 F3 / E1 / E3 / E5. Lite covers Microsoft Learn + tenant SharePoint search.

**Premium tier — Viva Suite ($12 /user/month) or Viva Learning standalone (~$4 /user/month).** Unlocks LinkedIn Learning + third-party content provider integrations + LMS connectors + learning paths + manager recommendations + completion tracking + reporting. List price verified 2026-04-26 against the [Microsoft Viva pricing page](https://www.microsoft.com/en-us/microsoft-viva/pricing). Standalone is sold as "Microsoft Viva Learning (User SL)" in PT.

**Important: LinkedIn Learning is a separate purchase.** Viva Learning premium **does not include** LinkedIn Learning content access. Customers need LinkedIn Learning seat licenses (~$30–40 /user/month list, often discounted via volume) to actually consume LinkedIn Learning courses through the Viva Learning surface. Common VAR misquote: bundling Viva Suite as "the LinkedIn Learning solution" — it isn't; it's the surface, not the content.

## Where it surfaces

- **[[Microsoft Teams]]** — the Viva Learning app pinned in Teams left rail is the primary surface
- **[[Microsoft Outlook]]** — manager learning recommendations and assignment notifications deliver via email
- **[[SharePoint Online]]** — tenant-owned content surfaces in Learning when stored in SharePoint document libraries
- **[[Viva Connections]]** — Learning content can appear as featured cards on the Connections home site dashboard
- **Microsoft 365 Copilot grounding** — Viva Learning content is a tenant-search source (subject to access controls)
- **Microsoft Graph Learning API** — programmatic access for custom integrations and dashboards (premium)

## Integrates with

- [[Microsoft Teams]] — primary surface
- [[Microsoft Outlook]] — assignment and recommendation notifications
- [[SharePoint Online]] — tenant content auto-indexed
- [[Viva Connections]] — Learning featured cards on Connections home
- [[Microsoft 365 Copilot]] — Learning content as Copilot grounding source
- [[Viva Insights]] — learning activity flows into leader dashboards (premium)
- LinkedIn Learning — deepest content integration (separate license required)
- Third-party content providers (Pluralsight, Coursera, Skillsoft, edX, Udemy Business, Go1, etc.)
- Third-party LMS systems (Cornerstone, SuccessFactors LMS, Saba, Workday Learning, Docebo, custom-API)

## Talking points (VAR lens)

- **Viva Learning is an aggregation surface, not an LMS.** The most important framing on every quote. Customers evaluating "Microsoft's LMS" against Cornerstone / Workday Learning / SuccessFactors LMS need to be told: Viva Learning is the **employee-facing search and discovery surface**, not the back-office LMS. Most enterprises run both. The wedge is **Teams-native delivery + Microsoft 365 integration**, not feature-parity with full LMS systems.
- **LinkedIn Learning is a separate purchase — common misquote.** Viva Suite or Viva Learning standalone gives a customer the **integration** with LinkedIn Learning, not the **content access**. LinkedIn Learning seats (~$30–40 /user/month list) are a separate Microsoft / LinkedIn purchase. Customers who think "Viva Suite includes LinkedIn Learning" will be unhappy at provisioning. Always quote LinkedIn Learning separately if the customer wants its catalog.
- **The lite tier is essentially a search box.** Customers told "Viva Learning is included in your E5" should hear: "the lite version is included; it gives you Microsoft Learn search and tenant SharePoint search inside Teams. Everything that drives enterprise learning value — content libraries, LMS integration, learning paths, manager recommendations, completion tracking — requires the premium tier." Don't oversell what the free tier delivers.
- **Pair with LMS rather than displace.** A useful VAR positioning: "keep your existing Cornerstone / Workday / SuccessFactors LMS as the system of record for compliance training; add Viva Learning as the Teams-native discovery layer that drives engagement with that LMS content." This avoids a competitive battle Viva Learning won't win and lands in the role Microsoft actually built it to play.
- **Manager-led recommendations are the highest-engagement use case.** Of Viva Learning premium features, manager-recommended content drives the highest completion rates (managers nudge their direct reports, not generic admin announcements). Lead with this in pilot discussions with HR / L&D buyers — it's a concrete behavior change a customer can demonstrate in 30 days.
- **Microsoft Learn integration is the underrated free-tier value.** Customers paying for Microsoft technical certifications (AZ-104, AI-102, MS-700, etc.) already drive employees to `learn.microsoft.com`. The lite Viva Learning surface puts that content one click from Teams instead of a separate browser tab — small adoption win that costs nothing.
- **Customers in regulated industries shouldn't over-rely on Viva Learning's mandatory-training feature.** For compliance-grade training enforcement (FINRA / HIPAA / SOX / pharma cGMP / DoD CMMC), Viva Learning's mandatory-training tracking is lighter than what a full LMS provides (audit-grade signing, deadline-locked enforcement, escalation chains, regulatory reporting). Continue using the LMS as the system of record; use Viva Learning for discovery and promotion.
- **Competitive landscape** — Viva Learning competes in two related but different categories:
  - **Full LMS (where Viva Learning loses):** Cornerstone OnDemand, SAP SuccessFactors Learning, Workday Learning, Docebo, Saba (Cornerstone), Absorb, TalentLMS, Litmos. Viva Learning lacks instructor-led-training scheduling, full certification management, complex curricula, regulated-compliance audit trails. Wins only when the customer's learning needs are simple and Teams-native delivery matters more than LMS depth.
  - **Learning experience / aggregation platforms (where Viva Learning competes directly):** **Degreed** (the category leader in LXP), **EdCast** (acquired by Cornerstone 2022), **Learn In**, **360Learning**, **Eduflow**. These are also aggregation surfaces that pull from LinkedIn Learning + corporate LMS + customer content. Viva Learning wins on Teams-native delivery + zero-incremental-cost-with-Suite math; loses on content-curation algorithms (Degreed's skill graph is more mature) and best-of-breed UX outside of Teams.
- **The "Suite math" applies — but only barely.** Viva Learning standalone is $4 /user/month; Suite is $12 with five other modules. If a customer wants Learning + at least 2 other Viva premium modules, Suite is cheaper. Customers who want only Learning standalone are common — don't force the Suite if Insights, Glint, Pulse, Engage premium aren't in scope.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Viva Learning** (this note) | Aggregation surface for learning content inside Teams | A full LMS (Cornerstone, Workday Learning, SuccessFactors LMS) | Viva Learning is **discovery + assignment + light tracking**; full LMS adds compliance enforcement, certification management, instructor-led-training scheduling, audit-grade reporting |
| Viva Learning **lite** (free tier) | Microsoft Learn + tenant SharePoint content search | Viva Learning premium | Lite is essentially a search surface — no LinkedIn Learning, no third-party content, no learning paths, no manager recommendations, no completion tracking |
| Viva Learning **premium** (Suite or standalone) | Lite + LinkedIn Learning + 3rd-party content + LMS integrations + learning paths + recommendations + tracking | Lite tier | Premium is what makes Viva Learning an enterprise learning surface; lite is a search box |
| **Viva Learning** | Employee-facing learning discovery surface | LinkedIn Learning standalone | Viva Learning **integrates with** LinkedIn Learning but **does not include LinkedIn Learning seats** — content access requires separate LinkedIn Learning license (~$30–40 /user/month) |
| **Viva Learning** | Aggregation layer (LXP-like) | Microsoft Learn (`learn.microsoft.com`) | Microsoft Learn is the underlying free Microsoft technical-content library; Viva Learning is one of several surfaces that index Microsoft Learn (the others being learn.microsoft.com directly and Microsoft 365 Copilot grounding) |
| **Viva Learning** | Replacement for Microsoft 365 Learning Pathways | Learning Pathways (legacy) | Microsoft 365 Learning Pathways was an open-source SharePoint template Microsoft has effectively retired in favor of Viva Learning. Customers still running Learning Pathways should plan migration |

**Rule of thumb:** Viva Learning is the **Teams-native employee discovery layer** for content that lives elsewhere (LinkedIn Learning, your LMS, SharePoint, Microsoft Learn). It is not a destination LMS. Position it as a complement to the customer's existing LMS, not a replacement.

## Related

- [[Microsoft Viva Suite]] — license bundle that unlocks Viva Learning premium tier alongside other Viva modules
- [[Microsoft Teams]] — primary surface; Viva Learning app is pinned in Teams left rail
- [[Microsoft Outlook]] — assignment and recommendation notifications delivery channel
- [[SharePoint Online]] — tenant-owned content auto-indexed into Viva Learning search
- [[Viva Connections]] — Learning featured cards appear on Connections home site
- [[Microsoft 365 Copilot]] — Viva Learning content is a Copilot tenant-grounding source
- [[Viva Insights]] — learning activity flows into leader dashboards (premium)
- [[Microsoft 365 E5]] — base SKU; bundles free Viva Learning lite tier (not premium)

## External links

- [Viva Learning documentation](https://learn.microsoft.com/en-us/viva/learning/)
- [Viva Learning product page](https://www.microsoft.com/en-us/microsoft-viva/learning)
- [Viva Suite and Viva Learning pricing](https://www.microsoft.com/en-us/microsoft-viva/pricing)
- [Viva Learning third-party content providers list (Microsoft Learn)](https://learn.microsoft.com/en-us/viva/learning/providers/learning-content-sources)
