---
type: license
suite: Server
sku-family: Remote Desktop Services
price-usd: 103.00
billing: per-device-perpetual
seat-cap: one license per device (any number of users on that device)
aliases: [Remote Desktop Services Device CAL, RDS CAL Device, RDS Device Client Access License]
prerequisites:
  - "[[Windows Server Standard]]"
  - "[[Windows Server Datacenter]]"
compatible-addons:
  - "[[Azure Hybrid Benefit]]"
  - "[[Microsoft Defender for Business Servers]]"
best-for-roles:
  - "[[Frontline Worker]]"
  - "[[IT Administrator]]"
step-up:
  - "[[RDS User CAL]]"
  - "[[Azure Virtual Desktop]]"
  - "[[Windows 365]]"
tags: [license, server, on-prem, rds, cal]
url: https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/rds-client-access-license
---

# RDS Device CAL

> Per-device Client Access License for [[Remote Desktop Services]] — required **on top of** the base Windows Server Device CAL for any non-administrative RDS session. **One CAL per device, any number of users on that device.** Open NL ERP reference price: **~$103 per RDS Device CAL** (channel pricing varies — perpetual one-time list ranges from ~$103 NL to ~$152 retail; bulk packs and program discounts shift the per-seat number). The right choice when **devices >> users / 2** — shared kiosks, multi-shift workstations, retail POS, frontline floors. Available across Windows Server 2025 / 2022 / 2019 / 2016 versions.

**Price:** ~$103 USD MSRP per RDS Device CAL — Open NL ERP reference. Channel prices range ~$104 (5-pack volume) to ~$152 (single-license retail); negotiate via EA / MCA-E / CSP for material discounts.
**Per-CAL math:** 1 RDS Device CAL per **physical device** regardless of how many users connect from that device. Pair with **1 base Windows Server Device CAL** per same device. Both layers are required.
**Subscription path (hosting providers only):** RDS Device SAL via SPLA — monthly per-Subscriber-Access-License billing. End customers do not buy SPLA SALs directly.
**Channels:** CSP/NCE, MPSA, EA (+EAS, SCE), MCA-E, OVOVS, Web Direct (Microsoft Store reseller); SPLA as a separate hosting-provider path.
**Cross-agreement notes:** Windows Server 2025 RDS CAL (Device and User) carries an 11/24 start date in MCA, EAEASSCE, MPSA, OVOVS Availability tables (Product Terms April 13, 2026); Open License and Select / Select Plus still publish CAL line items for existing-customer renewals. SA portability rule (Azure-VM RDSH) is consistent across all VL channels.
**Versions in support:** RDS CAL 2025 (current), 2022, 2019, 2016. **CAL version must match or exceed the RDSH host OS** (a 2019 CAL cannot license a 2025 RDSH; a 2025 CAL can license any of 2019/2022/2025).
**Device CAL revocation:** the RDS Licensing Manager allows revocation of up to **20% of issued Device CALs** for hardware retirement / re-imaging (per-user CALs cannot be revoked). Useful when shared-device populations churn through hardware refresh cycles.
**Software Assurance:** optional but high-value — grants automatic version-upgrade rights and is **required for porting RDS CALs to Azure-VM-hosted RDSH**.

## VAR positioning

- **Device CAL is the right answer when many users share fewer devices.** A 30-device call-center floor running 3 shifts — that's **30 Device CALs** vs **90 User CALs** under User-CAL math. Even at User CAL costing ~50% more per seat than Device CAL, the **3:1 user-to-device ratio** drives Device CAL math sharply lower. **Diagnose user-to-device ratio at quote time** — reflexive User-CAL quotes on shared-device customer scenarios cost the customer materially.
- **User CAL wins on multi-device knowledge workers.** Office staff with desktop + laptop + tablet + phone connect to RDS from 3–4 devices each. That's **1 User CAL × 1 user** vs **3–4 Device CALs × 1 user**. The crossover is roughly **devices > 1.5× users** → Device CAL wins; **devices < 1.5× users** → User CAL wins (rule of thumb; depends on per-CAL channel pricing). See [[RDS User CAL]] for the alternative.
- **Required on top of base Windows Server Device CAL — frequently miscounted.** The customer needs **two CALs per device**: a base [[Windows Server Standard|Windows Server Device CAL]] (~$45 list) **plus** an RDS Device CAL (~$103 list). Quotes that show only the RDS CAL line are under-licensed; quotes that show only the base WS CAL are missing the RDS layer entirely. **Always show both lines** on RDS proposals.
- **Mixing User and Device CALs in one farm is allowed and common.** Office knowledge workers on User CALs; shared shop-floor terminals on Device CALs. RDS Licensing Manager tracks each pool independently. **Optimize CAL mix by population segment** — most customers can shave 15–30% off total CAL cost by segmenting properly rather than reflexively quoting one type for all users.
- **Version-match math is a quote-creation gotcha.** Customer running RDSH 2025 with 2019-vintage RDS CALs is non-compliant — CAL must equal or exceed host version. **Reconcile installed CAL pack versions against RDSH host OS at the start of any RDS engagement.** Software Assurance on the CALs is the durable fix.
- **CAL audit exposure is high.** Microsoft's RDS Licensing Diagnoser exposes installed-vs-issued CAL counts; auditors pull it. Under-licensed RDSH farms — particularly those running mixed Device + User CAL pools that drift over time — are the rule, not the exception.
- **Position against [[Azure Virtual Desktop]] / [[Windows 365]] when relevant.** AVD and Windows 365 are licensed **per user, not per device** — there's no Device-CAL-equivalent for AVD/W365. For shared-device populations, RDS + Device CAL is often the cheaper continuing path; for dedicated-PC populations, AVD or Windows 365 typically wins on CAL-free entitlement under existing M365 licenses. **Don't assume AVD is the right modernization target for shared-device shift workforces** — the math frequently doesn't work.
- **AHB does not apply to RDS CALs.** [[Azure Hybrid Benefit]] covers the underlying [[Windows Server Standard|Windows Server]] license when moving RDS to Azure VMs — but **RDS CALs themselves are SA-portable**, not AHB-covered. Customers without SA on their RDS CALs cannot legally apply them to Azure-hosted RDSH; they need SPLA SALs or fresh CAL purchases.

## Step-up paths

- ⬆ [[RDS User CAL]] — for portions of the user base with multi-device patterns (knowledge workers). Mixing User + Device CAL pools in one farm is common and supported.
- ⬆ [[Azure Virtual Desktop]] / [[Windows 365]] — per-user only; no Device-CAL equivalent. **Math frequently doesn't work for shared-device shift workforces** — diagnose carefully before recommending.

## Compatible add-ons

- 🎫 Software Assurance — optional but high-value; grants automatic version-upgrade rights and Azure-VM portability. (Concept note coming in Batch S8.)
- 🎫 [[Azure Hybrid Benefit]] — applies to the **underlying Windows Server license** when migrating RDS to Azure VMs, not to the RDS CAL itself.
- 🎫 [[Microsoft Defender for Business Servers]] — SMB-tier endpoint protection for the RDSH host ($3 / server / month). Hard cap of 60 server licenses per tenant.
- 🎫 External Connector license — alternative to per-device RDS CALs for high-volume external/anonymous-user scenarios.

## Includes (key features)

- **Right to access RDS sessions** — full session-based desktop and RemoteApp delivery from any RDSH host running an RDS-CAL-compatible Windows Server version
- **One CAL per device, any number of users** — shared shop-floor terminal, kiosk, hot-desk, or POS device covered by a single RDS Device CAL regardless of how many users authenticate to it
- **RemoteApp publishing** — published-application delivery included; no separate RemoteApp CAL exists
- **RD Web Access feed** — browser-based published-resource feed at `/RDWeb`
- **RD Gateway external-access tunneling** — RDP-over-HTTPS reverse-proxy access without a VPN
- **FSLogix Profile Containers** — included in the RDS CAL; container-based profile management roams user state across devices in a Device-CAL pool
- **2 administrator RDP sessions per Windows Server** — built into the base OS for management; **does not consume an RDS CAL** for those 2 admin sessions

## Best for

- Roles: [[Frontline Worker]], [[IT Administrator]]
- Workload patterns: shared shop-floor terminals running multi-shift operations; retail POS endpoints; healthcare nurse stations / clinical workstations shared across staff; contact-center hot-desks; kiosk and signage devices accessing RDS-published content; manufacturing-line HMI workstations.
- Customer profiles: frontline-heavy customers (retail, healthcare, manufacturing, hospitality) with high device-to-user ratios; cost-conscious mid-market with significant shared-device workforce segments; shift-pattern operations where device count is the smaller number.

## External links

- [License Remote Desktop Services with Client Access Licenses (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/rds-client-access-license)
- [Remote Desktop Services overview (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/welcome-to-rds)
- [Compare RDS, AVD, and Windows 365 (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/virtual-desktop/compare-remote-desktop-options)
- [FSLogix overview (Microsoft Learn)](https://learn.microsoft.com/en-us/fslogix/overview-what-is-fslogix)
- [Service Provider License Agreement (SPLA) program](https://www.microsoft.com/en-us/licensing/licensing-programs/spla-program)
