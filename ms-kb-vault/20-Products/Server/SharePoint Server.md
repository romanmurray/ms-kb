---
type: product
suite: Server
category: collaboration
status: ga
pillars: [Server]
deployment-model: [on-prem, hybrid]
in-skus: [SharePoint-Server]
aliases: [SharePoint Server SE, SharePoint Server Subscription Edition, SharePoint 2019, SharePoint 2016, SharePoint SE, SPS, Microsoft SharePoint Server, SPS SE]
related:
  - "[[SharePoint Online]]"
  - "[[Windows Server]]"
  - "[[SQL Server]]"
  - "[[Active Directory]]"
  - "[[Microsoft Graph Connectors]]"
  - "[[Microsoft Search]]"
  - "[[Microsoft Entra ID]]"
  - "[[OneDrive for Business]]"
  - "[[Microsoft Purview]]"
  - "[[Exchange Server]]"
  - "[[Azure Virtual Machines]]"
  - "[[Azure Hybrid Benefit]]"
tags: [product, server, on-prem, sharepoint]
url: https://learn.microsoft.com/en-us/sharepoint/sharepoint-server
---

# SharePoint Server

> **Microsoft's on-premises content management and collaboration platform** — document libraries, lists, sites, search, and intranet portals running on customer-controlled Windows Server hosts with a [[SQL Server]] back-end. Current release is **SharePoint Server Subscription Edition (SE)**, GA November 2021, replacing the perpetual SharePoint Server 2016 / 2019 line — both reaching end of support **July 14, 2026** (a major lifecycle event in the 2026 calendar). SE follows the **Modern Lifecycle Policy** with twice-yearly feature updates (22H2, 23H1, 23H2, 24H1, 24H2, 25H1, 25H2 cadence) and subscription-only licensing. Hybrid topology with [[SharePoint Online]] is supported but Microsoft's product direction is unambiguously cloud-first; SE customers are typically organizations with regulatory residency mandates, customizations that don't trivially port to SharePoint Online, or large legacy site collections that haven't yet been migrated.

## What it is

SharePoint Server is the **on-premises** member of the SharePoint family — same site / list / library / web part data model as [[SharePoint Online]], same admin tooling shape (Central Administration + SharePoint Management Shell), but installed on customer-owned Windows Server hosts and joined to a customer-controlled [[Active Directory]] forest, with content stored in a customer-owned [[SQL Server]] database. Customers run SharePoint Server when they have a regulatory residency requirement, a sovereign-cloud / air-gapped scenario, deep dependencies on legacy farm solutions / full-trust code, or when business processes are anchored in heavily customized on-prem site collections that haven't yet migrated.

Microsoft's stated direction is **cloud-first and unambiguous**: SharePoint Online and the broader Microsoft 365 service are the destination for net-new and migrating customers. SE exists to keep customers who genuinely cannot move on a supported platform, not to compete with SharePoint Online for greenfield deployments. The on-prem feature gap with the cloud has widened over time — modern lists, modern pages, Power Apps / Power Automate integration, and Microsoft 365 Copilot grounding are all primarily SharePoint Online stories. SharePoint Server SE narrows the gap on some surfaces (modern UX, OIDC auth, [[Microsoft Graph Connectors|Graph connector]] for cross-environment search), but does not close it.

### Releases and lifecycle

| Release | GA | Mainstream end | Extended end | Status |
|---|---|---|---|---|
| **SharePoint Server Subscription Edition (SE)** | Nov 2 2021 | n/a — Modern Lifecycle Policy | n/a | **Current.** Twice-yearly feature updates (H1 + H2 cadence; 22H2 → 23H1 → 23H2 → 24H1 → 24H2 → 25H1 → 25H2). **Each build supported ~1 year after release** per the SharePoint Server SE servicing policy — out-of-support builds trigger in-product Central Admin / SharePoint Management Shell warnings 6 months out, errors past EoS. |
| **SharePoint Server 2019** | Oct 22 2018 | Jan 9 2024 | **Jul 14 2026** | **In extended support; security-only.** Direct database-attach upgrade path to SE (N-1). Extended support ends Jul 14 2026 — the major SharePoint lifecycle event in the year's calendar. |
| **SharePoint Server 2016** | May 1 2016 | Jul 13 2021 | **Jul 14 2026** | **In extended support; security-only.** Direct database-attach upgrade path to SE (N-2). Same Jul 14 2026 extended-support end as SP 2019 — both retire the same day. |
| **SharePoint Server 2013** | Jan 9 2013 | Apr 10 2018 | Apr 11 2023 | Retired. Cannot upgrade directly to SE; must hop through SP 2016 or 2019 first. |
| **SharePoint Server 2010 / 2007 / 2003** | retired | retired | retired | Retired; any deployment is unsupported. |

**The 2026 lifecycle reality:** SharePoint 2016 and 2019 both reach extended end of support on **July 14, 2026** — eight years for 2016 in extended support, six years for 2019. Customers running either in 2026 have a hard deadline. There is **no paid ESU program for SharePoint Server**; July 14 2026 is the actual end. Microsoft's migration messaging directs customers to either SharePoint Server SE (database-attach upgrade) or [[SharePoint Online]] (content migration via SharePoint Migration Tool / Mover.io / Migration Manager).

### Modern Lifecycle Policy + subscription model + feature update cadence

SharePoint Server SE was the first Microsoft-server product to ship under the Modern Lifecycle Policy. Key shape:

- **No perpetual licensing.** SE is subscription-only — purchased through volume licensing (EA / MCA-E / CSP / Open Value Subscription) with active subscription required.
- **Modern Lifecycle Policy.** No fixed end-of-support date for the product overall. **Each individual feature-update build is supported for ~1 year** after release; running out-of-support builds produces escalating in-product warnings (informational at 6 months, warning at 3 months, error past EoS) plus event-log errors.
- **Twice-yearly feature update cadence.** Microsoft commits to two feature updates per year: H1 (typically March-April) and H2 (typically September-October). **Customers must install at least one feature update per year** to remain on a supported build.
- **Release ring model.** Within each feature update, individual features ship in **Early release** or **Standard release** rings — admins can opt into Early features ahead of the broader rollout.
- **Functional parity with the cloud is the design goal**, not the result. SE incorporates select cloud capabilities (modern UX, OIDC 1.0 auth, Microsoft.Data.SqlClient with TDS 8.0 + TLS 1.3, the Microsoft Graph connector that lets cloud Search and Microsoft 365 Copilot index SE content, modern list / library web parts with read-write content), but the **ambient feature gap** with [[SharePoint Online]] (Power Platform integration, Copilot grounding, SharePoint Premium / [[Microsoft Syntex]], Stream-on-SharePoint, Loop) remains substantial.

### Server roles (MinRole)

- **Front-end** — handles user-facing requests; runs the IIS web applications.
- **Application** — runs service applications (Search, Profile, Managed Metadata, etc.) that are not web-facing.
- **Distributed Cache** — manages the cache cluster used by Newsfeed, Authentication tokens, OneNote client access, etc. **Distributed Cache no longer requires the standalone Windows Server AppFabric** — AppFabric caching is now integrated into the SharePoint binaries directly (an SE change vs prior versions).
- **Search** — query and index components.
- **Custom** — for service applications that aren't part of the predefined roles.
- **Single-Server Farm** — for small / dev / pilot deployments.

A typical mid-market production farm runs at least **two Front-ends, two Application servers, two Distributed Cache servers, and a separate [[SQL Server]] cluster** for content databases. Smaller farms collapse roles per server; larger farms separate Search into dedicated servers.

### Companion products and integrations

- **[[Project Server|Project Server SE]]** — companion product for project / portfolio management on top of SharePoint Server SE. Same lifecycle. Customers with on-prem PWA (Project Web App) deployments install Project Server SE alongside SharePoint Server SE.
- **Office Online Server (OOS)** — companion server providing browser-based document viewing and co-authoring (Word / Excel / PowerPoint Online inside SharePoint document libraries). OOS is **in maintenance mode** — Microsoft has stated no future versions are planned beyond the current build. SE's 25H1 feature update reduced OOS dependency by allowing **client-app-based new file creation** without OOS configured.
- **[[Microsoft Graph Connectors|Microsoft Graph connector]] for SharePoint Server** — added in SE November 2024 build (16.0.17928.20238); lets [[Microsoft Search]] and [[Microsoft 365 Copilot]] index SharePoint Server content respecting source permissions. **The first credible bridge** for getting on-prem SharePoint content into Copilot grounding.
- **Cloud Hybrid Search** — federates on-prem SharePoint content into the cloud Search index. **25H1 added a required upgrade path** for customers using the legacy Cloud SSA (Search Content Service retirement June 30 2025); without 25H1, on-prem content can only be searched separately via Hybrid Federated Search.
- **AppFabric Cache** — integrated into SE; no longer a separate install. Removes a common deployment-time install failure on prior SP versions.

### What's new in SharePoint Server SE (vs SP 2019 / 2016)

Selected high-value capabilities introduced at SE GA or in subsequent feature updates:

- **OpenID Connect (OIDC) 1.0 authentication** — modern auth against [[Microsoft Entra ID]], AD FS 2016+, or any OIDC-compliant identity provider.
- **Windows Server Core support** — SP 2019 ran Desktop-Experience-only; SE supports Server Core.
- **Windows Server 2022 + 2025 support** — TLS 1.3 + strong cipher defaults require Windows Server 2022+.
- **SSL certificate management** — built-in cert lifecycle inside Central Administration; Health Analyzer rules for upcoming expirations.
- **Modern document libraries / lists** — most pre-existing SharePoint Online modern UX has been ported, with read-write web parts as of GA.
- **Brick layout for libraries / image gallery, bulk check-in/out, bulk download, Modern document sets.**
- **Microsoft Graph connector** (Nov 2024 build) — SP Server content searchable via [[Microsoft Search]] + [[Microsoft 365 Copilot]].
- **TDS 8.0 + TLS 1.3 SQL connectivity** (25H1) — connects to [[SQL Server]] 2022+ over TLS 1.3.
- **Automatic machine key rotation** (25H1) — monthly key rotation timer job.
- **AMSI request body scanning** (25H1) — anti-malware scanning of HTTP request payloads.
- **N-2 database-attach upgrade** — direct upgrade from SP 2016 or SP 2019 (and [[Project Server]] 2016 / 2019).
- **Federated service applications** support N-2 consuming farms — an SE farm can publish service apps consumed by SP 2016, 2019, or SE.
- **Remote BLOB Storage (RBS) Remote Share Provider** — offload BLOBs from SQL to SMB file shares.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **SharePoint Server** (this note) | On-prem collaboration platform — subscription license, runs on customer Windows Server + SQL Server | [[SharePoint Online]] | SharePoint Online is **the cloud service** — Microsoft runs the OS, the SharePoint binaries, the SQL back-end, HA, scaling, patching. SP Server is the **product** customers install and operate themselves. Same data model, very different operational reality. **Microsoft Graph connector** lets cloud Search index on-prem content; **SharePoint Migration Tool / Migration Manager** moves content the other direction. |
| **[[SharePoint Online]]** | Cloud-hosted SharePoint (PaaS-shape) | SharePoint Server | SPO is included in [[Office 365 E1]] / [[Office 365 E3|E3]] / [[Office 365 E5|E5]], all [[Microsoft 365 E3|M365 enterprise]] SKUs, and [[Microsoft 365 Business Basic|M365 Business]]. Customers don't deploy or patch anything — they configure tenants, sites, hub/satellite topologies, sharing policies. **The destination Microsoft pushes for net-new and migrating customers.** |
| **[[OneDrive for Business]]** | Personal cloud document storage (1-5 TB/user) | SharePoint Server / SharePoint Online | OneDrive is **personal storage shape**; SharePoint is **shared site / library shape**. Both run on the same cloud SharePoint substrate (in M365). On-prem, OneDrive Personal Sites live on SharePoint Server the same way OD-for-Business sites do in the cloud. |
| **SharePoint hybrid topology** | Coexistence of SP Server + SharePoint Online with shared search, hybrid sites, MyAnalytics, hybrid taxonomy | SharePoint Server (alone) or SharePoint Online (alone) | Hybrid is **a deployment shape**, not a separate product. **Hybrid SharePoint is more configuration-heavy and less-supported than hybrid Exchange** — Microsoft's investment in SharePoint hybrid is winding down in favor of the **Microsoft Graph connector** + Migration Manager pattern. |
| **[[SharePoint Syntex]] / [[Microsoft Syntex]]** | AI-driven content services (form processing, term extraction, image / video tagging, taxonomy automation) | SharePoint Server | **Syntex is cloud-only** — there is no on-prem Syntex. Customers wanting AI content classification on their on-prem SharePoint content either pull it into SharePoint Online via migration, or use the [[Microsoft Graph Connectors|Graph connector]] to make it discoverable cloud-side without moving the content. |
| **[[Microsoft Lists]]** | Standalone lists experience in M365 | SharePoint Server lists | M365 Lists is a **cloud surface** built on the cloud SharePoint Lists engine. SharePoint Server has lists; Microsoft Lists is the M365-branded user surface above them. On-prem doesn't get the standalone Lists app. |
| **[[Project Server|Project Server SE]]** | Companion on-prem PPM / project portfolio management server | SharePoint Server | Separate companion product with its own subscription. Customers running on-prem PWA install Project Server SE on top of SharePoint Server SE. **Project Server's cloud successor is [[Microsoft Planner]] (Plan 3 / Plan 5, formerly Project for the Web)** — Project Online itself retires September 30, 2026. No direct enterprise-PPM-on-prem replacement other than continuing on Project Server SE. |
| **Office Online Server (OOS)** | On-prem Office Web Apps / WAC | SharePoint Server | Companion product for browser document rendering / co-authoring. **In maintenance mode** — Microsoft has stated no future OOS versions are planned. SE 25H1 reduced OOS dependency for new file creation. |
| **[[Microsoft 365 Copilot]] grounding** | Cloud Copilot grounded on Microsoft 365 content | SharePoint Server | **Copilot grounding is cloud-side.** On-prem SharePoint content reaches Copilot grounding **only via the Microsoft Graph connector** (federated search index, not a copy). Customers wanting Copilot on their on-prem corpus need the connector or a content migration. |

**Rule of thumb:** SharePoint Server is **the on-prem product**; SharePoint Online is **the cloud service**; hybrid is **the bridge**. In 2026, hybrid is increasingly a Graph-connector-mediated bridge rather than a deeply-coupled identity / search hybrid. Most SharePoint customers in 2026 are predominantly cloud, with declining on-prem footprints concentrated in regulated / sovereign / customized environments.

## Architecture and deployment

- **Operating systems** — Windows Server 2019, 2022, or 2025 (Standard or Datacenter); both **Desktop Experience and Server Core** supported.
- **Database** — [[SQL Server]] back-end. Supported versions: SQL Server 2019, 2022 (and SQL Server 2016 SP3 for older SE builds, deprecated). **SQL Server Standard or Enterprise** — Standard is sufficient for most farms; Enterprise unlocks **Always On Availability Groups (full)** for cross-DC HA + read-scale, which production SP farms commonly use.
- **Active Directory** — required forest backbone; Windows / Claims authentication is the default identity model. **OIDC modern auth** added at SE GA broadens the identity-provider set beyond AD / AD FS / SAML.
- **High availability** — multi-server farm topology with redundant Front-end, Application, and Distributed Cache servers, plus a SQL HA configuration (typically Always On AGs on SQL Enterprise). Search index is replicated across the Search role servers.
- **Network roles** — Front-ends behind a load balancer (typically with SSL termination at the Front-end or at the LB); Application / Search / Distributed Cache servers on internal network; SQL on a dedicated tier.
- **Customizations** — SharePoint Server supports **classic full-trust farm solutions** (the legacy WSP-based model), **sandboxed solutions** (deprecated), **SharePoint Add-ins / Apps** (SharePoint-hosted + provider-hosted), and **SharePoint Framework (SPFx)** (modern, JS / React-based). The **SPFx model is the only forward-compatible path** — full-trust farm solutions don't port to SharePoint Online and represent the largest cloud-migration friction for most customers.
- **Authentication modes** — Windows Authentication (NTLM / Kerberos / Negotiate), Forms-Based Authentication (FBA), SAML 1.1 (trusted identity provider), **OIDC 1.0** (added in SE), client certificate authentication. Multi-zone farms commonly mix authentication modes per zone.
- **Search** — Search Service Application; query + crawl + index components. **Cloud Hybrid Search** can federate on-prem content into the M365 Search index; **Microsoft Graph connector** does the same in a more modern, less coupled way.
- **Patching** — twice-yearly feature updates (H1 + H2); plus monthly cumulative security updates. Strict requirement to stay within ~1 year of latest feature update for support.
- **Backup** — Volume Shadow Copy Service (VSS) writer-based backup; SP-aware backup tools (Veeam, Commvault, Rubrik, native SQL backups for content databases).

## Licensing and prerequisites

SharePoint Server SE uses a **subscription-only licensing model** purchased through Microsoft volume licensing programs. Same shape as Exchange Server SE — Microsoft does not publish list pricing, and there is no perpetual SE SKU.

- **Server license** — one Server license per SP Server in the farm. Required on every Front-end, Application, Distributed Cache, Search, and Custom-role server.
- **CALs** — every user or device accessing SP Server requires a SharePoint CAL. Two SKUs: **Standard CAL** (sites, lists, libraries, search) and **Enterprise CAL** (adds **Excel Services / Calculation Services**, **PerformancePoint Services**, **Visio Services**, **Access Services 2010 — deprecated**, **InfoPath Forms Services — deprecated**, **Business Connectivity Services (BCS)**, advanced **Search refinements**, custom **search reports**). **Enterprise CAL is additive** — purchased on top of a Standard CAL, not as a replacement.
- **External users** — SharePoint Server has a **for-Internet-Sites** licensing path for public-facing or extranet sites where you don't want to license each external user with a CAL; pricing is per-server and includes external-user access. Alternative: **Internet Sites Standard / Enterprise** SKUs (legacy naming; verify current naming with Microsoft licensing at quote time).
- **[[SQL Server]] back-end licenses** — separate. SharePoint Server **does not** include SQL Server. A typical farm needs SQL Server Standard (sufficient for most farms) or Enterprise (for Always On AGs at scale). License SQL Server separately under its own Per-Core or Server+CAL model — see [[SQL Server Standard]] / [[SQL Server Enterprise]].
- **[[Windows Server]] CALs** — separate. SharePoint user/device access doesn't satisfy Windows Server CAL requirements; both are required.
- **No public MSRP.** Microsoft does not publish list pricing for SharePoint Server SE — pricing is contracted via VAR / Microsoft seller through the volume-licensing program of choice. **Quote pricing at order time**; do not rely on legacy Open NL prices for SharePoint 2019.
- **Subscription-only.** No perpetual licensing on SE. **Active subscription required** to install and operate SE; expiration disables service.
- **Channels** — EA, MCA-E, CSP, Open Value Subscription. No Web Direct path.
- **[[Project Server|Project Server SE]]** — separate subscription on top of SharePoint Server SE; same channel options.
- **Office Online Server** — separately licensed (Office Online Server license required for OOS deployment). OOS is in maintenance mode but still licensable.
- **License notes** — see [[SharePoint Server]] (license) for SKU-specific guidance, edition selection logic, and CAL math.

## Where it surfaces

- **Central Administration (CA)** — the browser-based farm admin console; the daily driver for SP admins.
- **SharePoint Management Shell (PowerShell module)** — required for many advanced operations; SE shipped the SP cmdlets as a **PowerShell module** rather than a snap-in (improvement over prior versions). Note: still **Windows PowerShell only**; not compatible with PowerShell 7.x.
- **PSConfig.exe** — command-line configuration tool; used for farm setup, web app extension, version upgrades.
- **Microsoft Graph connector for SharePoint Server** — the bridge to [[Microsoft Search]] / [[Microsoft 365 Copilot]] cloud-side; respects on-prem ACLs.
- **OWStimer.exe (SharePoint Timer Service)** — runs scheduled jobs (search crawls, profile sync, key rotation, EoS notifications).
- **IIS** — every SP web application runs in IIS; SE supports HTTP/2 and QUIC except where Negotiate / NTLM auth forces fallback to HTTP/1.1.
- **SharePoint Designer 2013** — last supported designer client; still works against SP Server but is unsupported for new development. Modern customizations live in **[[Power Apps]] / [[Power Automate]] hybrid integration** (in connected farms) or **SPFx**.
- **Windows Server Update Services / Microsoft Update / Configuration Manager** — feature update + security update delivery channels.

## Recommended companions

- **[[Windows Server]]** — required host OS (2019 / 2022 / 2025).
- **[[SQL Server]]** — required back-end. Standard is sufficient for most farms; Enterprise + Always On AGs for cross-DC HA / read-scale.
- **[[Active Directory]]** — required forest backbone for Windows / Claims authentication.
- **[[SharePoint Online]]** — the canonical cloud destination; hybrid topology with the on-prem farm is the bridge during migration projects.
- **[[Microsoft Graph Connectors]]** — federate SP Server content into [[Microsoft Search]] + [[Microsoft 365 Copilot]] without migrating the content. The most modern hybrid pattern.
- **[[Microsoft Entra ID]]** — OIDC 1.0 modern auth provider in SE; replaces AD FS for many customers.
- **[[Exchange Server]]** — companion on-prem productivity stack; document attachments in OWA can render via SharePoint Server document links when both are deployed.
- **Office Online Server** — browser document viewing / co-authoring; in maintenance mode but still required for some scenarios.
- **[[Microsoft Purview]]** — Sensitivity Labels, DLP, retention apply to hybrid SharePoint with appropriate configuration; pure-on-prem SP has the legacy on-box compliance feature set.
- **[[Azure Virtual Machines]]** — supported SP Server SE host environment; Azure-hosted SP farms are common during migration projects.
- **[[Azure Hybrid Benefit]]** — applies to underlying [[Windows Server]] and [[SQL Server]] licenses on Azure VMs, not to SharePoint itself.

## VAR positioning

- **The 2026 reality: July 14 2026 is the forced-decision date.** SharePoint 2016 and 2019 both reach extended end of support **July 14, 2026** — eight years after 2016 first shipped, six after 2019. **There is no paid ESU program for SharePoint Server.** Customers running 2016 or 2019 face three choices: (1) migrate content to [[SharePoint Online]]; (2) database-attach upgrade to SharePoint Server SE; (3) run unsupported. Door 3 is unacceptable for any regulated or audit-bearing organization. **Every SP-on-prem conversation in 2026 is a forced-decision conversation.**
- **Push to SharePoint Online wherever residency / regulation allows.** Microsoft is steering every SharePoint customer cloud-ward with even more directness than for Exchange. The cloud math wins on TCO for almost all mid-market customers — no servers, no SQL, no Distributed Cache, no patching, integrated [[Microsoft Search]] / [[Microsoft 365 Copilot]] / [[Microsoft Syntex]] / [[Microsoft Purview]]. SharePoint Online is the answer for greenfield and for customers without a hard residency / sovereignty / air-gap requirement.
- **SharePoint Server SE is the answer for customers who genuinely cannot move content to the cloud.** Sovereign / regulated environments with data-residency mandates, air-gapped networks, customers with deep full-trust farm-solution dependencies that don't trivially port. **Don't quote SE reflexively for "we want on-prem"** — verify the actual constraint first; many "we need on-prem" requests dissolve under scrutiny.
- **The Graph connector is the new "lightweight hybrid" pattern.** Customers with on-prem SP content who want it discoverable in M365 Search / Copilot now have a low-friction path: install the [[Microsoft Graph Connectors|Microsoft Graph connector for SharePoint Server]] (added in SE November 2024 build), federate the index, leave the content where it is. **Quote the Graph connector as a separate workstream** in any Copilot-rollout-with-on-prem-SharePoint conversation — it's often the difference between "Copilot only sees half our content" and "Copilot sees everything."
- **Database-attach upgrade is the standard migration path for SP 2016 / 2019 → SE.** Detach content databases from the source farm, attach to the target SE farm, run the upgrade procedure. **Service applications, full-trust farm solutions, custom code, taxonomies, and BCS connections all need re-validation per content database.** Quote the migration as a services engagement — the license / subscription is the small line item; the project is the big one.
- **Migration to SharePoint Online has more friction than migration to Exchange Online.** Exchange migration is largely automated (MRS + HCW handle 99% of mailbox moves). SharePoint migration involves content remediation: full-trust farm solutions don't port; legacy InfoPath / SharePoint Designer workflows don't port; custom site definitions need to be rewritten as SPFx; URL structure changes; permissions models need re-validation. **Always quote a SharePoint cloud migration as a multi-month services engagement**, not a tool run.
- **SharePoint Migration Tool, Migration Manager, and Mover.io are Microsoft's free migration tooling.** SMT for small farms / individual content; Migration Manager for larger / federated migrations; Mover.io for cross-cloud migrations into M365. Third-party tools (ShareGate, Quest Migration Manager, Metalogix) compete with bigger feature sets on schema mapping, automated taxonomy reconciliation, content reorganization, and reporting. **Quote third-party tooling for any large or schema-complex migration**; quote Microsoft's free tools for small / clean migrations.
- **CAL math is invisible and frequently miscounted.** Every user or device with SP access requires a SharePoint CAL on top of the server license — and Enterprise CAL is additive on top of Standard CAL for users needing Excel Services / BCS / etc. **M365 / O365 enterprise SKUs include SharePoint Online (cloud CAL equivalent), but do NOT include SharePoint Server CALs.** A hybrid customer with 200 on-prem SharePoint users still needs 200 SharePoint Server Standard CALs. Reconcile CAL counts during any SharePoint licensing review.
- **Excel Services, BCS, and PerformancePoint require Enterprise CAL.** Customers using Excel Services for browser-rendered Excel workbooks, Business Connectivity Services for line-of-business data integration in SP lists, or PerformancePoint dashboards need Enterprise CAL on top of Standard CAL. **Verify Enterprise feature usage before downgrading to Standard CAL** during a renewal — pulling Enterprise CAL on a farm that uses BCS breaks the BCS-backed lists.
- **Office Online Server is in maintenance mode — plan for it.** OOS provides browser document viewing / co-authoring inside SP Server document libraries. Microsoft has stated no future OOS versions are planned beyond the current build. **Customers staying on-prem indefinitely should plan for OOS retirement** — likely via migration to [[SharePoint Online]] (which has cloud Office for the web included) or by reducing dependence on browser-based co-authoring (forcing client-side Office). SE 25H1's "create new files in client apps without OOS" is a step in that direction.
- **[[Project Server|Project Server SE]] is a separate decision.** Customers running on-prem PWA need Project Server SE alongside SharePoint Server SE. **Microsoft's cloud destination for PPM is [[Microsoft Planner]] (Plan 3 / Plan 5, formerly Project for the Web)** — and Project Online itself retires September 30, 2026. On-prem PPM continues only on Project Server SE; customers with deep PPM customization face a worse migration than baseline SP customers — the cloud successor has narrower capabilities than on-prem Project Server's 2010-era enterprise PPM feature set.
- **Subscription billing for SharePoint is a real change in cash-flow shape.** Customers who bought perpetual SharePoint + SA in the 2010s are accustomed to a 3-year true-up cycle. SE's subscription model is annual / monthly, more predictable, and cumulatively more expensive over a 5+ year horizon. **Set expectations early** — "SharePoint Server is now a subscription, like Microsoft 365" is the framing.
- **Competitive landscape:**
  - **[[SharePoint Online]] (Microsoft, cloud)** — the dominant migration destination. Same product team, same data model — the easiest competitive answer to any SP Server inquiry is "have you considered moving content to SharePoint Online?"
  - **Confluence (Atlassian Cloud / Data Center)** — the primary enterprise-knowledge / wiki competitor. Strong with developer-led organizations and customers running Atlassian Jira. SharePoint wins where the customer has a Microsoft 365 commitment; Confluence wins where the customer is Atlassian-shop or where wiki / structured-knowledge use cases dominate over document management.
  - **Google Workspace (Drive / Sites)** — the Google-shop competitor. Re-platforming from SharePoint to Workspace is a major project; rare in Microsoft-shop accounts but real in greenfield startups, education, nonprofit.
  - **Notion / Box / Dropbox Business / file-sharing-only platforms** — credible only when the customer's actual need is document-storage-and-share, not the broader site / list / lifecycle / search / governance stack SharePoint provides. Customers who think they need SharePoint but actually need a file share are common; the right answer for them is often Box or [[OneDrive for Business]] alone, not SharePoint.
  - **Egnyte / Box / Citrix ShareFile (on-prem-aware document collaboration)** — niche competitors for hybrid / regulated customers wanting on-prem document residency without the SharePoint operational footprint. Don't have SP's site / list / search / governance breadth.
- **Position vs SharePoint Online:** for the overwhelming majority of customers, SharePoint Online wins on TCO, security posture, feature velocity (Copilot grounding, Syntex, Stream, Loop, Power Platform integration), and operational simplicity. **SharePoint Server SE wins only when residency / sovereignty / regulatory constraints make the cloud path unworkable, or when full-trust farm-solution dependencies make the migration project uneconomical** — that is a small and shrinking customer set in 2026.

## Related

- [[SharePoint Online]] — the cloud counterpart and the canonical migration destination
- [[Windows Server]] — required host OS (2019 / 2022 / 2025)
- [[SQL Server]] — required back-end database engine; Standard or Enterprise depending on HA topology
- [[Active Directory]] — required forest backbone for Windows / Claims authentication
- [[Microsoft Graph Connectors]] — federate SP Server content into [[Microsoft Search]] + [[Microsoft 365 Copilot]]
- [[Microsoft Search]] — cloud search surface that can index SP Server content via Graph connector or Cloud Hybrid Search
- [[Microsoft Entra ID]] — OIDC modern auth provider (added in SE)
- [[OneDrive for Business]] — personal document storage; the cloud counterpart to on-prem My Sites
- [[Microsoft Purview]] — DLP, retention, Sensitivity Labels for hybrid SharePoint
- [[Exchange Server]] — companion on-prem productivity platform; same Modern Lifecycle / SE shape
- [[Azure Virtual Machines]] — supported SP Server SE host environment
- [[Azure Hybrid Benefit]] — applies to underlying [[Windows Server]] / [[SQL Server]] licenses on Azure VMs

## External links

- [SharePoint Server documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/sharepoint/sharepoint-server)
- [SharePoint Server Subscription Edition product info](https://www.microsoft.com/microsoft-365/sharepoint/sharepoint-server-subscription-edition)
- [What's new in SharePoint Server SE (initial release)](https://learn.microsoft.com/en-us/sharepoint/what-s-new/new-and-improved-features-in-sharepoint-server-subscription-edition)
- [SharePoint Server SE Version 25H1](https://learn.microsoft.com/en-us/sharepoint/what-s-new/new-and-improved-features-in-sharepoint-server-subscription-edition-25h1-release)
- [SharePoint Server SE Version 24H2](https://learn.microsoft.com/en-us/sharepoint/what-s-new/new-and-improved-features-in-sharepoint-server-subscription-edition-24h2-release)
- [SharePoint Server SE servicing policy](https://learn.microsoft.com/en-us/sharepoint/product-servicing-policy/updated-product-servicing-policy-for-sharepoint-server-se)
- [SharePoint Server 2019 lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/sharepoint-server-2019)
- [SharePoint Server 2016 lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/sharepoint-server-2016)
- [Upgrade to SharePoint Server SE](https://learn.microsoft.com/en-us/sharepoint/upgrade-and-update/upgrade-to-sharepoint-server-subscription-edition)
- [Microsoft Graph connector for SharePoint Server](https://learn.microsoft.com/en-us/microsoftsearch/sharepoint-server-connector)
