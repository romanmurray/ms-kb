---
type: license
suite: Server
sku-family: Exchange Server
billing: subscription
aliases: [Exchange Server SE, Exchange Server Subscription Edition, Exchange Server Standard, Exchange Server Enterprise, Exchange Standard CAL, Exchange Enterprise CAL, Exchange CAL]
includes-products:
  - "[[Exchange Server]]"
compatible-addons:
  - "[[Exchange Online]]"
  - "[[Microsoft Defender for Office 365]]"
  - "[[Microsoft Purview]]"
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Entra ID P1|P1]]"
  - "[[Microsoft Entra ID P2|P2]]"
best-for-roles:
  - "[[IT Administrator]]"
step-up:
  - "[[Exchange Online]]"
tags: [license, server, on-prem, exchange]
url: https://www.microsoft.com/licensing/product-licensing/exchange-server
---

# Exchange Server

> The on-prem [[Exchange Server]] license — **subscription-only** since the GA of Exchange Server Subscription Edition (SE) on July 1 2025. Two licensable parts: **Server license** (Standard or Enterprise edition, one per Mailbox / Edge Transport server) and **CALs** (Standard or Enterprise, per user or per device, additive). **Microsoft does not publish list pricing for Exchange Server SE** — pricing is contracted via VAR / Microsoft seller through EA / MCA-E / CSP / Open Value Subscription. Active subscription is required to install or operate SE; expiration disables service. The free-hybrid-key program that let customers run a single Exchange 2019 server free of charge for hybrid management ended with Exchange Server 2019 — there is no free SE hybrid SKU. Microsoft's positioning is unambiguous: every new Exchange engagement should default to [[Exchange Online]] unless residency / sovereignty / regulatory constraints force on-prem.

**Pricing:** Microsoft does not publish list pricing for Exchange Server SE. Quote at order time through your VAR / Microsoft seller via EA, MCA-E, CSP, or Open Value Subscription. **Do not rely on legacy Open NL prices for Exchange 2019** — they are not applicable to SE.
**Billing model:** subscription (annual or monthly through CSP); active subscription required to install and operate. No perpetual SE license; the perpetual line ended with Exchange Server 2019.
**Channels:** CSP/NCE, MPSA, EA (+EAS, SCE), MCA-E, OVOVS (Open Value Subscription only — SE is not perpetual). **No Web Direct path.** Not orderable through the Microsoft 365 admin center. Per Product Terms April 2026 — sales-closed programs (OL, S/S+) do not carry SE since SE released July 2025, after those programs closed to new business.
**Editions:**
- **Server** — Standard (5 mailbox databases per server) or Enterprise (up to 100 mailbox databases per server). Same edition split as legacy Exchange Server 2019.
- **CALs** — Standard (basic mailbox + calendaring) or Enterprise (adds In-Place Archive entitlement, In-Place Hold, advanced Outlook protection, built-in DLP). **Enterprise CAL is additive on top of Standard CAL** — both are required for users needing Enterprise features.
**Editions of Exchange Server in support:** Exchange Server SE only. **Exchange Server 2016 and 2019 reached end of support October 14, 2025** — there is no paid ESU program for Exchange. Customers running 2016 / 2019 in 2026 are on an unsupported, unpatched platform.

## VAR positioning

- **There is no "stay on Exchange 2019" answer in 2026.** Both Exchange 2016 and 2019 hit extended end of support **October 14, 2025**. There is no paid ESU program. Customers still on 2016 / 2019 are operating an unsupported, unpatched mail platform — a security and compliance liability. **Every Exchange-on-prem conversation in 2026 is a forced-decision conversation.** Options: (1) migrate mailboxes to [[Exchange Online]] and retire on-prem; (2) upgrade to Exchange Server SE and stay on-prem; (3) hybrid — keep one SE server for management while moving mailboxes to the cloud over time.
- **Push to [[Exchange Online]] wherever residency / regulation allows.** Exchange Online wins on TCO, security posture, feature velocity, and operational simplicity for almost all mid-market customers. The decision tree: residency / sovereignty / regulatory mandate that explicitly forbids cloud mail → Exchange Server SE. No such mandate → Exchange Online or hybrid. **Don't quote SE reflexively for "we want on-prem"** — verify the actual constraint first.
- **Subscription is the new normal — set expectations early.** Customers who bought perpetual Exchange + SA in the 2010s are accustomed to a 3-year true-up cycle. SE's subscription model is annual / monthly, more predictable, and cumulatively more expensive over a 5+ year horizon. **The framing: "Exchange Server is now a subscription, like Microsoft 365."** Customers who push back on this should hear the alternative: Exchange Online, which is also subscription.
- **Server-license edition selection: Enterprise unless the customer is genuinely small.** Standard caps at 5 mailbox databases per server — fine for the smallest Exchange installs, but most production deployments exceed that quickly when factoring in DAG configurations and database segmentation. **Quote Enterprise as the default**; quote Standard only for explicitly small (<5 database) deployments where the customer is rate-limited by per-database mailbox count or cost-sensitive enough that the Standard / Enterprise delta moves the deal.
- **CAL edition matters more than server edition.** Standard CAL covers the basics (mailbox, calendar, contacts, OWA, ActiveSync, basic Outlook). Enterprise CAL adds **In-Place Archive entitlement** (large secondary mailbox for retention), **In-Place Hold** (legal hold on mailboxes), **advanced Outlook protection** (Information Rights Management against on-prem AD RMS), and **built-in DLP** (policy-driven mail content inspection). **A customer using In-Place Archive or eDiscovery / hold needs Enterprise CAL on those users** — verify usage before downgrading to Standard CAL on a renewal. Common audit finding: customers with In-Place Hold configured but not enough Enterprise CALs purchased.
- **CAL math is invisible and frequently miscounted.** Every user or device with mailbox access requires an Exchange Server CAL — even in hybrid topology. **[[Exchange Online]] does NOT include Exchange Server CALs.** A hybrid customer with 200 on-prem mailboxes still needs 200 Exchange Server Standard CALs (and Enterprise CALs if they use In-Place Archive / Hold). M365 / O365 enterprise SKUs satisfy the cloud-mailbox CAL equivalent but not the on-prem CAL — these are separate licenses on separate contracts.
- **The free-hybrid-key program is over.** Customers who ran a single Exchange 2019 server "free for hybrid management" can no longer get that license on SE. **Two paths:** (1) eliminate the on-prem Exchange dependency entirely (move all recipient management to [[Microsoft Entra ID]] + [[Exchange Online]]; remove on-prem AD-coupled mail-enabled objects via tools like Microsoft's recipient management module for Exchange Online); (2) buy an SE subscription for the hybrid management server. **Path 1 is preferable when achievable** — the customer eliminates a perpetual liability. Many smaller customers can get there.
- **Hybrid topology pays Exchange + M365 / O365 separately.** Hybrid is a deployment shape, not a discount. A customer with 500 mailboxes split 200 on-prem + 300 cloud pays 200 SE Server CALs (plus 1+ Server licenses for the on-prem servers and an SE subscription) AND 300 [[Microsoft 365 E3]] (or appropriate cloud SKU) subscriptions. **There is no "hybrid CAL" or "hybrid SKU" that covers both.**
- **Public Folder migrations are slow and painful.** Customers with deep Public Folder dependencies often delay cloud migration for years. **The supported cloud destination is [[Exchange Online]]'s hosted Public Folders**, not M365 Groups or [[Microsoft Teams]] channels. Quote a Public Folder migration as its own subproject inside any Exchange-to-cloud migration deal. Customers asking "can we just move our Public Folders to Teams?" need the conversation about the access-model differences before committing to that path.
- **Exchange has a chronic CVE burden — the security operational cost is real.** Exchange Server has been the source of major industry CVEs (HAFNIUM / ProxyLogon 2021, ProxyShell 2021, ProxyNotShell 2022, repeated pattern through 2024). **Position the security operational cost honestly** — running on-prem Exchange means a mature patch management process, frequent out-of-band security updates, and the Emergency Mitigation Service. Customers minimizing Exchange exposure (cloud-only, or hybrid with one tightly-monitored server) carry less CVE risk. Microsoft has explicitly framed cloud migration as a security improvement.
- **Don't quote Exchange Server SE for greenfield mail.** Greenfield customers should start in [[Exchange Online]] — there is no scenario in 2026 where a customer with no existing on-prem Exchange would benefit from installing SE rather than starting in the cloud. Even sovereign / regulated customers with hard on-prem requirements should evaluate **Microsoft 365 Government Cloud** (GCC, GCC High, DoD) before defaulting to Exchange Server SE.
- **Skype for Business Server EOL parallel.** SfB Server 2019 reached end of support **October 14 2025** — same day as Exchange 2016 / 2019. Customers running both Exchange + SfB on-prem (the legacy Microsoft UC stack) face a coordinated migration. Microsoft's destination is [[Microsoft Teams]] + [[Microsoft Teams Phone]] + Cloud Voicemail; SfB Server has no successor on-prem product. **Quote Exchange + SfB migrations together** when both are in the customer environment.
- **Competitive landscape:**
  - **[[Exchange Online]] (Microsoft, cloud)** — the dominant migration destination and the framing for almost every Exchange Server SE conversation. "Have you considered moving to Exchange Online?" is the right opening question on every SE deal.
  - **Google Workspace (Gmail / Calendar)** — primary cloud competitor for net-new mail platforms. Re-platforming from Exchange to Workspace is a major project; rare in Microsoft-shop accounts but real in greenfield startups, education, nonprofit.
  - **Self-hosted open-source mail (Postfix + Dovecot, Zimbra, Mailcow)** — credible only at small-team scale or in cost-extreme scenarios. No enterprise calendar / GAL / DLP / eDiscovery story comparable to Exchange + Purview.
  - **Hosted Exchange providers (third-party Exchange-as-a-service)** — declining segment; most have transitioned customers to Microsoft 365 reseller models. Not a meaningful competitor for SE.

## Step-up paths

- ⬆ [[Exchange Online]] — the canonical cloud destination. **Migrate mailboxes via Mailbox Replication Service (MRS) over HTTPS** in either cloud-pull or hybrid-push mode through the Hybrid Configuration Wizard. **Quote the migration as a services engagement** — the cloud subscription is the small line item; the migration project (mailbox cutover, public folder migration, mail flow re-routing, OAuth / federation setup, retention policy reapplication) is the big one. Customers staying on hybrid pay both Exchange Server SE and Exchange Online during the overlap period.

## Compatible add-ons

- 🎫 [[Exchange Online]] — pairs with on-prem Exchange Server SE in hybrid topology. **Sold separately**; no license discount for hybrid. Standalone Exchange Online Plan 1 / Plan 2 subscriptions, or included in [[Office 365 E1]] / [[Office 365 E3|E3]] / [[Office 365 E5|E5]] / [[Microsoft 365 E3|M365]] enterprise SKUs.
- 🎫 [[Microsoft Defender for Office 365]] — phishing / malware / Safe Links / Safe Attachments. Covers cloud-routed mail in hybrid; on-prem mail flow via Exchange Online Protection routing or third-party perimeter gets equivalent coverage. **Plan 1** for protection-only; **Plan 2** adds investigation, hunting, attack simulation training.
- 🎫 [[Microsoft Purview]] — DLP, retention, eDiscovery, Communication Compliance, Sensitivity Labels for hybrid Exchange (with appropriate configuration). **Pure-on-prem Exchange has the legacy on-box compliance feature set** (In-Place Hold, on-box DLP, retention tags) but lacks the Purview-integrated cross-workload story. Most Purview value lights up in hybrid.
- 🎫 [[Microsoft Entra ID]] / [[Microsoft Entra ID P1|P1]] / [[Microsoft Entra ID P2|P2]] — when in hybrid, Entra Connect synchronizes on-prem identities to the cloud directory; mail-enabled objects get cloud routing addresses. P1 unlocks Conditional Access, P2 adds Privileged Identity Management and Identity Protection. **All meaningful hybrid Exchange deployments need at least Entra ID Free or P1**; cloud admins typically need P2.
- 🎫 Third-party perimeter mail security (Mimecast, Proofpoint, Cisco IronPort, etc.) — common on-prem Edge replacement for organizations with established third-party mail-flow vendors. Routes inbound + outbound around the on-prem Edge Transport / Exchange Online Protection.

## Includes (products)

- [[Exchange Server]] — the on-prem messaging platform itself: Mailbox role, Edge Transport role, Exchange Admin Center, Exchange Management Shell, MAPI/HTTP, Exchange Web Services, Active Sync, SMTP, IMAP, POP, Outlook on the web (OWA).

## Includes (key features)

**Server license includes:**

- **Mailbox role** — database engine (ESE), transport service, client access services (HTTP, POP, IMAP, SMTP, MAPI/HTTP), content indexing, modern asynchronous search infrastructure (rebuilt for SE).
- **Edge Transport role** — perimeter SMTP relay with anti-spam / anti-malware filtering, transport rules, address rewriting; deployed in DMZ outside the AD forest.
- **Database Availability Groups (DAGs)** — Exchange's native HA model: 2-16 Mailbox servers replicating mailbox database copies with automatic failover via DAG witness server.
- **Hybrid Configuration Wizard (HCW) support** — cloud-app-based wizard to wire on-prem Exchange to Exchange Online (shared namespace, free/busy, mail flow, MRS migration endpoints).
- **Outlook on the web (OWA)** — browser client; replaces "Outlook Web App" naming.
- **Modern auth (OAuth 2.0) for pure on-prem** via ADFS as STS — added in SE; no longer requires hybrid configuration to enable modern auth.
- **TLS 1.3 by default** on Windows Server 2022 / 2025; legacy DES / 3DES / RC2 / RC4 / MD5 disabled by default.
- **Windows Extended Protection** enabled by default.
- **Exchange Emergency Mitigation Service (EM service)** — auto-applies Microsoft-published mitigations to limit blast radius of newly-disclosed vulnerabilities.
- **Compliance Search (PowerShell)** — search across unlimited mailboxes simultaneously; supplements legacy In-Place eDiscovery.
- **DocParser content inspection** — replaces legacy Oracle Outside In Technology; broader supported file types for DLP / transport rules.
- **Email Address Internationalization (EAI)** — non-English-character addresses route natively.
- **Modern hardware support** — up to 256 GB memory, 48 CPU cores per Mailbox server.

**Standard CAL adds (on top of bare server-access right):**

- Mailbox + calendaring + contacts.
- Outlook on the web (OWA) access.
- ActiveSync mobile client access.
- Outlook for Windows / Mac / iOS / Android.
- Standard mail-flow rules (transport rules without DLP).
- Free / busy publishing.
- Resource mailboxes (rooms, equipment) — included; no separate license required for rooms / equipment up to 50 GB.

**Enterprise CAL adds (on top of Standard CAL):**

- **In-Place Archive entitlement** — large secondary archive mailbox for retention; not the same as Microsoft 365 In-Place Archive (cloud), but the on-prem equivalent.
- **In-Place Hold** — legal hold on mailboxes; mailbox-level or item-level hold for litigation / compliance.
- **Advanced Outlook protection** — Information Rights Management (IRM) integration with on-prem AD RMS for outbound mail protection.
- **Built-in DLP** — policy-driven mail content inspection with sensitive-info-type pattern matching (credit card, SSN, etc.); the on-prem analog of Exchange Online's DLP.
- **Mailbox journaling** — per-mailbox or per-distribution-list journaling to a designated journal mailbox.

### What's NOT in any Exchange Server SE CAL

- **Unified Messaging** — removed from SE entirely. Customers with UM dependencies move to Microsoft Teams Phone + Cloud Voicemail.
- **Exchange Online mailboxes** — these require separate Exchange Online Plan 1 / Plan 2 subscriptions or M365 / O365 SKUs.
- **Microsoft Defender for Office 365 threat protection** — separately licensed (P1 or P2 add-ons, or included in M365 E5 / Security E5).
- **Microsoft Purview cross-workload compliance** — separately licensed; most Purview features require M365 / O365 base subscriptions.
- **Cloud-grade anti-spam beyond Edge Transport** — sophisticated anti-spam / anti-phishing typically requires Exchange Online Protection (cloud route) or a third-party perimeter.

## Best for

- Roles: [[IT Administrator]]
- Workload patterns: hybrid topology with [[Exchange Online]] for migration projects (the dominant 2026 deployment shape); regulated / sovereign / air-gapped on-prem mail; data-residency-mandated environments where mailboxes cannot move to the cloud; large customer-owned mail-flow estates with deep on-prem dependencies (third-party perimeter, custom transport agents, on-prem journaling); legacy Public-Folder-heavy organizations during multi-year migration.
- Customer profiles: defense, intelligence, certain healthcare and financial verticals with hard on-prem mandates; air-gapped / classified networks; customers with active full-trust transport agents or on-prem custom mail-flow integrations; mid-to-large enterprises in extended migration projects keeping a single on-prem Exchange server for hybrid management and recipient sync.

## External links

- [Exchange Server licensing (Microsoft volume licensing)](https://www.microsoft.com/licensing/product-licensing/exchange-server)
- [Exchange Server SE lifecycle (Microsoft Learn)](https://learn.microsoft.com/en-us/lifecycle/products/exchange-server-subscription-edition)
- [Exchange Server documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/exchange/exchange-server)
- [What's new in Exchange Server SE](https://learn.microsoft.com/en-us/exchange/new-features/new-features)
- [Exchange Server SE supportability matrix](https://learn.microsoft.com/en-us/exchange/plan-and-deploy/supportability-matrix)
- [Upgrading your organization to Exchange Server SE](https://techcommunity.microsoft.com/blog/exchange/upgrading-your-organization-from-current-versions-to-exchange-server-se/4241305)
- [Exchange Server roadmap update (Microsoft Tech Community)](https://techcommunity.microsoft.com/t5/exchange-team-blog/exchange-server-roadmap-update/ba-p/4132742)
