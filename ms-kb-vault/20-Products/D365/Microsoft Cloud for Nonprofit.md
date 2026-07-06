---
type: product
suite: D365
category: industry
status: ga
aliases: [Microsoft Cloud for Nonprofit, Microsoft for Nonprofits, MCfN]
part-of: [Microsoft 365, Dynamics 365, Microsoft Azure]
pillars: [Power-Platform, Dynamics-365, Azure]
deployment-model: [cloud]
related:
  - "[[Nonprofit]]"
  - "[[Microsoft Power Platform]]"
  - "[[Microsoft Dataverse]]"
  - "[[Microsoft Fabric]]"
  - "[[Microsoft Teams]]"
tags: [product, d365, industry, nonprofit]
url: https://learn.microsoft.com/en-us/industry/nonprofit/
---

# Microsoft Cloud for Nonprofit

> Industry layer for nonprofits — constituent management, fundraising, grant management, program-outcome reporting, volunteer engagement. Microsoft rebranded the whole industry-cloud line in 2025 — current marketing is **"Microsoft for Nonprofits"** (note the trailing "s" — not "Nonprofit"); "Microsoft Cloud for Nonprofit" persists as the legacy name.

## What it is
Nonprofit-vertical wrapper that pivoted between 2022 and 2024 from a primarily-Dynamics-365-based offering to a primarily-**Power-Platform-based** offering. The original Dynamics 365-based **Fundraising and Engagement** solution was retired July 16, 2024; current customers run Power-Platform-based replacements (Fundraising, Grant Management, Outcome Management, Volunteer Management, Volunteer Engagement) on a Common Data Model for Nonprofits (Dataverse).

The wrapper layers on top of [[Microsoft 365]], [[Microsoft Power Platform]], [[Microsoft Azure]], and [[Microsoft Fabric]]. Many components are template apps deployed via PowerApps + SharePoint + Teams templates; others are Microsoft Fabric data-solution workspaces.

For the **buyer-side** view (mission-driven licensing entitlements, donation processing, program persona), see the companion industry note [[Nonprofit]].

## Built on
- [[Microsoft Power Platform]] — Power Apps for the nonprofit solution apps; Power Pages for Volunteer Engagement; [[Power Automate]] flows; [[Power BI]] for impact dashboards
- [[Microsoft Dataverse]] — Common Data Model for Nonprofits (constituent / donor / volunteer / grant / program / outcome entities)
- [[Microsoft 365]] — SharePoint volunteer-center template; [[Microsoft Teams]] manage-volunteers template; productivity stack for nonprofit staff
- [[Microsoft Azure]] — Azure Landing Zone for Nonprofits (Azure deployment scaffolding for compliant nonprofit workloads)
- [[Microsoft Fabric]] — Nonprofit data solutions for fundraising + program-impact analytics
- [[Dynamics 365]] — current solutions are Power-Platform-first; the legacy [[Dynamics 365 Sales]]-based donor + member workflows continue to be supported for migrating customers

## Key components

| Component | What it does | Status |
|---|---|---|
| Common Data Model for Nonprofits | Dataverse data model for constituents, donors, grants, programs, volunteers, outcomes | GA |
| Fundraising (Power Platform-based) | End-to-end fundraising solution: donor management, gift processing, campaign tracking | GA — replaces retired Fundraising and Engagement |
| Grant Management | Grant cycle management: grantee onboarding, application review, award disbursement, reporting | GA |
| Outcome Management | Program outcome tracking + impact reporting | GA |
| Volunteer Management | Volunteer recruiting, onboarding, retention, reporting | GA |
| Volunteer Engagement | Volunteer-facing portal on Power Pages: opportunity discovery, applications | GA |
| Volunteer Center SharePoint template | SharePoint hub for volunteer info + resources | GA |
| Manage Volunteers Teams template | Teams template for staff that manage volunteers | GA |
| Nonprofit data solutions in Microsoft Fabric | Fabric workspace for fundraising + program-impact analytics | GA |
| Azure Landing Zone for Nonprofits | Azure platform-foundation deployment scaffolding | GA |
| **Fundraising and Engagement (D365-based)** | Legacy CRM-based fundraising solution | **RETIRED 2024-07-16** |

## Where it surfaces
- Power Apps web — the Fundraising / Grant Management / Outcome Management / Volunteer Management apps
- Power Pages — Volunteer Engagement portal (constituent-facing)
- [[Microsoft Teams]] — Manage Volunteers template, nonprofit-staff collaboration
- SharePoint Online — Volunteer Center template
- [[Microsoft Fabric]] — Nonprofit data solutions workspace
- [[Power BI]] — fundraising performance, program-impact dashboards
- Azure portal — Azure Landing Zone for Nonprofits subscription scaffolding

## Cost model
- **Mission-driven nonprofit licensing entitlements** — eligible nonprofits get heavily discounted or grant-based access to Microsoft 365 + Power Platform + Azure via Microsoft Philanthropies; eligibility verified through TechSoup or equivalent qualifying body (verify current entitlement specifics at quote time)
- **Microsoft Cloud for Nonprofit wrapper itself does not have its own per-user license** in 2026 — Microsoft retired the standalone industry-cloud add-on SKU during the 2024-2025 industry-cloud restructuring. Components are Power Platform / Dataverse / Fabric / M365 use rights with eligible nonprofit entitlements
- **Power Apps + Power Automate** — typically per-user or per-app licensing; nonprofit pricing tiers apply
- **Microsoft Fabric** — runs on the customer's Fabric capacity; nonprofit grants may apply
- **Azure consumption** — nonprofit Azure credits are part of Microsoft Philanthropies grants

## Not the same as
| Product / surface | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Cloud for Nonprofit** (this note) | Industry-cloud wrapper bundling Power Platform + M365 + Fabric + Azure for nonprofits | The retired Fundraising and Engagement product | Fundraising and Engagement was retired 2024-07-16; current Fundraising is Power-Platform-based |
| **Fundraising and Engagement (legacy)** | Retired Dynamics 365-based fundraising solution | Fundraising (current) | Retired 2024-07-16; migration path is the Power-Platform-based Fundraising solution |
| Salesforce Nonprofit Cloud (formerly Nonprofit Success Pack / NPSP) | Salesforce-native nonprofit CRM | Microsoft Cloud for Nonprofit | The dominant competitor in nonprofit-CRM; Salesforce.org-led, deep installed base |
| Blackbaud Raiser's Edge NXT / Blackbaud CRM / Luminate Online / Bonterra (formerly EveryAction + CyberGrants + Network for Good + Salsa Labs) | Pure-play nonprofit-CRM platforms | Microsoft Cloud for Nonprofit | Direct competitive alternatives; Blackbaud is the legacy market leader |
| Bloomerang / Neon One / DonorPerfect / Little Green Light / Kindful / NeonCRM | SMB / mid-market nonprofit CRMs | Microsoft Cloud for Nonprofit | SMB-focused alternatives |
| Submittable / SmartSimple / FluxxLabs / Foundant | Grant-management pure-plays | Grant Management (current) | Direct competitive alternatives on the grant-management side |
| VolunteerMatch / Galaxy Digital / Better Impact / Get Connected / VolunteerHub | Volunteer-management pure-plays | Volunteer Management + Engagement | Direct competitive alternatives on the volunteer side |
| TechSoup / Microsoft Philanthropies | Eligibility / entitlement administration | Microsoft Cloud for Nonprofit | TechSoup is the eligibility-verification path; Philanthropies is the grant-program runner |
| Industry view [[Nonprofit]] | The buyer-side framing — mission-driven licensing, persona | This product note | Product note describes the SKU; buyer/regulatory context belongs on the Industries-folder note |

## Talking points (VAR lens)
- **"Microsoft Cloud for Nonprofit" → "Microsoft for Nonprofits"** rebrand — most customers + procurement still use the legacy name; both resolve to the same offering. Note the trailing "s" — current marketing is "Nonprofits" not "Nonprofit"
- **Fundraising and Engagement retirement (July 16, 2024) is the dominant 2026 conversation** — customers running F&E need a migration path to Power-Platform-based Fundraising; this is the highest-stakes conversation in any 2026 nonprofit deal
- **The pivot from Dynamics 365 to Power Platform** — the broader strategic shift; Microsoft moved nonprofit components off paid D365 SKUs onto Power Platform to align with mission-driven entitlement pricing
- **Mission-driven licensing entitlements via Microsoft Philanthropies + TechSoup** — eligible nonprofits get heavily discounted M365 + Power Platform + Azure; verify eligibility AND current entitlement specifics at every quote (the program details change; what was free in 2022 may not be free in 2026)
- **Standalone industry-cloud add-on SKU retired** — components are Power Platform / Dataverse / Fabric / M365 use rights, not a standalone industry SKU
- **Common Data Model for Nonprofits is the integration anchor** — nonprofits with Salesforce / Blackbaud / Bonterra installed bases evaluate Microsoft on whether the data model maps cleanly; CDM-for-Nonprofits is a serious technical asset
- **Power Pages for constituent-facing portals** — Volunteer Engagement is built on Power Pages; relevant for any donor / volunteer / grantee external-facing experience
- **Microsoft Fabric Nonprofit data solutions** — strategic upsell; unifies fundraising + program data; pitches well against legacy Blackbaud + Excel reporting workflows
- **Don't pitch as a Salesforce / Blackbaud replacement cold** — both have deep installed bases; pitch Microsoft on greenfield deployments or cross-cloud consolidation conversations
- **Implementation is consulting-heavy for non-trivial deployments** — typical 3-12 month engagements with nonprofit-specialist partners (Velosio, KPMG, Slalom, Avtex)
- **Competitive landscape**: Salesforce Nonprofit Cloud (the dominant CRM competitor) / Blackbaud Raiser's Edge NXT + Blackbaud CRM (legacy market leader) / Bonterra (consolidated EveryAction + CyberGrants + Network for Good + Salsa Labs in 2022) / Bloomerang + Neon One + DonorPerfect (SMB-focused) / Submittable + SmartSimple + FluxxLabs + Foundant (grant-management pure-plays) / VolunteerMatch + Galaxy Digital + Better Impact (volunteer-management pure-plays). Pitch on Microsoft-anchored accounts; uphill against Salesforce-Nonprofit-Cloud-anchored or Blackbaud-anchored

## Related
- [[Nonprofit]] — companion buyer-side industry view (mission-driven licensing, persona)
- [[Microsoft Power Platform]] — host platform for current solutions
- [[Microsoft Dataverse]] — Common Data Model for Nonprofits
- [[Microsoft Fabric]] — Nonprofit data solutions
- [[Microsoft Teams]] — Manage Volunteers template

## External links
- [Microsoft for Nonprofits docs](https://learn.microsoft.com/en-us/industry/nonprofit/)
- [Retirement of Fundraising and Engagement (2024-07-16)](https://learn.microsoft.com/en-us/industry/nonprofit/whats-new-fundraising-engagement-2024-07-16)
- [Common Data Model for Nonprofits](https://learn.microsoft.com/en-us/industry/nonprofit/common-data-model-for-nonprofits)
- [Microsoft Philanthropies](https://www.microsoft.com/en-us/corporate-responsibility/philanthropies)
- [TechSoup eligibility](https://www.techsoup.org/)
