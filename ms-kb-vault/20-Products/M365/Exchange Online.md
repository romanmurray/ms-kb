---
type: product
suite: M365
category: productivity
pillars: [Office-365]
deployment-model: [cloud]
in-skus: [M365-Business-Basic, M365-F3, O365-E1, O365-F3]
aliases: [EXO, Exchange]
part-of:
  - "[[Microsoft 365]]"
provides:
  - "[[Email and calendaring]]"
  - "[[Exchange Online Protection]]"
  - "[[Shared Mailboxes]]"
  - "[[Resource Mailboxes]]"
  - "[[Mailbox Auditing]]"
  - "[[Litigation Hold]]"
  - "[[In-Place Archive]]"
included-in:
  - "[[Exchange Online Plan 1]]"
  - "[[Exchange Online Plan 2]]"
  - "[[Office 365 E1]]"
  - "[[Office 365 E3]]"
  - "[[Office 365 E5]]"
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 Business Standard|Standard]]"
  - "[[Microsoft 365 Business Premium|Premium]]"
  - "[[Microsoft 365 F1]]"
  - "[[Microsoft 365 F3]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
related:
  - "[[Microsoft Defender for Office 365 P1]]"
  - "[[Microsoft Defender for Office 365 P2]]"
  - "[[Microsoft Teams]]"
  - "[[Microsoft Outlook]]"
  - "[[Microsoft Purview]]"
tags: [product, m365, email]
url: https://learn.microsoft.com/en-us/exchange/exchange-online
---

# Exchange Online

> Cloud-hosted business email and calendaring. The most-deployed M365 workload — every commercial M365 SKU except F1 includes a mailbox.

## What it is

Microsoft's hosted [[Exchange Server]]. Provides mailboxes, calendaring, contacts, anti-spam baseline ([[Exchange Online Protection]]), and shared/resource mailboxes. Sold standalone as Plan 1 / Plan 2 / Kiosk and bundled into nearly every [[Microsoft 365]] / [[Office 365]] commercial SKU.

## Tier comparison

| Tier | Mailbox | Archive | Litigation Hold | DLP | Standalone $/u/mo | Bundled in |
|------|---------|---------|-----------------|-----|-------------------|------------|
| **Kiosk** | 2 GB | — | — | — | ~$2.50 | [[Microsoft 365 F3]] (2 GB mailbox) |
| **Plan 1** | 50 GB | EOA add-on | — | — | $4 | [[Office 365 E1]], [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard\|Standard]] / [[Microsoft 365 Business Premium\|Premium]] |
| **Plan 2** | 100 GB | included (auto-expanding to 1.5 TB) | included | included | $8 | [[Office 365 E3]] / [[Office 365 E5\|E5]], [[Microsoft 365 E3]] / [[Microsoft 365 E5\|E5]] / [[Microsoft 365 E7\|E7]] |

[[Microsoft 365 F1]] does **not** include any [[Exchange Online]] mailbox — F1 users typically rely on shared/resource mailboxes via co-workers.

## Part of

- ⬆ Suite: [[Microsoft 365]]

## Provides these features

- [[Email and calendaring]]
- [[Exchange Online Protection]] (anti-spam/anti-malware baseline; included in every EXO mailbox)
- [[Shared Mailboxes]] (≤50 GB, no license required)
- [[Resource Mailboxes]] (rooms, equipment; no license required)
- [[Mailbox Auditing]]
- [[Litigation Hold]] (Plan 2+)
- [[In-Place Archive]] (Plan 2+; auto-expanding to 1.5 TB)

## Included in licenses

- 🎫 [[Exchange Online Plan 1]] (50 GB)
- 🎫 [[Exchange Online Plan 2]] (100 GB + archive + hold + DLP)
- 🎫 [[Office 365 E1]] / [[Office 365 E3]] / [[Office 365 E5]]
- 🎫 [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard|Standard]] / [[Microsoft 365 Business Premium|Premium]]
- 🎫 [[Microsoft 365 F1]] (no mailbox) / [[Microsoft 365 F3]] (2 GB Kiosk-tier mailbox)
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]]

## Common add-ons

- [[Microsoft Defender for Office 365 P1]] — phish + malware sandboxing on top of EOP baseline. Bundled into M365 E3/E5 and Office 365 E3 as of July 1, 2026.
- [[Microsoft Defender for Office 365 P2]] — adds threat investigation, automated response, attack simulation training. Already bundled in M365 E5.
- **Exchange Online Archiving (EOA)** — see below.

## Exchange Online Archiving (EOA)

EOA ships in two flavors that customers regularly conflate:

- **Exchange Online Archiving for Exchange Online** (~$3/u/mo add-on) — adds an unlimited / auto-expanding archive mailbox to an [[Exchange Online Plan 1]] user. **Included** in Plan 2 / Office 365 E3+ / M365 E3+, so don't double-buy.
- **Exchange Online Archiving for Exchange Server** (~$3/u/mo add-on) — adds a cloud archive for an on-prem [[Exchange Server]] mailbox; useful for hybrid customers who haven't migrated mailbox-of-record to the cloud yet. Enterprise CAL Suite SA customers as of November 30, 2014 have rights to this.

## Hybrid Exchange direction

Microsoft is steering customers off long-running hybrid configurations toward cloud-only mailboxes:

- **Cross-tenant mailbox migration** (MRS-based, GA) is now the supported path for M&A / divestiture scenarios, replacing what previously required full hybrid.
- **Modern Hybrid** (Hybrid Agent) replaces classic Hybrid Configuration Wizard topology for tenants that still need hybrid for free/busy or migration tail. Treat hybrid as transitional, not strategic.
- **[[Exchange Server]] SE** (GA July 1 2025) is in-place-upgrade-only from Exchange 2019; new Exchange Server installs aren't a supported greenfield path. Customers running Exchange 2016/2019 reach end-of-support October 14, 2025.

## Compliance & journaling

- **Native journaling** to a third-party archive (Smarsh, Global Relay, etc.) is still supported, but Microsoft's strategic direction for new compliance / supervision / archiving deployments is **[[Microsoft Purview Communication Compliance]]** (in-tenant policies, no third-party journal target). New deployments default to Purview; legacy journaling remains supported for existing third-party archive contracts.
- **[[Litigation Hold]]** + **[[In-Place Archive]]** + **[[Microsoft Purview eDiscovery]]** is the cloud-native compliance stack and is preferred over journal-to-3P-archive for net-new requirements.

## Automation surface

- **Microsoft Graph (Mail / Calendar / Contacts APIs)** — modern programmatic surface. Required for new automation; replaces deprecated Exchange Web Services (EWS) for net-new development.
- **Power Automate** — connectors for "Send email V2," "When a new email arrives," calendar events, shared-mailbox flows. The most common low-code mailbox automation surface.
- **Exchange Online PowerShell V3** — admin automation (mailbox provisioning, retention, audit search). Modern auth required; basic auth was retired in 2022–2023.

## Integrates with

- [[Microsoft Teams]] (calendar, meetings, group-mailbox-backed channels)
- [[Microsoft Outlook]] (the primary client; commercial Outlook scenarios assume an EXO mailbox)
- [[Microsoft Purview]] (DLP, eDiscovery, Communication Compliance, retention)
- [[Microsoft Defender for Office 365 P1]] / [[Microsoft Defender for Office 365 P2]] (premium email security)

## Talking points

- F1 has no mailbox — frontline customers expecting full email on F1 are buying the wrong tier.
- Resource mailboxes (rooms, equipment) and shared mailboxes ≤50 GB don't need a license — common cost saver.
- Native journaling is still alive but no longer the strategic direction; new compliance work goes to [[Microsoft Purview Communication Compliance]].
- EOA-for-Exchange-Online is a real $3 add-on for Plan 1 customers wanting unlimited archive — but Plan 2 / E3+ already includes it; double-buying is a common quote error.
- Hybrid is transitional, not a long-term posture. Cross-tenant migration (MRS) covers most M&A scenarios that used to require it.
- EWS is deprecated for new development — point custom automation at Microsoft Graph.

## Not the same as

- **[[Exchange Server]]** — the on-premises product. EXO is the hosted version; the codebase is shared but the licensing, lifecycle, and feature timing differ.
- **Outlook.com** — Microsoft's consumer email service; not the same SLA, identity, or tenant boundary as commercial Exchange Online.
- **[[Microsoft Defender for Office 365 P1]]** — premium email security on top of EXO. EOP is the baseline included with every EXO mailbox; MDO P1 is the add-on layer.

## External links

- [Exchange Online service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-service-description/exchange-online-service-description)
- [Exchange Online docs](https://learn.microsoft.com/en-us/exchange/exchange-online)
- [Cross-tenant mailbox migration](https://learn.microsoft.com/en-us/microsoft-365/enterprise/cross-tenant-mailbox-migration)
