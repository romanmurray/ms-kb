---
type: product
suite: Server
category: communications
status: retired
pillars: [Office-365]
deployment-model: [on-prem, hybrid]
aliases: [Skype for Business Server 2019, Skype for Business Server 2015, Lync Server, Lync Server 2013, Microsoft Lync, SfB Server, SfB Server SE, Skype for Business Server Subscription Edition]
related:
  - "[[Microsoft Teams]]"
  - "[[Teams Phone]]"
  - "[[Exchange Server]]"
  - "[[Windows Server]]"
  - "[[Active Directory]]"
  - "[[Microsoft Outlook]]"
  - "[[Microsoft Configuration Manager]]"
  - "[[Microsoft Entra ID]]"
tags: [product, server, on-prem, retired, communications]
url: https://learn.microsoft.com/en-us/lifecycle/products/skype-for-business-server-2019
---

# Skype for Business Server

> ⚠️ **Skype for Business Server 2019 reached end of support October 14, 2025 — already past.** Customers running SfB Server 2019 in 2026 are on an unsupported platform. Microsoft's primary direction is **migrate to [[Microsoft Teams]] + [[Teams Phone]]**. A niche bridge SKU exists — **Skype for Business Server Subscription Edition (SfB SE)**, GA July 1 2025 under the Modern Lifecycle Policy — for customers who need extended on-prem hybrid voice continuity during a Teams migration, but it's installable only as an **in-place upgrade from SfB Server 2019 RTM** and is not positioned as a long-term destination.

## What it is

Skype for Business Server (and its predecessor Lync Server) was Microsoft's **on-prem unified-communications platform** — instant messaging, presence, voice, video, conferencing, and PSTN integration with Enterprise Voice. Large enterprises with strict on-prem voice policies, heavy line-of-business telephony integration (call centers, response groups, SBC peering), or regulatory holdouts ran SfB Server alongside [[Exchange Server]]. Hybrid deployments with [[Microsoft Teams]] were the dominant migration shape during 2018-2024 — SfB on-prem for voice while moving chat / meetings to Teams.

Microsoft's stated direction has been **cloud-first since 2017**: Skype for Business Online retired July 31 2021 (Microsoft pushed all online tenants to Teams), and every on-prem release since SfB Server 2019 has been positioned as a bridge for organizations not yet ready to retire on-prem UC entirely. SE's subscription-only model + greenfield-blocked install reinforce that — Microsoft is no longer investing in SfB on-prem as a long-term platform.

### Releases and lifecycle

| Release | GA | Mainstream end | Extended end | Status |
|---|---|---|---|---|
| **Skype for Business Server Subscription Edition (SE)** | Jul 1 2025 | n/a — Modern Lifecycle Policy | n/a | **Current bridge SKU.** RTM build 7.0.2046.810. **In-place upgrade from SfB Server 2019 RTM only** — no greenfield install path. Subscription-only via volume licensing; CUs delivered under continuous-update model. Bridge-not-destination positioning. |
| **Skype for Business Server 2019** | Oct 22 2018 | Jan 9 2024 | **Oct 14 2025** | **Out of support** as of Oct 14 2025. In-place upgrade path to SE from RTM. No paid ESU program. |
| **Skype for Business Server 2015** | May 1 2015 | Apr 13 2021 | Oct 14 2025 | **Out of support** as of Oct 14 2025. **No direct upgrade to SE** — must legacy-side-by-side migrate to 2019 first, or to Teams directly. |
| **Lync Server 2013** | Feb 26 2013 | Apr 10 2018 | **Apr 11 2023** | Retired. The 2015-rebrand-to-Skype-for-Business renamed the client and added Skype-style UI; Lync-branded server installs are now several years past extended end. |
| **Lync Server 2010 / OCS 2007 R2 / OCS 2007 / LCS** | retired | retired | retired | Retired; any deployment is unsupported. |

**The 2026 lifecycle reality:** SfB Server 2015 and 2019 both hit extended end of support together on **October 14, 2025** — the same day as [[Exchange Server]] 2016 / 2019. Customers still running either in 2026 are operating an unsupported platform receiving no security updates, with no paid ESU program for SfB. Migration to **[[Microsoft Teams]] + [[Teams Phone]]** is the only fully-supported destination — SfB SE is a transitional bridge, not a "stay on-prem" answer.

### Subscription Edition specifics

- **In-place upgrade only.** SfB SE installs by upgrading an existing SfB Server 2019 RTM deployment in-place. **Greenfield installs are not supported** — a customer with no existing SfB 2019 cannot stand up SE on a fresh server.
- **Subscription-only.** No perpetual licensing. Active subscription required to install and operate; license expiration disables service.
- **Modern Lifecycle Policy.** No fixed end-of-support date for the product overall; each CU is supported for ~1 year after release.
- **Same architecture as 2019.** SE preserves the SfB 2019 topology (Front End / Edge / Mediation / Persistent Chat removed since 2019) — it is fundamentally a renamed and re-licensed continuation of the 2019 codebase, not a new product.
- **Hybrid voice continuity.** The primary use case is **extended on-prem hybrid voice during a multi-year Teams migration** — customers with deeply embedded SBC peering, response groups, or CCE deployments who need 1-3 more years to fully migrate to [[Teams Phone]].

## Architecture and deployment

SfB Server is a multi-role, pool-based on-prem platform. Standard deployments span several server roles, typically arranged across a perimeter network and an internal corporate network.

- **Operating systems** — **Windows Server 2019** (SfB Server 2019 + SE). Older releases ran on Windows Server 2012 R2 / 2016. SE inherits 2019's OS support matrix; **Windows Server 2022 / 2025 are not in the SE supportability matrix** — verify with Microsoft before any host upgrade.
- **Active Directory** — SfB depends on a writable [[Active Directory]] forest. Schema extension via `Setup /PrepareSchema` and `/PrepareDomain` is required for every major version + select CUs.
- **Database** — **SQL Server back-end** (Standard or Enterprise) for the Central Management Store and Front End databases. Most deployments use a SQL mirror or AlwaysOn Availability Group for HA. **Express Edition** is supported for very small Standard Edition deployments only.
- **Front End pool** — the primary application role. Hosts user registration, IM/presence, conferencing (web / voice / video), application services, and Mediation co-located in Standard Edition. **Pools** scale out across 2-12 Front End servers with load balancing for HA.
- **Edge Server** — perimeter-network role, **not domain-joined**, typically deployed in the DMZ with public-facing IPs for the Access Edge / Web Conferencing Edge / A/V Edge services. Required for federation, external user access, and remote-user signin without VPN.
- **Mediation Server** — gateway between SfB's SIP signaling and PSTN telephony (SBC, IP-PBX, or direct SIP trunk). **Co-located on Front End** in most deployments; **standalone Mediation pools** for high-volume voice (large call centers).
- **Director (optional)** — pre-authentication and traffic-routing role for very large deployments; pre-validates user credentials before forwarding to a Front End pool. Most modern deployments skip this and run authentication directly on the Front End.
- **Office Web Apps Server / Office Online Server** — required companion for PowerPoint sharing in conferences. **Office Online Server is itself in maintenance mode** with no future versions planned.
- **Reverse Proxy** — required for external client access to web services (autodiscover, address book, web ticket, conference simple URLs). Microsoft ARR / IIS ARR, F5, KEMP, A10, or third-party reverse proxy.
- **Persistent Chat** — multi-room persistent chat role; **removed in SfB Server 2019**. Customers who relied on Persistent Chat were migrated to **[[Microsoft Teams]] channels** as the supported successor (Teams was the only Microsoft persistent-chat option from 2019 onward).
- **Topology** — defined in **Topology Builder** (a separate Windows admin tool); the topology is published to the Central Management Store and replicated to all servers. **Topology changes always require Topology Builder + publish** — no GUI / PowerShell-only path for major topology edits.
- **High availability** — Front End pools run **N+1** with automatic failover within a pool; SQL back-end via mirroring or AlwaysOn AG; Edge / Mediation pools via DNS load balancing or hardware load balancer.
- **Disaster recovery** — **paired pools** across two sites with failover orchestrated by `Invoke-CsManagementServerFailover`. RPO depends on SQL replication topology; RTO is typically minutes to an hour for orchestrated failover.
- **Hybrid voice with Teams** — the **dominant 2024-2026 deployment shape**: SfB Server on-prem for PSTN connectivity (existing SBCs / Direct Routing trunks), Teams in the cloud for chat / meetings / presence, with users moved one cohort at a time from SfB-homed to Teams-homed via `Move-CsUser -Target sipfed.online.lync.com`. **Hybrid is the bridge, not the destination** — fully on-prem SfB-only deployments are increasingly rare in 2026.
- **Patching** — SfB CUs were released roughly twice a year through the 2019 line; SE inherits a continuous-update cadence under Modern Lifecycle Policy. **Out-of-band security updates** apply when CVEs warrant.

## Where it surfaces

- **Skype for Business client (Windows / Mac)** — the legacy desktop client; runs against on-prem SfB Server. **Microsoft 365 Apps for enterprise** stopped shipping the SfB client by default in 2024; admins can still install it via the Office Deployment Tool against on-prem SfB. **Lync 2013 client** is still in the field for very legacy deployments — long out of support.
- **Skype for Business mobile (iOS / Android)** — published in app stores; connects to on-prem SfB or SfB Online (the latter retired July 31 2021). Mobile clients targeting cloud-only must move to the [[Microsoft Teams]] mobile app.
- **Skype for Business Server Control Panel** — Silverlight-based browser admin console (the Silverlight dependency is itself a reason customers cite for migration urgency — Silverlight reached end of support October 12, 2021).
- **Skype for Business Server Management Shell** — PowerShell-based admin shell. Required for many operations not exposed in Control Panel (e.g., topology imports, voice route updates, complex policy management). The daily driver for SfB admins.
- **Topology Builder** — Windows desktop tool; the canonical place to define and publish topology changes (pool additions, role additions, federation routes).
- **Snooper / Lync Logging Tool** — the diagnostic and log-analysis utility for SIP / SDP / RTCP traces. Familiar to anyone who has troubleshot SfB voice issues.
- **Edge / Reverse Proxy administrative surfaces** — IIS / ARR, F5, KEMP admin UIs depending on the reverse proxy in use.
- **Office Online Server admin surface** — for PowerPoint conference sharing.
- **Outlook integration** — calendar-driven meeting scheduling via the **Skype for Business meeting add-in for Outlook**; presence integration with [[Microsoft Outlook]] desktop.
- **Microsoft Configuration Manager / WSUS** — CU and SU delivery channels for SfB Server hosts; some shops apply via [[Microsoft Configuration Manager]].
- **Skype for Business Server Health Reports / monitoring** — built-in reporting on call quality (CQD), media diagnostics, and conference attendance. **Replaced in cloud by [[Microsoft Teams]] Call Quality Dashboard** — the same telemetry shape, hosted by Microsoft.

## Recommended companions

Most "companions" here are the **migration destinations** — Microsoft has not invested in new on-prem companions for SfB since the 2019 release.

- **[[Microsoft Teams]] + [[Teams Phone]]** — the canonical successor. Cloud-delivered chat, meetings, and PSTN voice. **[[Teams Phone]] license** ($10 / user / month, verified 2026-04-27) replaces SfB Enterprise Voice; **Calling Plan, Operator Connect, or Direct Routing** replaces SBC peering. The destination Microsoft pushes for every SfB conversation in 2026.
- **[[Windows Server]]** — required host OS (2019 for SfB Server 2019 + SE). **Server upgrade to 2022 / 2025 is not supported** for SfB SE without explicit Microsoft guidance; verify the supportability matrix at deployment time.
- **[[Active Directory]]** — required forest backbone for user identity; SfB schema extension is mandatory for every major version.
- **[[Exchange Server]]** — historical companion for Unified Messaging voicemail (the on-prem voicemail destination for SfB Enterprise Voice). **Exchange Server SE removed Unified Messaging entirely** — customers with on-prem voicemail dependencies must move to **Cloud Voicemail in [[Microsoft Teams]]** or to a third-party voicemail platform. The combined Exchange + SfB on-prem UC stack is effectively retired.
- **SQL Server** — required back-end for the Central Management Store and Front End databases.
- **Office Online Server** — required for PowerPoint sharing in conferences. Itself in maintenance mode (no future versions planned by Microsoft).
- **[[Microsoft Outlook]]** — calendar-driven SfB meeting scheduling via the SfB meeting add-in.
- **Existing SBCs / IP-PBXs** — SfB Mediation Server peers with on-prem SBCs (AudioCodes, Ribbon / Sonus, Cisco CUBE, Avaya SBCE) for PSTN connectivity. **The same SBCs almost always carry forward into [[Teams Phone]] Direct Routing or Operator Connect** during migration — customers preserve their carrier contracts and SBC investments.
- **CCE (Cloud Connector Edition)** — historical hybrid-voice appliance that provided PSTN connectivity for SfB Online tenants while leveraging on-prem SBCs. **Retired** alongside SfB Online. Customers running CCE migrate to **Direct Routing** or **Operator Connect** with [[Teams Phone]].

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Skype for Business Server** (this note) | On-prem unified-communications platform | [[Microsoft Teams]] | Teams is the **cloud successor** that replaced both SfB Server (on-prem) and SfB Online (retired July 31 2021). Same vendor, different architectures, different admin tooling, different licensing model. **Teams Phone replaces SfB Enterprise Voice**, not SfB Server itself — they live in different deployment models. |
| **Skype for Business Server SE** | Subscription-licensed continuation of SfB Server 2019 codebase | "New on-prem SfB version" | **Bridge SKU, not a renewed platform.** In-place upgrade from SfB 2019 RTM only — no greenfield install path. Modern Lifecycle Policy + subscription-only billing. Microsoft has not signaled long-term investment in on-prem UC; SE exists to keep regulated / migration-anchored customers supported during multi-year Teams migrations. |
| **Skype for Business Online** | Cloud SfB tenant service | SfB Server (on-prem) | **Retired July 31, 2021.** All SfB Online tenants were force-migrated to Teams ahead of that date. SfB Online does not exist in 2026; do not confuse "we're on Skype for Business" (which usually means on-prem SfB Server in 2026) with the long-retired cloud service. |
| **Lync Server / Lync Online** | Predecessor branding (2010-2015) | SfB Server | Lync Server 2013 was rebranded to **Skype for Business Server 2015** in May 2015 — same product family, new client UI styled after consumer Skype. **Lync 2013 reached end of support April 11, 2023**; any Lync-branded server in 2026 is years past extended end. The naming history is "OCS → Lync → Skype for Business → Teams." |
| **Skype (consumer)** | Consumer P2P voice / video / messaging app | Skype for Business | **Different product entirely.** Consumer Skype (Skype for Mac / Windows / mobile) is built on a different protocol and architecture; it never federated cleanly with SfB Server. **Microsoft retired consumer Skype on May 5, 2025**, redirecting users to the free tier of [[Microsoft Teams]]. |
| **[[Microsoft Teams]]** | Cloud collaboration platform — chat, meetings, channels, voice | SfB Server (replaced) | Teams is the **destination** for every SfB migration in 2026. Different protocol surface, different admin tooling, different client. **Hybrid Teams + SfB Server** was the dominant 2018-2024 migration shape, with users moved cohort-by-cohort from SfB-homed to Teams-homed. |
| **[[Teams Phone]]** | Cloud PSTN voice license for [[Microsoft Teams]] | SfB Server Enterprise Voice | Teams Phone is the **license** ($10 / user / month) that adds PSTN calling capability to a Teams user. **Replaces SfB Enterprise Voice** functionally but lives in a different architecture: no on-prem Mediation pool, no on-prem topology — Microsoft hosts the calling plane. PSTN connectivity options: **Microsoft Calling Plan** (Microsoft-provided number + minutes), **Operator Connect** (carrier-managed SBC, customer keeps existing carrier contract), or **Direct Routing** (customer-managed SBC, customer keeps existing SBC + carrier). |
| **SBCs / IP-PBXs (on-prem voice gateways)** | Session Border Controllers and traditional PBXs | SfB Server Mediation Server | SBCs are **the gateway hardware** between the SIP / RTP world and the PSTN world (carrier circuits, ISDN PRI, SIP trunks). SfB Mediation Server peers with SBCs; **the same SBCs carry forward into Teams Phone Direct Routing**. Replacing SfB does not require replacing SBCs. |
| **CCE (Cloud Connector Edition)** | Historical hybrid-voice appliance for SfB Online | SfB Server | **Retired** alongside SfB Online. CCE was a SkypeOps-managed appliance that gave SfB Online tenants on-prem PSTN connectivity. CCE customers migrated to **Direct Routing** or **Operator Connect** with [[Teams Phone]]. |

**Rule of thumb:** SfB Server is **the on-prem product nearing end-of-line**; Teams + Teams Phone is **the cloud successor**; SfB SE is **a transitional bridge for customers who can't migrate fully to Teams in the immediate term**. Every SfB-on-prem conversation in 2026 is fundamentally a migration conversation — there is no "stay where you are" answer.

## Customer guidance

- **Don't quote SfB Server for new builds** — even the SE edition is greenfield-blocked (in-place upgrade only). Net-new UC quotes go to [[Microsoft Teams]] + [[Teams Phone]].
- **Customers still running SfB Server 2019 (or 2015) in 2026 are unsupported.** End of extended support was **October 14, 2025**. The migration imperative is real and overdue — security vulnerabilities discovered after that date will not be patched. Migration project is the right next conversation, and it is overdue, not "upcoming."
- **SfB Server SE is a transition tool, not a destination.** Position it for customers with **specific blockers to Teams migration** (regulatory on-prem voice mandates, deeply integrated line-of-business telephony, mid-migration estates needing 1-2 more years of hybrid voice). Don't quote SfB SE as a "renewed on-prem UC platform" — Microsoft has not signaled long-term investment; SE is bridge-only.
- **Hybrid voice with Teams is the typical migration shape.** Customers with significant SfB telephony complexity (response groups, CCE, SBC fleets) typically migrate to **Teams + Direct Routing** (existing SBCs continue to peer) or **Teams + Operator Connect** (carrier-managed SBC). Reuse of existing carrier contracts and SBC investments is real; the migration is workable.
- **Lync Server (the legacy name pre-2015) is fully retired.** Lync Server 2013 ended extended support April 11, 2023. No customer should be running Lync in 2026; if they are, that's an immediate-priority migration.
- **Skype for Business Online is gone, and consumer Skype is gone.** SfB Online retired July 31, 2021; consumer Skype retired May 5, 2025. The Skype brand exists in 2026 only as **SfB Server / SfB SE on-prem** — and that line is being wound down. Sales conversations should use the SfB-on-prem framing, not generic "Skype" language.
- **Coordinate with the [[Exchange Server]] migration.** Exchange 2016 / 2019 reached end of support **the same day** as SfB 2015 / 2019 (Oct 14 2025). Customers running both Exchange + SfB on-prem face a coordinated forced-decision migration. Microsoft's destination for both is the cloud — [[Exchange Online]] + [[Microsoft Teams]] + [[Teams Phone]] — and the projects can frequently share migration tooling, identity work (Entra Connect), and services scope.
- **Office Online Server dependency is a quiet upgrade blocker.** PowerPoint sharing in SfB conferences requires Office Online Server, which is itself in maintenance mode. Customers who want to stay on SfB SE for a few more years should expect the Office Online Server companion to age out before SE does.
- **Persistent Chat customers were already migrated.** SfB Server 2019 removed Persistent Chat; the supported successor is **[[Microsoft Teams]] channels**. Customers running 2015 or earlier with active Persistent Chat workloads need a Teams migration as part of any 2026 planning — there is no on-prem Persistent Chat path forward.
- **Competitive landscape:** SfB Server in 2026 has effectively no peer competitors — the on-prem-UC category has consolidated around **[[Microsoft Teams]] (cloud), Cisco Webex (cloud + on-prem CUCM legacy), Zoom (cloud), and Google Meet (cloud)**. Customers evaluating "what replaces SfB" almost always end up in Teams (Microsoft-shop incumbents), occasionally in Webex (Cisco-shop estates with deep CUCM history), rarely in Zoom or Meet for full UC-replacement scope.
- **Subscription billing for SfB SE is a real change in cash-flow shape.** Customers who bought perpetual SfB Server + SA in the 2010s are accustomed to a 3-year true-up cycle. SE's subscription model is annual / monthly, more predictable, and cumulatively more expensive over a 5+ year horizon than perpetual + SA was. **Set expectations early** — "SfB Server is now a subscription, like Microsoft 365" is the framing.

## Related

- [[Microsoft Teams]] — the cloud successor and canonical migration destination
- [[Teams Phone]] — the cloud PSTN voice license that replaces SfB Enterprise Voice
- [[Exchange Server]] — companion on-prem messaging platform; same-day end-of-support reality (Oct 14 2025); coordinated migration scope
- [[Windows Server]] — required host OS (2019 for SfB Server 2019 + SE)
- [[Active Directory]] — required forest backbone; SfB schema extension is mandatory
- [[Microsoft Outlook]] — calendar-driven meeting scheduling via the SfB meeting add-in
- [[Microsoft Configuration Manager]] — common patch-delivery channel for SfB Server hosts
- [[Microsoft Entra ID]] — Entra Connect identity sync for hybrid-voice migration topologies

## External links

- [Skype for Business Server 2019 lifecycle (Microsoft Learn)](https://learn.microsoft.com/en-us/lifecycle/products/skype-for-business-server-2019)
- [Skype for Business Server Subscription Edition lifecycle (Microsoft Learn)](https://learn.microsoft.com/en-us/lifecycle/products/skype-for-business-server-subscription-edition)
- [Skype for Business Server roadmap update (Microsoft Tech Community)](https://techcommunity.microsoft.com/t5/skype-for-business-blog/skype-for-business-server-roadmap-update/ba-p/4170884)
- [Migrate from Skype for Business to Teams (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/upgrade-to-teams-on-prem-overview)
- [Skype for Business Server documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/skypeforbusiness/)
- [Plan your hybrid SfB + Teams deployment (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/hybrid-configure-with-skype-for-business)
