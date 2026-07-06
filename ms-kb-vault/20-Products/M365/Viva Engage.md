---
type: product
suite: M365
category: employee-experience
pillars: [Office-365]
deployment-model: [cloud]
status: ga
in-skus: [M365-F1, Viva-Suite]
aliases: [Yammer, Viva Engage, Microsoft Viva Engage]
part-of:
  - "[[Microsoft Viva Suite]]"
  - "[[Microsoft 365]]"
related:
  - "[[Viva Connections]]"
  - "[[Microsoft Teams]]"
  - "[[Microsoft Outlook]]"
  - "[[Microsoft 365 Copilot]]"
  - "[[SharePoint Online]]"
  - "[[Viva Insights]]"
  - "[[Microsoft Viva Suite]]"
  - "[[Microsoft 365 E5]]"
tags: [product, m365, viva, engage, social, communities]
url: https://learn.microsoft.com/en-us/viva/engage/
---

# Viva Engage

> **Microsoft's enterprise social network — the rebrand of [[Yammer]] (renamed July 2023).** The Communications & Communities pillar of [[Microsoft Viva Suite|Viva]]. **Core experience ships in nearly every commercial M365/O365 SKU** (Business Basic+ / F1+ / E1+) — Communities, Storyline, basic conversations, leader/employee posts. **Premium feature set** (Leadership Corner, Campaigns, advanced analytics, answers in Viva, knowledge sharing) unlocks via the [[Microsoft Viva Suite]] bundle ($12 /user/month) or the standalone **Viva Employee Communications and Communities** SKU (~$2 /user/month). Surfaces primarily as the Engage app inside [[Microsoft Teams]], with a web client at `engage.cloud.microsoft` and dedicated iOS/Android apps.

## What it is

Engage is Microsoft's enterprise social platform — **company-wide community conversation, leadership amplification, and knowledge sharing** — distinct from Teams channels (team-scoped collaboration). The most useful mental model: **Engage is for "everyone-in-the-company" conversation; Teams channels are for "my team" conversation.** Customers commonly run both side by side.

The product carries a long lineage. Yammer was launched in 2008, acquired by Microsoft in 2012, and ran as a standalone SaaS for a decade. In **2021** Microsoft introduced the Viva platform, and **on July 11, 2023 Microsoft renamed Yammer to Viva Engage** — the same product with new branding, surfaced as the Engage app inside Teams. Customers still see Yammer terminology in older documentation, admin URLs (`yammer.com` redirects), and PowerShell cmdlets, but the product is now Viva Engage.

### Yammer-to-Engage rebrand timeline

- **2008** — Yammer launched as a standalone enterprise social network
- **2012** — Microsoft acquired Yammer for ~$1.2B
- **2017** — "Yammer Connected Groups" / Microsoft 365 Groups integration shipped; Yammer became M365-integrated rather than a separate identity silo
- **February 2021** — Microsoft Viva platform launched at Ignite; Yammer slated to become "Viva Engage"
- **July 2022** — Viva Engage app announced as the Yammer experience inside Teams
- **July 11, 2023** — Yammer formally renamed to **Viva Engage**; admin URLs, branding, and product naming switched. Yammer.com still resolves but redirects
- **2024–2025** — Storyline becomes generally available; Leadership Corner and Campaigns added as premium features unlocked by Viva Suite / Communications and Communities SKU

## Core features (free tier — ships in most M365/O365 SKUs)

- **Communities** — public, private, and external communities for organization-wide conversation, formerly known as Yammer Groups
- **Conversations** — threaded posts, polls, Q&A, announcements; reactions, mentions, attachments
- **Storyline** — personal feed for every user, similar to a LinkedIn newsfeed inside the company. Each user has a Storyline page where they post short-form updates that flow to followers' Engage feed. Microsoft's deliberate move toward consumer-grade social patterns inside the enterprise.
- **Storyline Stream** — the aggregated feed of Storyline posts from people the user follows + community activity. The default landing experience inside Engage.
- **Network-wide and community announcements** — push notifications, "important" tagging
- **External communities** — invited externals (partners, vendors, customers) participate **without requiring a User SL** per Product Terms — a deliberate design choice for cross-org engagement
- **Engage in Teams** — the Engage app inside Teams is the primary surface; Engage also has a dedicated web client at `engage.cloud.microsoft` and iOS/Android apps

## Premium features (via Viva Suite or Communications and Communities standalone)

> **Naming clarification:** the marketing label "Viva Engage Premium" gets used loosely, but in [Microsoft Product Terms](https://www.microsoft.com/licensing/docs/products/) the contractual SKU is **"Microsoft Viva Employee Communications and Communities (User SL)"** — that's what unlocks the premium feature set when sold standalone. The same features unlock via the [[Microsoft Viva Suite]] bundle. Don't quote a "Viva Engage Premium" SKU by name; Microsoft sellers will look for "Communications and Communities."

- **Leadership Corner** — dedicated executive-amplification surface. Leaders post directly to a curated audience, run AMAs, host Q&A sessions, and gauge sentiment via reactions and follow-up surveys. Designed to make CEO/exec posts more visible and trackable than ordinary Storyline posts.
- **Campaigns** — multi-post coordinated initiatives (DEI initiatives, return-to-office rollouts, all-hands prep) with hashtag tracking, audience analytics, and engagement reports
- **Advanced analytics** — reach, sentiment, top-performing posts, audience insights for executive communications and community managers; export to Power BI / CSV
- **Answers in Viva** — community-generated Q&A surfaced as searchable knowledge across the tenant; integrates with [[Microsoft 365 Copilot]] grounding
- **Audio + video posts** — record and post short-form video / audio (Engage Stories) with auto-captioning
- **AMA event hosting** — structured Ask-Me-Anything events with moderation tooling
- **Premium administrative controls** — eligibility audiences, audience targeting on leadership posts, content moderation workflows

## Engage vs Teams channels

The single most-asked customer-confusion question: *"why do we need Engage if we have Teams?"* Two-line answer:

- **Teams channels are scoped to a team** (your project, your department, your group). Daily-work collaboration, file sharing, meetings, focused threaded conversation. Membership is curated.
- **Engage is scoped to the whole organization or to broad communities of interest.** Company-wide conversation, leadership posts, employee resource groups (ERGs), inter-department knowledge sharing, special-interest communities (Engage's "running club" use case is real and common). Membership is open or self-service.

| | Teams channels | Viva Engage |
|---|---|---|
| **Scope** | Team-scoped collaboration | Organization-wide / community-wide conversation |
| **Membership** | Curated by team owner | Open / self-service / discovery-driven |
| **Cadence** | Daily working conversation | Periodic announcements, leadership posts, community discussion |
| **Persistence** | Persistent for project duration; archived when project ends | Persistent across reorgs and team changes |
| **Audience size** | 10–500 typical | Whole-company, often 10,000+ |
| **Best for** | "How does my team get work done?" | "What's happening across the company?" "Who else cares about X?" |
| **Replaces** | Slack-style team channels, email distribution lists | Yammer (rebrand), all-hands email, intranet comments, employee-resource-group forums |

The right answer is almost always **both** — they complement, they don't substitute. The customer that "killed Yammer" usually ended up with leadership-broadcast emails clogging Outlook and no organic cross-team conversation surface.

## Integrates with

- [[Viva Connections]] — Engage feed surfaces in the Connections home site dashboard; the most common pairing for "modern intranet" deployments
- [[Microsoft Teams]] — Engage app pinned in Teams is the primary surface; Storyline notifications appear in Teams activity feed
- [[Microsoft Outlook]] — community digests, leadership announcements, and Storyline posts can deliver via email for low-engagement users
- [[Microsoft 365 Copilot]] — Answers in Viva content + Engage knowledge surfaces are grounding sources for Copilot tenant search
- [[SharePoint Online]] — Engage posts can attach SharePoint documents; communities can be associated with M365 Groups (which provision SharePoint sites)
- [[Viva Insights]] — community-level engagement metrics flow into leader dashboards
- External users — invited externals participate without requiring a User SL (per Product Terms)

## Cost model

Two paths:

**Free tier — included in nearly every commercial M365/O365 SKU.** Per [Product Terms](https://www.microsoft.com/licensing/docs/products/) (April 2026), Viva Engage core is available with: M365 Business Basic / Business Standard / Business Premium / F1 / F3 / E3 / E5; Office 365 F3 / E1 / E3 / E5. Customers don't pay extra for Communities, Storyline, basic conversation, external community participation. The free tier is what most customers use day to day.

**Premium tier — Viva Suite ($12 /user/month) or Communications and Communities standalone (~$2 /user/month).** Unlocks Leadership Corner, Campaigns, advanced analytics, Answers in Viva, premium admin controls, audio/video posting. List prices verified 2026-04-26 against the [Microsoft Viva pricing page](https://www.microsoft.com/en-us/microsoft-viva/pricing). The Viva Suite path is cheaper if the customer also wants 2+ other Viva modules (see [[Microsoft Viva Suite]] for Suite-vs-standalone math).

## Where it surfaces

- **[[Microsoft Teams]]** — the Engage app inside Teams (primary surface; pinned in left rail)
- **Engage web client** — `engage.cloud.microsoft`
- **iOS / Android Engage apps** — dedicated mobile clients
- **[[Viva Connections]] home site** — Engage feeds appear in Connections dashboards as a card / widget
- **[[Microsoft Outlook]]** — digest emails, leadership announcement emails, Storyline notifications
- **[[Microsoft 365 admin center]]** — license assignment; Engage admin tasks at `engage.cloud.microsoft` admin surface

## Talking points (VAR lens)

- **"We don't need Engage, we have Teams" is the most-common pushback — and it's wrong.** Teams channels handle team-scoped collaboration; Engage handles organization-wide conversation. Killing Yammer/Engage and migrating "everything to Teams" usually creates email clogging (leadership broadcasts go to Outlook), kills employee resource groups (no neutral home), and surrenders the company-wide conversation surface. Have a concrete answer ready.
- **The Yammer rebrand confused many customers — they think the product was deprecated.** Yammer was renamed to Viva Engage on July 11, 2023; the product itself wasn't deprecated. Customers who heard "Yammer is going away" sometimes mean "Yammer was renamed to Engage" but not always — clarify before scoping a migration.
- **External communities are a deliberate cross-org wedge.** Invited external users don't consume a User SL in Engage — Microsoft designed this for partner / customer / advisory-board engagement. Distinguishes Engage from Teams (where guest access has stricter licensing implications) and from most competitor enterprise social platforms.
- **Storyline + Storyline Stream is Microsoft's "consumer social inside the enterprise" play.** Personal feeds, follower mechanics, short-form posts — modeled on LinkedIn / Workplace from Meta patterns. Land the product feature with comms and HR teams as the modern alternative to "stuck-in-2012 Yammer."
- **Leadership Corner is the executive-amplification wedge.** CEO and exec posts get a dedicated, audience-targetable surface with reach analytics. Closes the gap with Workplace from Meta (whose "Leadership Communications" feature was the differentiator before Workplace's August 2025 shutdown). Lead with this for customers losing Workplace, paired with a migration story.
- **"Viva Engage Premium" isn't a contractual SKU name — sell "Communications and Communities" or Viva Suite.** Microsoft Product Terms list the standalone premium SKU as "Microsoft Viva Employee Communications and Communities (User SL)." Marketing decks use "Viva Engage Premium" loosely; quotes need the contractual name. ~$2 /user/month standalone, or bundled in Viva Suite at $12.
- **The Workplace-from-Meta shutdown (August 2025) created an Engage tailwind.** Workplace officially ended August 31, 2025; Microsoft and Workvivo (now part of Zoom) split the customer base. For Microsoft-shop customers losing Workplace, Engage + Connections is the natural landing — same patterns (Knowledge Library → Storyline, Workplace Live → Leadership Corner, Workplace Communities → Engage Communities), Teams-native delivery, no separate vendor relationship.
- **Adoption is the limiting factor.** Engage suffers the same "underused-Viva" problem as the rest of the family — customers buy it (or get it free in E5) and never enable it organization-wide. Position with an enablement-services attach: community-launch playbooks, executive-comms training, employee resource group setup. The free tier costs nothing but realizes nothing without programmatic adoption.
- **Competitive landscape:**
  - **Workplace from Meta** — shut down August 31, 2025. Engage + Connections is the Microsoft-shop migration target; Workvivo (Zoom) is the alternative for customers wanting cross-platform.
  - **Workvivo (acquired by Zoom in 2023)** — modern intranet + enterprise social; the cross-platform alternative to Engage. Wins for customers committed to Zoom; loses on Microsoft 365 integration depth.
  - **Slack (Salesforce)** — primarily team chat, not enterprise social; Slack Connect is a closer Engage analog but used differently (cross-org partnership channels, not company-wide community)
  - **Simpplr / Staffbase / Unily / LumApps** — primarily intranet vendors that include social-feed features. Compete more directly with [[Viva Connections]] than Engage, but customers evaluating "comms platform" often consider both.
  - **Mattermost** — open-source Slack alternative; competes more on team chat than enterprise social
- **HR-led use cases land easily.** Employee resource groups (ERGs), DEI campaigns, wellness initiatives, internal communities of practice — these are HR-driven, low-political-friction use cases that demonstrate Engage value without requiring exec sponsorship. Lead with one of these for customers without an internal champion.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Viva Engage** (this note) | Enterprise social network — communities, Storyline, leadership posts | Yammer (the prior name) | **Yammer was renamed to Viva Engage on July 11, 2023.** Same product, new branding |
| Engage **core** (free tier) | Communities, Storyline, basic conversation | Engage premium | Core ships in every commercial M365/O365 SKU; premium adds Leadership Corner, Campaigns, advanced analytics |
| Engage **premium** (Suite or standalone) | Leadership Corner, Campaigns, advanced analytics, Answers in Viva | "Viva Engage Premium" marketing label | The contractual SKU is **"Microsoft Viva Employee Communications and Communities"** in PT — quote that name, not "Engage Premium" |
| **Viva Engage** | Org-wide / community conversation | [[Microsoft Teams]] channels | Engage = company-wide / community scope. Teams channels = team-scoped collaboration. Customers run both |
| **Viva Engage** | Microsoft-native enterprise social | Workplace from Meta (shut down August 31, 2025) | Workplace is gone; Engage + Connections is the Microsoft-shop landing target. Workvivo is the cross-platform alternative |
| **Viva Engage Storyline** | Personal feed / follower-driven posts inside Engage | LinkedIn personal feed | Storyline runs **inside the company tenant** with company identity, not on LinkedIn. Storyline posts don't leave the tenant |
| **Viva Engage Communities** | Public / private / external community spaces | Microsoft 365 Groups | Communities are backed by M365 Groups (so they get a SharePoint site + mailbox) but the Engage experience is the public-by-default conversational surface, not the Groups admin surface |
| **Viva Engage Leadership Corner** | Premium executive-amplification surface | Storyline | Leadership Corner is **audience-targeted, analytics-tracked, premium-only**. Storyline is open, follower-driven, free-tier |

**Rule of thumb:** Engage = company-wide conversation. Teams = team conversation. Connections = the personalized intranet they both feed into. The three together are Microsoft's "modern intranet + employee experience" answer.

## Related

- [[Microsoft Viva Suite]] — license bundle that unlocks the premium tier (Leadership Corner, Campaigns, advanced analytics)
- [[Viva Connections]] — paired in nearly every "modern intranet" deployment; Engage feeds surface in Connections home site
- [[Microsoft Teams]] — primary surface for the Engage app; Engage app is pinned in Teams left rail
- [[Microsoft 365 Copilot]] — Answers in Viva content is a Copilot grounding source
- [[Microsoft Outlook]] — community digests and leadership announcements deliver via email
- [[SharePoint Online]] — communities backed by M365 Groups provision SharePoint team sites
- [[Microsoft 365 E5]] — base SKU; bundles free Engage tier (not premium)
- [[Viva Insights]] — community-level engagement metrics flow into leader dashboards

## External links

- [Viva Engage documentation](https://learn.microsoft.com/en-us/viva/engage/)
- [Viva Engage product page](https://www.microsoft.com/en-us/microsoft-viva/engage)
- [Viva Suite and Communications and Communities pricing](https://www.microsoft.com/en-us/microsoft-viva/pricing)
- [Yammer to Viva Engage rebrand announcement (Microsoft Tech Community)](https://techcommunity.microsoft.com/t5/viva-engage-blog/yammer-rebrands-to-viva-engage/ba-p/3848977)
