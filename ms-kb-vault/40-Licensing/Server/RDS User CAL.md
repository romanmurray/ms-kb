---
type: license
suite: Server
sku-family: Remote Desktop Services
price-usd: 153.00
billing: per-user-perpetual
seat-cap: one license per named user (any number of devices)
aliases: [Remote Desktop Services User CAL, RDS CAL User, RDS User Client Access License, RDS User SAL]
prerequisites:
  - "[[Windows Server Standard]]"
  - "[[Windows Server Datacenter]]"
compatible-addons:
  - "[[Azure Hybrid Benefit]]"
  - "[[Microsoft Defender for Business Servers]]"
best-for-roles:
  - "[[Information Worker]]"
  - "[[IT Administrator]]"
step-up:
  - "[[Azure Virtual Desktop]]"
  - "[[Windows 365]]"
tags: [license, server, on-prem, rds, cal]
url: https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/rds-client-access-license
---

# RDS User CAL

> Per-user Client Access License for [[Remote Desktop Services]] — required **on top of** the base Windows Server CAL for any non-administrative RDS session. **One CAL per named user, any number of devices.** Open NL ERP reference price: **~$153 per RDS User CAL** (channel pricing varies materially — perpetual one-time list ranges from ~$153 NL to ~$180 retail; bulk packs and program discounts shift the per-seat number). Available across Windows Server 2025 / 2022 / 2019 / 2016 versions.

**Price:** ~$153 USD MSRP per RDS User CAL — Open NL ERP reference. Channel prices range ~$104 (5-pack volume) to ~$180 (single-license retail); negotiate via EA / MCA-E / CSP for material discounts.
**Per-CAL math:** 1 RDS User CAL per **named user** regardless of how many devices that user uses to connect. Pair with **1 base Windows Server User CAL** per same user. Both layers are required.
**Subscription path (hosting providers only):** RDS User SAL via the **Service Provider License Agreement (SPLA)** — monthly per-Subscriber-Access-License billing, ~$5–7 per user per month list (channel-priced through SPLA distributors). End customers do not buy SPLA SALs directly.
**Channels:** CSP/NCE, MPSA, EA (+EAS, SCE), MCA-E, OVOVS, Web Direct (Microsoft Store reseller); SPLA as a separate hosting-provider path.
**Cross-agreement notes:** Windows Server 2025 RDS CAL (Device and User) carries an 11/24 start date in MCA, EAEASSCE, MPSA, OVOVS Availability tables (Product Terms April 13, 2026); Open License and Select / Select Plus still publish CAL line items for existing-customer renewals. RDS User SL (subscription license) is listed across MCA, EAEASSCE, MPSA, OVOVS — distinct from SPLA SALs which are hosting-provider-only. SA portability rule (Azure-VM RDSH) is consistent across all VL channels.
**Versions in support:** RDS CAL 2025 (current), 2022, 2019, 2016. **CAL version must match or exceed the RDSH host OS** (a 2019 CAL cannot license a 2025 RDSH; a 2025 CAL can license any of 2019/2022/2025).
**Per-user enforcement:** unlike Device CALs, per-user CALs are **not enforced by the license server** — administrators are responsible for ensuring user-count compliance. **User CALs cannot be revoked** (Device CALs allow up to 20% revocation per the RDS Licensing Manager).
**Software Assurance:** optional but high-value — grants automatic version-upgrade rights and is **required for porting RDS CALs to Azure-VM-hosted RDSH** (Azure-VM RDS CAL portability is an SA-only benefit; without SA, RDS-on-Azure-VM customers buy SPLA SALs instead).

## VAR positioning

- **User CAL is the right answer when users have many devices.** Knowledge workers connect from a desktop at the office, a laptop at home, a tablet at a customer site, and a phone for after-hours triage — that's **one CAL per user, four-plus devices each**, vs four-plus Device CALs per user under Device-CAL math. For most office-scenario customers, User CAL math wins.
- **Device CAL wins on shared-device shifts.** Frontline manufacturing, retail POS, healthcare nurse stations, contact-center hot-desks where 3 users share 1 device across 3 shifts — that's **1 Device CAL × 1 device** vs **3 User CALs × 3 users**. **Diagnose the user-to-device ratio before quoting**, especially for non-office workforce. See [[RDS Device CAL]] for the alternative.
- **Required on top of base Windows Server CAL — frequently miscounted.** The customer needs **two CALs per user**: a base [[Windows Server Standard|Windows Server User CAL]] (~$45 list) **plus** an RDS User CAL (~$153 list). Quotes that show only the RDS CAL line are under-licensed; quotes that show only the base WS CAL are missing the RDS layer entirely. **Always show both lines** on RDS proposals.
- **Version-match math is a quote-creation gotcha.** Customer running RDSH 2025 with 2019-vintage RDS CALs is non-compliant — CAL must equal or exceed host version. **Reconcile installed CAL pack versions against RDSH host OS at the start of any RDS engagement.** Software Assurance on the CALs is the durable fix; without SA, the customer repurchases CALs at every Windows Server major version.
- **CAL audit exposure is the #1 RDS-related licensing finding.** Microsoft's RDS Licensing Diagnoser exposes installed-vs-issued CAL counts; auditors pull it. Under-licensed RDSH farms are the rule, not the exception. **Quote a true-up alongside any new RDS CAL purchase** if customer has been running for years without periodic CAL reconciliation.
- **MFA + Conditional Access is no longer optional on internet-facing RDS.** Cyber insurance carriers and most security frameworks (CIS, NIST 800-171, CMMC) explicitly require MFA on RDS endpoints in 2026. Customers buying new RDS CALs are typically also touching the security stack — quote [[Microsoft Defender for Endpoint]] for Servers and [[Microsoft Entra ID P1|Entra ID P1]] (Conditional Access) alongside.
- **AHB does not apply to RDS CALs.** [[Azure Hybrid Benefit]] covers the underlying [[Windows Server Standard|Windows Server]] license when moving RDS to Azure VMs — but **RDS CALs themselves are SA-portable**, not AHB-covered. Customers without SA on their RDS CALs cannot legally apply them to Azure-hosted RDSH; they need SPLA SALs or fresh CAL purchases. **Flag the SA requirement** on any cloud-migration conversation that includes RDS.
- **Position against [[Azure Virtual Desktop]] / [[Windows 365]] when relevant.** New desktop-virt projects in 2026 default to AVD or Windows 365 — **CAL-free for customers with [[Microsoft 365 E3|M365 E3/E5/F3/A3]] entitlements**. Quoting fresh RDS CALs for a customer who already owns M365 E3 is leaving money on the table — they have AVD entitlement built in. RDS CAL still wins for **server-OS app compatibility**, **on-prem-bound** deployments, and **cost-sensitive** customers with existing Windows Server + RDS CAL investments.

## Step-up paths

- ⬆ [[Azure Virtual Desktop]] — covered for free (no RDS CALs needed) by [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 F3]] / Microsoft 365 A3 / Microsoft 365 A5 / Windows Enterprise E3/E5 / [[Microsoft 365 Business Premium]]. **For any customer that already owns one of those licenses, AVD is the cheaper net-new desktop-virt path** — Azure VM compute + storage is the only incremental cost.
- ⬆ [[Windows 365]] Cloud PC — per-user fixed monthly subscription, no CALs, no broker management. **Best for assigned-PC patterns** where a session-based farm is overkill.

## Compatible add-ons

- 🎫 Software Assurance — optional but high-value; grants automatic version-upgrade rights and Azure-VM portability. Without SA, RDS CALs are version-locked to their purchase date and cannot legally apply to Azure-VM-hosted RDSH. (Concept note coming in Batch S8.)
- 🎫 [[Azure Hybrid Benefit]] — applies to the **underlying Windows Server license** when migrating RDS to Azure VMs, not to the RDS CAL itself. Quoted alongside RDS-on-Azure migrations.
- 🎫 [[Microsoft Defender for Business Servers]] — SMB-tier endpoint protection for the RDSH host ($3 / server / month). Hard cap of 60 server licenses per tenant; requires [[Microsoft 365 Business Premium]] or [[Microsoft Defender for Business]] standalone.
- 🎫 External Connector license — alternative to per-user RDS CALs for high-volume external/anonymous-user scenarios (customer-facing kiosk farms). Per-RDSH-server license; uncommon in mid-market.

## Includes (key features)

- **Right to access RDS sessions** — full session-based desktop and RemoteApp delivery from any RDSH host running an RDS-CAL-compatible Windows Server version
- **One CAL per named user, any number of devices** — desktop + laptop + tablet + phone all covered by a single RDS User CAL
- **RemoteApp publishing** — published-application delivery (apps appear as if running locally) included; no separate RemoteApp CAL exists
- **RD Web Access feed** — browser-based published-resource feed at `/RDWeb`
- **RD Gateway external-access tunneling** — RDP-over-HTTPS reverse-proxy access without a VPN
- **FSLogix Profile Containers** — included in the RDS CAL; the de facto profile-management tool for any RDSH farm
- **2 administrator RDP sessions per Windows Server** — built into the base OS for management; **does not consume an RDS CAL** for those 2 admin sessions

## Best for

- Roles: [[Information Worker]], [[IT Administrator]]
- Workload patterns: knowledge workers connecting from multiple devices (office desktop + home laptop + mobile); regulated/on-prem-bound legacy line-of-business app delivery via RemoteApp; customers with significant existing Windows Server + RDS CAL investments where [[Azure Virtual Desktop|AVD]] / [[Windows 365|W365]] migration is not yet justified.
- Customer profiles: traditional-IT shops with on-prem [[Windows Server]] deployments; mid-market with knowledge-worker-heavy populations and meaningful per-user device counts; customers with line-of-business apps that **require Windows Server OS** (not Windows 11 multi-session) and therefore can't migrate to [[Azure Virtual Desktop|AVD]].

## External links

- [License Remote Desktop Services with Client Access Licenses (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/rds-client-access-license)
- [Remote Desktop Services overview (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/welcome-to-rds)
- [Compare RDS, AVD, and Windows 365 (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/virtual-desktop/compare-remote-desktop-options)
- [FSLogix overview (Microsoft Learn)](https://learn.microsoft.com/en-us/fslogix/overview-what-is-fslogix)
- [Service Provider License Agreement (SPLA) program](https://www.microsoft.com/en-us/licensing/licensing-programs/spla-program)
