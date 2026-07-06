---
type: product
suite: Server
category: messaging
status: ga
pillars: [Server]
deployment-model: [on-prem, hybrid]
in-skus: [Exchange-Server]
aliases: [Exchange Server SE, Exchange Server Subscription Edition, Exchange 2019, Exchange 2016, Exchange SE, EXS, Microsoft Exchange Server]
related:
  - "[[Exchange Online]]"
  - "[[Windows Server]]"
  - "[[Active Directory]]"
  - "[[Microsoft Outlook]]"
  - "[[Microsoft 365 Apps for enterprise]]"
  - "[[Microsoft Defender for Office 365]]"
  - "[[Microsoft Purview]]"
  - "[[Microsoft Entra ID]]"
  - "[[SharePoint Server]]"
  - "[[Azure Virtual Machines]]"
  - "[[Azure Hybrid Benefit]]"
tags: [product, server, on-prem, exchange]
url: https://learn.microsoft.com/en-us/exchange/exchange-server
---

# Exchange Server

> **Microsoft's on-premises messaging platform** — mailboxes, calendaring, transport, anti-malware, and compliance for organizations that keep mail on customer-controlled infrastructure or in a hybrid topology with [[Exchange Online]]. Current release is **Exchange Server Subscription Edition (SE)**, GA July 1 2025, replacing the perpetual Exchange Server 2016 / 2019 line — both of which reached end of support October 14 2025. SE follows the **Modern Lifecycle Policy**: continuous twice-yearly Cumulative Updates (CUs), no fixed end-of-support date, subscription-only licensing (no perpetual). Two server roles only — **Mailbox** and **Edge Transport**; Unified Messaging is removed. Hybrid topology with Exchange Online via the cloud-based Hybrid Configuration Wizard remains the dominant on-prem deployment shape, with the on-prem server typically reduced to identity / migration / regulatory-residency workloads while mailboxes move to the cloud over time.

## What it is

Exchange Server is the **on-premises** member of the Exchange family — same protocol surface (MAPI, EWS, ActiveSync, SMTP, IMAP, POP) and same admin tooling (Exchange Admin Center, Exchange Management Shell) as Exchange Online, but installed on customer-owned Windows Server hosts and joined to a customer-controlled [[Active Directory]] forest. Customers typically run Exchange Server when they have a regulatory residency requirement, a sovereign-cloud / air-gapped scenario, a long-running hybrid identity dependency on the on-prem **Recipient Management Tools**, or a heavy investment in on-prem mail flow that doesn't trivially port to Exchange Online.

Microsoft's stated direction is **cloud-first**: every Exchange Server release since 2019 has been positioned as a bridge for organizations not yet ready to move all mailboxes to Exchange Online, not as a long-term on-prem-forever destination. SE's introduction of the Modern Lifecycle Policy and subscription-only licensing reinforces that — Microsoft no longer sells perpetual Exchange.

### Releases and lifecycle

| Release | GA | Mainstream end | Extended end | Status |
|---|---|---|---|---|
| **Exchange Server Subscription Edition (SE)** | Jul 1 2025 | n/a — Modern Lifecycle Policy | n/a | **Current.** Continuous twice-yearly CUs; each build supported ~1 year after release per Microsoft's [SE servicing policy](https://learn.microsoft.com/en-us/exchange/new-features/updates). RTM is code-equivalent to Exchange 2019 CU15 except for license, product name, and build number. New features begin with CU1. |
| **Exchange Server 2019** | Oct 22 2018 | Jan 9 2024 | **Oct 14 2025** | **Out of support** as of Oct 14 2025. In-place upgrade path to SE from CU14 / CU15. |
| **Exchange Server 2016** | Oct 1 2015 | Oct 13 2020 | **Oct 14 2025** | **Out of support** as of Oct 14 2025. **No direct upgrade to SE** — must legacy-upgrade through 2019 CU14 / CU15 first, or perform a legacy upgrade directly into a fresh SE deployment with database moves. |
| **Exchange Server 2013** | Jan 9 2013 | Apr 10 2018 | Apr 11 2023 | Retired. Cannot in-place upgrade to SE; must upgrade through 2019 first and fully remove 2013 from the org. |
| **Exchange Server 2010 / 2007 / 2003** | retired | retired | retired | Retired; any deployment is unsupported. |

**The 2026 lifecycle reality:** Exchange 2016 and 2019 hit extended end of support together on **October 14, 2025** — already past at time of writing. Customers still running 2016 or 2019 in 2026 are operating an unsupported platform receiving no security updates, with no paid ESU program for Exchange. **Migration to SE or to [[Exchange Online]] is the only supported path** — there is no "stay where you are and pay extra" option.

### Modern Lifecycle Policy + subscription model

Exchange Server SE is a deliberate departure from the perpetual + Software Assurance model that defined every prior Exchange release. Key changes:

- **No perpetual licensing.** SE is subscription-only — purchased through volume licensing (EA / MCA-E / CSP / Open Value Subscription) with active subscription required to install or run SE.
- **Modern Lifecycle Policy.** No fixed end-of-support date for the product overall. Each individual CU is supported for **~1 year** after its release; running an out-of-support build triggers in-product warnings and disqualifies the deployment from Microsoft Support.
- **Twice-yearly CU cadence.** Microsoft commits to two cumulative updates per year (typically spring + fall); customers must install them to remain on a supported build.
- **Functional parity with the cloud is the design goal.** SE incorporates security, search, transport, and compliance improvements from Exchange Online — the new asynchronous search infrastructure, DocParser-based content inspection, modern auth via ADFS, TLS 1.3 — closing the on-prem-vs-cloud feature gap that grew through the 2016 / 2019 era.

### Server roles

- **Mailbox role** — the database engine, transport service, client access services (HTTP, POP, IMAP, SMTP, MAPI/HTTP), and content indexing. The mandatory role for any Exchange deployment. **All Client Access functions live here in SE** — there's no separate Client Access server role since Exchange 2013.
- **Edge Transport role** — perimeter-network SMTP relay; sits in the DMZ, outside the AD forest, and handles inbound + outbound Internet mail flow with anti-spam / anti-malware filtering and transport rules. Optional but common for organizations that don't have a third-party mail-flow appliance.
- **Unified Messaging (UM)** — **removed from SE** (and from Exchange 2019 onward). Customers with UM dependencies move to **Skype for Business Server** (also EOL) for on-prem voicemail or to **[[Microsoft Teams Phone]] + Cloud Voicemail** in Microsoft 365.

### What's new in Exchange Server SE (vs Exchange 2019 / 2016)

- **Windows Server Core support** — smaller attack surface, faster patching, smaller footprint. Microsoft's recommended install posture for SE.
- **TLS 1.3 by default** when running on Windows Server 2022 or 2025; older protocols (DES, 3DES, RC2, RC4, MD5) and elliptic-curve key exchange disabled by default.
- **Modern authentication (OAuth 2.0) for pure on-prem** via ADFS as security token service — no longer requires hybrid configuration with Exchange Online to enable modern auth on-prem.
- **Windows Extended Protection enabled by default.**
- **Rebuilt search infrastructure** — async, decentralized, faster failovers, indexing of larger files. Same architecture used in Exchange Online, ported to on-prem.
- **DocParser** replaces the legacy Oracle Outside In Technology (OIT) for mail-flow rule content inspection — broader set of supported file types for DLP and transport rules.
- **Modern hardware support** — up to **256 GB memory and 48 CPU cores** per Mailbox server (Exchange 2019 caps at lower thresholds).
- **Compliance Search** (PowerShell-only) — search across unlimited mailboxes simultaneously, no limit on parallel searches; supplements legacy In-Place eDiscovery (still 10,000-mailbox / 2-search cap).
- **Email Address Internationalization (EAI)** — non-English-character addresses route and deliver natively.
- **Calendar Do Not Forward, improved Out of Office, Remove-CalendarEvents cmdlet.**
- **Setup custom-configuration preservation** — Exchange Setup now backs up + restores common config files, removing the manual `web.config` / `EdgeTransport.exe.config` re-application step on CU upgrades.
- **Feature Flighting** — opt-in cloud service that lets admins test rolling out select new features across the on-prem org.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Exchange Server** (this note) | On-prem messaging platform — subscription license, runs on customer-controlled Windows Server hosts | [[Exchange Online]] | Exchange Online is **the cloud service** — Microsoft runs the OS, the Exchange binaries, the DB engine, HA, and patching; customers only configure tenants, mailboxes, and policies. Exchange Server is the **product** that customers install and operate themselves. Same protocols and admin shell, very different operational reality. **In-place migrations from Exchange Server to Exchange Online use the Mailbox Replication Service (MRS) over HTTPS** (cloud-pull or hybrid push). |
| **[[Exchange Online]]** | Cloud-hosted Exchange (PaaS-shape) | Exchange Server | EXO is included in [[Office 365 E1]] / [[Office 365 E3|E3]] / [[Office 365 E5|E5]], all [[Microsoft 365 E3|M365 enterprise]] SKUs, and [[Microsoft 365 Business Basic|M365 Business]]. Mailbox quotas: 50 GB Plan 1, 100 GB Plan 2 + unlimited archive. Customers don't deploy or patch anything — they configure. **The destination Microsoft pushes for net-new and migrating customers.** |
| **Exchange hybrid topology** | Coexistence of Exchange Server + Exchange Online with shared namespace, free/busy, mail flow, unified GAL | Exchange Server (alone) or Exchange Online (alone) | Hybrid is **a deployment shape**, not a separate product. Configured via the cloud-based **Hybrid Configuration Wizard (HCW)**. Standard pattern for migrations: install one Exchange Server SE (or 2019 CU14/15) for hybrid management, move mailboxes to Exchange Online via MRS, optionally retire the on-prem server when the last mailbox leaves (or keep it for management of [[Active Directory]]-synced recipients). |
| **Skype for Business Server** | Legacy on-prem UC platform — IM, presence, PSTN, voicemail | Exchange Server | Different product family. **Skype for Business Server 2019 reached end of support October 14 2025** — same day as Exchange 2016 / 2019. The Microsoft on-prem UC-and-voicemail story is effectively retired; **Teams Phone + Cloud Voicemail** is the cloud successor. Customers running both Exchange + SfB on-prem face a coordinated migration. |
| **[[Microsoft Outlook]]** | Mail/calendar/contacts client | Exchange Server | Outlook is a **client** that connects to either Exchange Server or Exchange Online (or other IMAP / POP / Exchange ActiveSync servers). Same Outlook binary works against both. Don't conflate "we use Outlook" (client) with "we use Exchange Server" (back-end). |
| **Microsoft Office Online Server (OOS)** | On-prem version of the M365 Office Online viewers / co-authoring service | Exchange Server | Separate companion product. Required for browser-based document viewing inside Outlook on the web (OWA) attachments, and for SharePoint Server browser-based co-authoring. **OOS is itself in maintenance mode** — Microsoft has stated no future versions are planned beyond the current build. |
| **POP / IMAP server (third-party)** | Generic mail-protocol servers | Exchange Server | POP / IMAP clients **can** connect to Exchange Server, but Exchange's value is in the rich MAPI / EWS / ActiveSync surface, calendaring, GAL, transport rules, DLP, retention, eDiscovery. Replacing Exchange with a POP / IMAP server is a major capability downgrade. |
| **Public Folders** | Hierarchical shared folder structure for collaboration | Modern Microsoft 365 Groups / Teams channels | Public folders still exist in Exchange SE and are searchable / hold-able via In-Place eDiscovery, but **Microsoft positions M365 Groups, [[Microsoft Teams]] channels, and [[SharePoint Online]] as the modern replacements.** Customers with deep Public Folder dependencies often delay cloud migration; the supported cloud target is Exchange Online's hosted public folders, not a like-for-like move to Groups / Teams. |

**Rule of thumb:** Exchange Server is **the on-prem product**; Exchange Online is **the cloud service**; hybrid is **the bridge between them**. Most customers in 2026 are running hybrid for migration purposes — full on-prem-only Exchange deployments are increasingly rare and concentrated in regulated, sovereign, or air-gapped environments.

## Architecture and deployment

- **Operating systems** — **Windows Server 2019, 2022, or 2025** (Standard or Datacenter); **Server Core install recommended** by Microsoft for SE. Windows Server 2016 supported only for Exchange 2016, which is now out of support.
- **Active Directory** — Exchange depends on a writable [[Active Directory]] forest. Forest functional level: **Windows Server 2016 or 2012 R2**. AD servers must be writable Global Catalog or DC; read-only DCs / GCs are not supported.
- **Schema extension** — every major Exchange release (and many CUs) requires running `Setup /PrepareSchema` and `/PrepareAD`. **Windows Server 2025 Schema Master holders need the November 2025 CU** (KB5068861) before running PrepareAD to avoid AD replication issues — a known landmine for SE deployments alongside fresh Windows Server 2025 forests.
- **Database** — Exchange's own ESE database engine; not SQL Server. Database files live on local storage or attached SAN; Exchange's DAG (Database Availability Group) provides HA via continuous replication of mailbox databases across up to 16 Mailbox servers.
- **High availability** — **Database Availability Groups (DAGs)** are the primary HA pattern: 2-16 Mailbox servers, each holding active or passive copies of mailbox databases, with automatic failover via the DAG witness server. **No Failover Cluster Instances** the way SQL Server does it — DAG is Exchange's native HA model.
- **Network roles** — Mailbox role typically domain-joined inside the firewall; Edge Transport role typically in the perimeter network, **not** domain-joined, with EdgeSync replication of recipient + safelist data over LDAP/SMTP.
- **Mail flow** — Inbound mail flow either via Edge Transport, a third-party perimeter appliance (Mimecast, Proofpoint, Cisco IronPort), or Exchange Online Protection in a hybrid setup. Outbound similarly.
- **Hybrid Configuration Wizard (HCW)** — cloud-based application (downloaded fresh on each run), wires up shared namespace / free-busy / mail-flow / migration-endpoint between on-prem Exchange and Exchange Online. **The standard tool for setting up + maintaining hybrid Exchange.** Not a one-time configuration — re-run when the topology changes.
- **Modern Auth on-prem** — OAuth 2.0 against ADFS as STS (no Exchange Online required). Replaces NTLM / Kerberos for client connections; Outlook 2016+ and Outlook for iOS/Android support modern auth natively.
- **Patching** — twice-yearly CUs (H1 + H2 cadence); plus security updates released out-of-band (often urgent — Exchange has a long history of high-severity CVEs). **Exchange Emergency Mitigation Service (EM service)** auto-applies temporary mitigations to limit blast radius before a customer can apply the formal CU.

## Licensing and prerequisites

Exchange Server SE uses a **subscription-only licensing model** purchased through Microsoft volume licensing programs.

- **Server license** — one Server license per Mailbox or Edge Transport server. Two SKUs: **Standard** (5 mailbox databases per server) and **Enterprise** (up to 100 mailbox databases per server). The same edition split as legacy Exchange Server 2019.
- **CALs** — every user or device accessing Exchange requires an Exchange CAL. Two SKUs: **Standard CAL** (basic mailbox + calendaring) and **Enterprise CAL** (adds Unified Messaging — though UM is removed from SE; In-Place Archive; In-Place Hold; advanced Outlook protection; built-in DLP). **Enterprise CAL is additive — purchased on top of a Standard CAL**, not as a replacement.
- **Subscription-only.** No perpetual licensing on SE. **Active subscription is required to install and operate SE** — license expiration disables service.
- **Channels** — EA, MCA-E, CSP, Open Value Subscription. **No Web Direct path**; SE is not orderable through the Microsoft 365 admin center.
- **No public MSRP.** Microsoft does not publish list pricing for Exchange Server SE — pricing is contracted via VAR / Microsoft seller through the volume-licensing program of choice. **Quote pricing at order time**; do not rely on legacy Open NL prices for Exchange 2019, which are no longer applicable.
- **Hybrid Configuration Wizard hybrid licenses** — Microsoft historically provided **free hybrid Exchange Server licenses** for organizations running Exchange Online whose only on-prem Exchange dependency was hybrid management. **The free-hybrid-key program ended with Exchange Server 2019** — there is no free Exchange Server SE hybrid license. Customers who kept a single Exchange 2019 hybrid server free of charge now need to either retire the on-prem dependency entirely (move all recipient management to Microsoft 365 / [[Microsoft Entra ID]]) or pay for an SE subscription.
- **Exchange Online does NOT include Exchange Server CALs or Server licenses.** A customer running Exchange Online for cloud mailboxes plus Exchange Server SE for on-prem mailboxes pays both separately. Hybrid topology doesn't get a license discount; it gets a topology config.
- **License notes** — see [[Exchange Server]] (license) for SKU-specific guidance, edition selection logic, and CAL math.

## Where it surfaces

- **Exchange Admin Center (EAC)** — browser-based admin console. The daily driver for Exchange admins on SE.
- **Exchange Management Shell (EMS)** — PowerShell-based admin shell. Required for many operations not exposed in EAC (e.g., DAG management, complex mail-flow rules, Compliance Search).
- **Active Directory Users and Computers (`dsa.msc`)** — recipient creation when AD-driven; Exchange-aware admins can also use EMS / EAC.
- **Outlook on the web (OWA)** — browser client; replaces "Outlook Web App" naming from Exchange 2010 / earlier.
- **Outlook for Windows / Mac / iOS / Android** — supports SE: Microsoft 365 Apps for enterprise, Outlook 2024 / 2021 / 2019 / 2016, Outlook for iOS / Android.
- **Hybrid Configuration Wizard** — cloud-app, downloaded fresh per run.
- **MAPI over HTTP** — default Outlook ↔ Exchange transport (replaces the older Outlook Anywhere / RPC-over-HTTP).
- **PowerShell remoting** — `Connect-ExchangeServer` and the EXS module; admin scripting and automation surface.
- **Windows Server Update Services / Microsoft Update** — CU and SU delivery channels; some shops apply via [[Microsoft Configuration Manager]].
- **Exchange Server Health Checker script** — Microsoft-published PowerShell tool; the de facto pre-install / post-install health check.

## Recommended companions

- **[[Windows Server]]** — required host OS (2019 / 2022 / 2025; Server Core recommended for SE).
- **[[Active Directory]]** — required forest backbone for recipient identity.
- **[[Exchange Online]]** — the canonical cloud destination; hybrid topology with the on-prem server is the standard 2026 deployment shape during multi-year migration projects.
- **[[Microsoft Defender for Office 365]]** — when in hybrid, MDO P1 / P2 covers cloud-routed mail; on-prem mail flow needs a third-party perimeter or [[Exchange Online Protection]]-routed flow to get cloud-grade phishing / malware protection.
- **[[Microsoft Purview]]** — Purview eDiscovery, Communication Compliance, DLP, retention, and Sensitivity Labels apply to hybrid Exchange (with appropriate configuration). Pure-on-prem Exchange has the legacy on-box compliance feature set (In-Place Hold, DLP, retention tags) but lacks the Purview-integrated cross-workload story.
- **[[Microsoft Outlook]]** — supported clients listed under Where it surfaces.
- **[[Microsoft Entra ID]]** — when in hybrid, Entra Connect synchronizes on-prem identities to the cloud directory; mail-enabled objects get cloud routing addresses.
- **[[Azure Hybrid Benefit]]** — applies to the **[[Windows Server]]** licenses underneath Exchange Server hosts in Azure VMs, not to Exchange itself. There is no Exchange-specific AHB.
- **[[Azure Virtual Machines]]** — Exchange Server SE is supported on Azure VMs (subject to Microsoft's Exchange-on-Azure-VMs guidance — the I/O profile of Exchange databases needs careful storage selection).

## VAR positioning

- **The 2026 reality: there is no "stay on Exchange 2019" answer.** Exchange 2016 and 2019 both reached end of support **October 14, 2025**. There is no paid ESU program for Exchange. Customers still on 2016 / 2019 in 2026 are operating an unsupported, unpatched mail platform — a security and compliance liability. **Every Exchange-on-prem conversation in 2026 is a forced-decision conversation.** The options are: (1) migrate mailboxes to Exchange Online and retire on-prem; (2) upgrade to Exchange Server SE and stay on-prem; (3) hybrid — keep one SE server for management and move mailboxes to the cloud over time. Door 4 (do nothing) is not on the menu.
- **Push to Exchange Online wherever residency / sovereignty / regulation allows.** Microsoft is steering every Exchange customer cloud-ward. The cloud math wins on TCO for almost all mid-market customers — no servers, no patching, no DAG operations, no schema extensions, no Outlook update churn, integrated [[Microsoft Defender for Office 365]] / [[Microsoft Purview]]. Exchange Online is the answer for greenfield and for customers without a hard residency / sovereignty / air-gap requirement.
- **Exchange Server SE is the answer for customers who genuinely cannot move mailboxes to the cloud.** Sovereign / regulated environments (defense, intelligence, certain healthcare and financial verticals with data-residency mandates), air-gapped networks, and organizations with regulatory bars on cloud-hosted email. **Don't quote SE reflexively for "we want on-prem"** — verify the actual residency / sovereignty / regulatory requirement first; many "we need on-prem" requests dissolve under scrutiny.
- **Hybrid is the dominant migration deployment shape.** Standard pattern: install one Exchange Server SE (or carry forward an Exchange 2019 hybrid server temporarily, accepting that 2019 is out of support), run HCW, batch-migrate mailboxes to Exchange Online via MRS over months or years, retire on-prem when the last mailbox leaves. **Quote the migration as a services engagement** — not a software purchase. The license / subscription is the small line item; the project is the big one.
- **The free-hybrid-key program is over.** Customers who ran a single Exchange 2019 server "free for hybrid management" can no longer get that license on SE — Exchange Server SE has no free-hybrid SKU. Two paths: (1) eliminate the on-prem Exchange dependency entirely (move all recipient management to Entra ID + Exchange Online; remove on-prem AD-coupled mail-enabled objects); (2) buy SE for the hybrid management server. **Path 1 is preferable when achievable** — the customer eliminates a perpetual liability.
- **CAL math is invisible and frequently miscounted.** Every user or device with mailbox access requires an Exchange CAL on top of the server license. M365 / O365 enterprise SKUs include Exchange Online (cloud CAL equivalent), but **Exchange Online does not include Exchange Server CALs** — a hybrid customer with 200 on-prem mailboxes still needs 200 Exchange Server Standard CALs (and Enterprise CALs if they use In-Place Archive / In-Place Hold / advanced features). Reconcile CAL counts during any Exchange licensing review.
- **Exchange has a chronic CVE burden.** Exchange Server has been the source of major industry CVEs (HAFNIUM / ProxyLogon 2021, ProxyShell 2021, ProxyNotShell 2022, repeated pattern through 2024). **Position the security operational cost honestly** — running on-prem Exchange means a mature patch management process, frequent out-of-band security updates, and the Emergency Mitigation Service. Customers minimizing Exchange exposure (cloud-only, or hybrid with one tightly-monitored server) carry less CVE risk.
- **Don't quote Exchange Server SE for greenfield mail.** Greenfield customers should start in [[Exchange Online]] — there is no scenario in 2026 where a customer with no existing on-prem Exchange would benefit from installing SE rather than starting in the cloud. Even sovereign / regulated customers with hard on-prem requirements should evaluate **Microsoft 365 Government Cloud** (GCC, GCC High, DoD) before defaulting to Exchange Server SE.
- **Skype for Business Server is the parallel forced-decision.** SfB Server 2019 reached end of support **October 14 2025** — same day as Exchange 2016 / 2019. Customers running Exchange + SfB together on-prem (the legacy Microsoft UC stack) face a coordinated migration. Microsoft's destination is **[[Microsoft Teams]] + [[Microsoft Teams Phone]] + Cloud Voicemail**; SfB Server has no successor on-prem product.
- **Public Folder migrations are slow and painful.** Customers with deep Public Folder dependencies often delay cloud migration for years. The supported cloud destination is **Exchange Online's hosted Public Folders** (not a like-for-like move to M365 Groups or Teams channels — those have different access models). Quote a Public Folder migration as its own subproject inside any Exchange-to-cloud migration deal.
- **Subscription billing for Exchange is a real change in cash-flow shape.** Customers who bought perpetual Exchange + SA in the 2010s are accustomed to a 3-year true-up cycle. SE's subscription model is annual / monthly, more predictable, and cumulatively more expensive over a 5+ year horizon than perpetual + SA was. **Set expectations early** — "Exchange Server is now a subscription, like Microsoft 365" is the framing.
- **Competitive landscape:**
  - **Exchange Online (Microsoft, cloud)** — the dominant migration destination. Same product team, same protocols, same admin tooling — the easiest competitive answer to any Exchange Server inquiry is "have you considered moving to Exchange Online?"
  - **Google Workspace (Gmail / Calendar)** — the primary cloud competitor for net-new mail platforms. Re-platforming from Exchange to Workspace is a major project (different protocols, different admin model, different client tooling); rare in Microsoft-shop accounts but real in greenfield startups and education / nonprofit segments.
  - **Self-hosted open-source mail (Postfix + Dovecot, Zimbra, Mailcow, Mailu)** — credible only at small-team scale or in cost-extreme scenarios. No enterprise calendar / GAL / DLP / eDiscovery story comparable to Exchange + Purview.
  - **Hosted Exchange providers (third-party Exchange-as-a-service)** — declining segment; most have transitioned customers to Microsoft 365 reseller models. Not a meaningful Exchange Server SE competitor for on-prem deployments.
- **Position vs Exchange Online:** for the overwhelming majority of customers, Exchange Online wins on TCO, security posture, feature velocity, and operational simplicity. **Exchange Server SE wins only when residency / sovereignty / regulatory constraints make the cloud path unworkable** — that is a small and shrinking customer set in 2026.

## Related

- [[Exchange Online]] — the cloud counterpart and the canonical migration destination
- [[Windows Server]] — required host OS (2019 / 2022 / 2025; Server Core recommended)
- [[Active Directory]] — required forest backbone; Exchange depends on writable AD
- [[Microsoft Outlook]] — primary client; supported across Windows, Mac, iOS, Android
- [[Microsoft 365 Apps for enterprise]] — supported Outlook delivery channel
- [[Microsoft Defender for Office 365]] — phishing / malware / Safe Links / Safe Attachments protection in hybrid
- [[Microsoft Purview]] — DLP, retention, eDiscovery, Communication Compliance for hybrid Exchange
- [[Microsoft Entra ID]] — Entra Connect for hybrid identity sync; modern auth via ADFS for pure-on-prem
- [[SharePoint Server]] — companion on-prem productivity platform; integrates for Outlook-on-the-web file rendering and OneDrive document links
- [[Azure Virtual Machines]] — supported Exchange Server SE host environment
- [[Azure Hybrid Benefit]] — applies to underlying Windows Server licenses on Azure VMs

## External links

- [Exchange Server documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/exchange/exchange-server)
- [What's new in Exchange Server SE](https://learn.microsoft.com/en-us/exchange/new-features/new-features)
- [Exchange Server SE supportability matrix](https://learn.microsoft.com/en-us/exchange/plan-and-deploy/supportability-matrix)
- [Exchange Server SE lifecycle (Microsoft Learn)](https://learn.microsoft.com/en-us/lifecycle/products/exchange-server-subscription-edition)
- [Exchange Server 2019 lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/exchange-server-2019)
- [Exchange Server 2016 lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/exchange-server-2016)
- [Exchange Server roadmap update (Microsoft Tech Community)](https://techcommunity.microsoft.com/t5/exchange-team-blog/exchange-server-roadmap-update/ba-p/4132742)
- [Upgrading your organization to Exchange Server SE](https://techcommunity.microsoft.com/blog/exchange/upgrading-your-organization-from-current-versions-to-exchange-server-se/4241305)
- [Exchange Server licensing (Microsoft volume licensing)](https://www.microsoft.com/licensing/product-licensing/exchange-server)
