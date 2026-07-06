---
type: license
suite: Server
sku-family: SharePoint Server
billing: subscription
aliases: [SharePoint Server SE, SharePoint Server Subscription Edition, SharePoint Server Standard CAL, SharePoint Server Enterprise CAL, SharePoint CAL, SPS Server]
includes-products:
  - "[[SharePoint Server]]"
compatible-addons:
  - "[[SharePoint Online]]"
  - "[[Microsoft Graph Connectors]]"
  - "[[Microsoft 365 Copilot]]"
  - "[[Microsoft Purview]]"
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Entra ID P1|P1]]"
  - "[[Microsoft Entra ID P2|P2]]"
  - "[[Project Server|Project Server SE]]"
best-for-roles:
  - "[[IT Administrator]]"
includes-features:
  - "[[Microsoft Graph Connectors|Microsoft Graph connector]]"
step-up:
  - "[[SharePoint Online]]"
tags: [license, server, on-prem, sharepoint]
url: https://www.microsoft.com/microsoft-365/sharepoint/sharepoint-server-subscription-edition
---

# SharePoint Server

> The on-prem [[SharePoint Server]] license — **subscription-only** since the GA of SharePoint Server Subscription Edition (SE) on November 2 2021. Two licensable parts: **Server license** (one per SP Server in the farm — Front-end, Application, Distributed Cache, Search, Custom-role) and **CALs** (Standard or Enterprise, per user or per device, additive). **Microsoft does not publish list pricing for SharePoint Server SE** — pricing is contracted via VAR / Microsoft seller through EA / MCA-E / CSP / Open Value Subscription. Active subscription is required to install or operate SE; expiration disables service. **[[SQL Server]] back-end and [[Windows Server]] CALs are licensed separately** — SharePoint Server is a substantial multi-product licensing stack. Microsoft's positioning is unambiguous: every new SharePoint engagement should default to [[SharePoint Online]] unless residency / regulatory / customization constraints force on-prem.

**Pricing:** Microsoft does not publish list pricing for SharePoint Server SE. Quote at order time through your VAR / Microsoft seller via EA, MCA-E, CSP, or Open Value Subscription. **Do not rely on legacy Open NL prices for SharePoint 2019** — they are not applicable to SE.
**Billing model:** subscription (annual or monthly through CSP); active subscription required to install and operate. No perpetual SE license; the perpetual line ended with SharePoint Server 2019.
**Channels:** CSP/NCE, MPSA, EA (+EAS, SCE), MCA-E, OVOVS (Open Value Subscription only — SE is not perpetual). **No Web Direct path.** Per Product Terms April 2026 — sales-closed programs (OL, S/S+) carry SE CAL line items only for legacy renewal scenarios; net-new SE business goes through MCA / MPSA / EA / OVOVS.
**Editions:**
- **Server license** — one per SP Server in the farm. Required on every Front-end, Application, Distributed Cache, Search, and Custom-role server.
- **CALs** — Standard CAL (sites, lists, libraries, search) or Enterprise CAL (adds Excel Services, BCS, PerformancePoint Services, Visio Services, advanced search refinements). **Enterprise CAL is additive on top of Standard CAL** — both are required for users needing Enterprise features.
- **Internet Sites licensing** — per-server alternative for public-facing or extranet deployments where you don't want to license each external user with a CAL. Verify current naming and pricing with Microsoft licensing at quote time.
- **[[Project Server|Project Server SE]]** — separate subscription on top of SharePoint Server SE for on-prem PWA (Project Web App) deployments.

**Editions of SharePoint Server in support:** SharePoint Server SE only. **SharePoint Server 2016 and 2019 reach end of support July 14, 2026** — eight years for 2016 in extended support, six for 2019. There is no paid ESU program for SharePoint Server. Major lifecycle event in the 2026 calendar.

**Required adjacent licenses (not included):** [[Windows Server]] (host OS license + CALs); [[SQL Server]] (Standard or Enterprise depending on HA topology — Per-Core or Server+CAL); Office Online Server (separate license, in maintenance mode). **CAL math for a typical 200-user SP Server farm:** 200 SP Server CALs + 200 Windows Server CALs + (potentially) 200 SQL Server CALs (or Per-Core licensing on SQL) — this is a real accumulated cost line item on any SE deal.

## VAR positioning

- **July 14 2026 is the forced-decision date.** SharePoint 2016 and 2019 both reach extended end of support **July 14, 2026**. There is no paid ESU program. Customers running 2016 / 2019 face three choices: (1) migrate content to [[SharePoint Online]]; (2) database-attach upgrade to SharePoint Server SE; (3) run unsupported. Door 3 is unacceptable for any regulated or audit-bearing organization. **Every SP-on-prem conversation in 2026 is a forced-decision conversation.**
- **Push to [[SharePoint Online]] wherever residency / regulation allows.** Microsoft's cloud-first push for SharePoint is even more directional than for Exchange — the cloud has a substantially larger ambient feature set (Power Platform integration, [[Microsoft 365 Copilot]] grounding, [[Microsoft Syntex]], Stream-on-SharePoint, Loop, modern Lists app) that the on-prem product does not match. **SharePoint Online is the answer for greenfield and for customers without a hard on-prem mandate.** Don't quote SE reflexively for "we want on-prem" — verify the actual constraint first.
- **The Graph connector is the lightweight hybrid path.** Customers with on-prem SP content who want it discoverable in [[Microsoft Search]] / [[Microsoft 365 Copilot]] now have a low-friction pattern: install the [[Microsoft Graph Connectors|Microsoft Graph connector for SharePoint Server]] (added in SE November 2024 build), federate the index, leave content where it is. **Quote the Graph connector as a separate workstream** in any Copilot rollout that includes on-prem SharePoint — it's often the difference between "Copilot only sees half our content" and "Copilot sees everything."
- **The full licensing stack is the real cost story.** Customers focused on the SharePoint Server line item miss the underlying stack: SP Server CALs + [[Windows Server]] CALs + [[SQL Server]] (Standard or Enterprise) + Office Online Server + (optional) Project Server SE. **Always model the full stack** on SE quotes — the SharePoint subscription is often less than half the per-user cost. **TCO comparison vs [[SharePoint Online]] should include SQL, Windows Server, OOS, hardware, and the operations cost** — that's where the cloud math wins decisively for most mid-market customers.
- **CAL edition matters more than server edition.** Standard CAL covers the basics (sites, lists, libraries, modern search, OneDrive personal sites). Enterprise CAL adds **Excel Services / Calculation Services**, **PerformancePoint Services**, **Visio Services**, **Business Connectivity Services (BCS)** for line-of-business data integration, advanced search refinements / custom search reports, and the deprecated-but-still-licensed **Access Services 2010 / InfoPath Forms Services**. **A customer using Excel Services for browser-rendered Excel workbooks, BCS for LOB data integration, or PerformancePoint dashboards needs Enterprise CAL on those users.** Pulling Enterprise CAL on a farm that uses BCS breaks the BCS-backed lists.
- **Verify Enterprise feature usage before downgrading on a renewal.** Common audit finding: customer renews with all-Standard-CAL while still operating Excel Services or BCS — these features require Enterprise CAL and are licensed-feature-gated, not technically blocked. Run a feature-usage inventory before any CAL downgrade.
- **CAL math is invisible and frequently miscounted.** Every user or device with SharePoint access requires an SP Server CAL on top of the server licenses. **M365 / O365 enterprise SKUs include [[SharePoint Online]] (cloud CAL equivalent) but do NOT include SharePoint Server CALs.** A hybrid customer with 500 on-prem SharePoint users still needs 500 SP Server Standard CALs (and Enterprise CALs for users on Excel Services / BCS / etc.). M365 subscriptions and SP Server licenses are separate line items on separate contracts.
- **Database-attach upgrade is the standard SP 2016 / 2019 → SE migration path.** Detach content databases from the source farm, attach to the target SE farm, run the upgrade procedure. **Service applications, full-trust farm solutions, custom code, taxonomies, and BCS connections all need re-validation per content database.** Quote the migration as a services engagement — the subscription is the small line item; the project is the big one.
- **Migration to [[SharePoint Online]] has more friction than Exchange migration.** Exchange migration is largely automated. SharePoint migration involves content remediation: full-trust farm solutions don't port; legacy InfoPath / SharePoint Designer workflows don't port; custom site definitions need rewriting as SPFx; URL structure changes; permissions models need re-validation. **Always quote a SharePoint cloud migration as a multi-month services engagement**, not a tool run.
- **Microsoft's free migration tooling: SharePoint Migration Tool (SMT), Migration Manager, Mover.io.** SMT for small farms / individual content; Migration Manager for larger / federated migrations; Mover.io for cross-cloud migrations into M365. **Third-party tools (ShareGate, Quest, Metalogix) compete on schema mapping, automated taxonomy reconciliation, content reorganization, and reporting.** Quote third-party tooling for any large or schema-complex migration; quote Microsoft's free tools for small / clean migrations.
- **Office Online Server is in maintenance mode — plan around it.** OOS provides browser document viewing / co-authoring inside SP Server document libraries. Microsoft has stated no future OOS versions are planned. **Customers staying on-prem indefinitely should plan for OOS retirement** — likely via migration to [[SharePoint Online]] (cloud Office for the web included) or by reducing reliance on browser-based co-authoring (forcing client-side Office). SE 25H1's "create new files in client apps without OOS" feature reduces OOS dependency.
- **[[Project Server|Project Server SE]] is a separate decision.** Customers running on-prem PWA need Project Server SE alongside SharePoint Server SE — a separate subscription. **Microsoft's cloud destination for PPM is [[Microsoft Planner]] (Plan 3 / Plan 5, formerly Project for the Web)** — and Project Online itself retires September 30, 2026. On-prem PPM continues only on Project Server SE. Customers with deep PPM customization face a worse migration than baseline SP customers. **Quote Project Server SE migration as its own subproject.**
- **Subscription is the new normal — set expectations early.** Customers who bought perpetual SharePoint + SA in the 2010s are accustomed to a 3-year true-up cycle. SE's subscription model is annual / monthly, more predictable, and cumulatively more expensive over a 5+ year horizon. **The framing: "SharePoint Server is now a subscription, like Microsoft 365."** Customers who push back should hear the alternative: SharePoint Online, also subscription.
- **Don't quote SharePoint Server SE for greenfield content.** Greenfield customers should start in [[SharePoint Online]] — there is no scenario in 2026 where a customer with no existing on-prem SharePoint would benefit from installing SE rather than starting in the cloud. Sovereign / regulated customers should evaluate **Microsoft 365 Government Cloud** (GCC, GCC High, DoD) before defaulting to SP Server SE.
- **Competitive landscape:**
  - **[[SharePoint Online]] (Microsoft, cloud)** — the dominant migration destination. Same product team, same data model. "Have you considered moving content to SharePoint Online?" is the right opening question on every SE deal.
  - **Confluence (Atlassian Cloud / Data Center)** — primary enterprise-knowledge / wiki competitor. Strong with developer-led organizations and Atlassian-shop customers. SharePoint wins where the customer has a Microsoft 365 commitment; Confluence wins where the customer is Atlassian-shop or where wiki / structured-knowledge use cases dominate.
  - **Google Workspace (Drive / Sites)** — Google-shop competitor; rare in Microsoft-shop accounts but real in greenfield startups, education, nonprofit.
  - **Notion / Box / Dropbox Business** — credible only when the customer's actual need is document-storage-and-share, not the broader site / list / lifecycle / search / governance stack SharePoint provides. Customers who think they need SharePoint but actually need a file share are common; the right answer for them is often [[OneDrive for Business]] alone.

## Step-up paths

- ⬆ [[SharePoint Online]] — the canonical cloud destination. Migrate via **SharePoint Migration Tool** (small / individual content), **Migration Manager** (larger / federated), or **Mover.io** (cross-cloud → M365). **Quote the migration as a services engagement** — the cloud subscription is the small line item; the migration project (content remediation, full-trust solution rewrites, workflow re-platforming, URL transition, permissions re-validation, taxonomy reconciliation) is the big one. Customers staying on hybrid pay both SP Server SE and [[SharePoint Online]] during the overlap period.

## Compatible add-ons

- 🎫 [[SharePoint Online]] — pairs with on-prem SP Server SE in hybrid topology. **Sold separately**; no license discount for hybrid. Standalone SharePoint Online Plan 1 / Plan 2 (until SPO P1 / P2 retirement begins June 1 2026), or included in [[Office 365 E1]] / [[Office 365 E3|E3]] / [[Office 365 E5|E5]] / [[Microsoft 365 E3|M365]] enterprise SKUs.
- 🎫 [[Microsoft Graph Connectors]] — federate SP Server content into [[Microsoft Search]] + [[Microsoft 365 Copilot]] cloud-side. **Tenant-level quota** (50M items flat per tenant on G5 / E5; legacy per-license model on G1 / G3) — see Graph connectors note for licensing. The most modern hybrid pattern.
- 🎫 [[Microsoft 365 Copilot]] — when the customer has Copilot and on-prem SharePoint, the Graph connector is the bridge. **Copilot cannot ground on on-prem SP content directly** — only via the Graph connector federated index.
- 🎫 [[Microsoft Purview]] — Sensitivity Labels, DLP, retention apply to hybrid SharePoint with appropriate configuration. **Pure-on-prem SharePoint has the legacy on-box compliance feature set** but lacks the Purview-integrated cross-workload story.
- 🎫 [[Microsoft Entra ID]] / [[Microsoft Entra ID P1|P1]] / [[Microsoft Entra ID P2|P2]] — OIDC modern auth provider in SE; replaces AD FS for many customers. P1 unlocks Conditional Access on SP web applications via the modern auth path; P2 adds Privileged Identity Management.
- 🎫 [[Project Server|Project Server SE]] — separate subscription on top of SP Server SE for on-prem PWA / project portfolio management.
- 🎫 Office Online Server — browser document viewing / co-authoring; in maintenance mode but still licensable.

## Includes (products)

- [[SharePoint Server]] — the on-prem collaboration platform itself: Central Administration, SharePoint Management Shell, modern Front-end / Application / Distributed Cache / Search server roles, modern UX (libraries, lists, pages, web parts), Cloud Hybrid Search, [[Microsoft Graph Connectors|Graph connector]] support, OIDC 1.0 modern auth.

## Includes (key features)

**Server license includes:**

- **Multi-server farm topology** — Front-end + Application + Distributed Cache + Search + Custom roles; MinRole-based deployment.
- **Modern UX** — modern document libraries, lists, pages, web parts; brick layout, bulk check-in / out, bulk download, modern document sets (most pre-existing SharePoint Online modern UX has been ported with read-write web parts).
- **Cloud Hybrid Search** — federate on-prem content into the M365 Search index (25H1 upgrade required for Cloud SSA continuation).
- **[[Microsoft Graph Connectors|Microsoft Graph connector]] support** (Nov 2024 build forward) — SP Server content searchable via [[Microsoft Search]] + [[Microsoft 365 Copilot]] respecting source permissions.
- **OpenID Connect (OIDC) 1.0 authentication** — modern auth against Microsoft Entra ID, AD FS 2016+, or any OIDC-compliant IdP.
- **Windows Server Core support** — smaller install footprint vs SP 2019's Desktop-Experience-only requirement.
- **TLS 1.3 + strong cipher defaults** on Windows Server 2022 / 2025.
- **SSL certificate management** — built-in cert lifecycle inside Central Administration; Health Analyzer rules for expiration warnings.
- **Microsoft.Data.SqlClient with TDS 8.0 + TLS 1.3 SQL connectivity** (25H1 forward) — connects to SQL Server 2022+ over TLS 1.3.
- **Automatic machine key rotation** (25H1) — monthly key rotation timer job.
- **AMSI request body scanning** (25H1) — anti-malware scanning of HTTP request payloads.
- **N-2 database-attach upgrade** — direct upgrade from SP 2016 or SP 2019.
- **Federated service applications** support N-2 consuming farms.
- **Remote BLOB Storage (RBS) Remote Share Provider** — offload BLOBs from SQL to SMB file shares.
- **AppFabric Cache** — integrated into SE binaries; no longer a separate Windows Server AppFabric install required.
- **Distributed Cache cmdlets** — built-in PowerShell cmdlets for cache cluster management.

**Standard CAL adds:**

- Sites (Team, Communication, classic, modern).
- Lists and document libraries.
- Microsoft Search (on-prem search, including modern result page).
- OneDrive personal sites.
- Standard mobile app access.
- Modern UX (libraries, lists, pages, web parts).
- Basic InfoPath Forms Services usage (deprecated but still licensed).
- Hybrid OneDrive / Sites.

**Enterprise CAL adds (on top of Standard CAL):**

- **Excel Services / Calculation Services** — browser-rendered Excel workbooks; required for browser Excel viewing and refresh in SP libraries.
- **PerformancePoint Services** — dashboards, scorecards, KPIs.
- **Visio Services** — browser-rendered Visio diagrams in SP libraries.
- **Business Connectivity Services (BCS)** — line-of-business data integration in SP lists; BDC models, external content types, external lists.
- **Advanced search refinements / custom search reports.**
- **Access Services 2010** — deprecated but still licensed; runs Access web databases. **Don't build new Access web databases on SP Server SE** — the path is dead.
- **InfoPath Forms Services** — deprecated; runs InfoPath browser forms. **Don't build new InfoPath forms** — Microsoft's destination is Power Apps (cloud-only on the modern path).

### What's NOT in any SharePoint Server SE CAL

- **SharePoint Online sites or content storage** — separate cloud subscription required.
- **Microsoft 365 Copilot grounding on on-prem SP content** — requires Microsoft Graph connector and Copilot subscription.
- **Microsoft Syntex AI content services** — cloud-only; no on-prem variant.
- **Power Apps / Power Automate modern integration** — Power Platform is cloud-only; on-prem hybrid integration exists via the on-premises data gateway but is limited.
- **Windows Server CALs** — separate.
- **SQL Server licenses** — separate (Per-Core or Server+CAL on SQL Server Standard or Enterprise).
- **Project Server SE** — separate subscription on top of SP Server SE.
- **Office Online Server** — separate license (and the product is in maintenance mode).

## Best for

- Roles: [[IT Administrator]]
- Workload patterns: regulated / sovereign / air-gapped on-prem collaboration; data-residency-mandated environments where content cannot move to the cloud; large customer-owned SharePoint estates with deep full-trust farm-solution dependencies that don't trivially port to [[SharePoint Online]]; organizations with on-prem PWA / [[Project Server]] deployments mid-migration; legacy intranet portals undergoing extended modernization.
- Customer profiles: defense, intelligence, certain healthcare and financial verticals with hard on-prem mandates; air-gapped / classified networks; customers with heavy SPFx / full-trust customizations not yet rewritten for SharePoint Online; mid-to-large enterprises in extended migration projects keeping an SE farm running for on-prem-only content while migrating cloud-eligible content via SharePoint Migration Tool / Migration Manager.

## External links

- [SharePoint Server Subscription Edition product info](https://www.microsoft.com/microsoft-365/sharepoint/sharepoint-server-subscription-edition)
- [SharePoint Server documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/sharepoint/sharepoint-server)
- [What's new in SharePoint Server SE](https://learn.microsoft.com/en-us/sharepoint/what-s-new/new-and-improved-features-in-sharepoint-server-subscription-edition)
- [SharePoint Server SE servicing policy](https://learn.microsoft.com/en-us/sharepoint/product-servicing-policy/updated-product-servicing-policy-for-sharepoint-server-se)
- [SharePoint Server 2019 lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/sharepoint-server-2019)
- [SharePoint Server 2016 lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/sharepoint-server-2016)
- [Upgrade to SharePoint Server SE](https://learn.microsoft.com/en-us/sharepoint/upgrade-and-update/upgrade-to-sharepoint-server-subscription-edition)
- [SharePoint Migration Tool / Migration Manager](https://learn.microsoft.com/en-us/sharepointmigration/introducing-the-sharepoint-migration-tool)
- [Microsoft Graph connector for SharePoint Server](https://learn.microsoft.com/en-us/microsoftsearch/sharepoint-server-connector)
