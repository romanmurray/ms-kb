---
type: product
suite: M365
category: end-user-computing
status: ga
pillars: [Windows]
deployment-model: [cloud]
in-skus: [Windows-11-Enterprise-E3]
aliases: [W365, Windows 365 Cloud PC, Cloud PC, Microsoft Cloud PC, Windows 365 Business, Windows 365 Enterprise, Windows 365 Frontline, Windows 365 Government]
part-of:
  - "[[Microsoft 365]]"
related:
  - "[[Azure Virtual Desktop]]"
  - "[[Remote Desktop Services]]"
  - "[[Windows 11 Enterprise]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 F3]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft Intune]]"
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Defender for Endpoint]]"
  - "[[Microsoft Purview Information Protection]]"
  - "[[Microsoft Configuration Manager]]"
tags: [product, m365, windows, end-user-computing, cloud-pc, windows-365]
url: https://learn.microsoft.com/en-us/windows-365/overview
---

# Windows 365

> **Microsoft's per-user fixed-price single-session Cloud PC service.** One **Windows 11 Enterprise** virtual machine per user, hosted in Azure, accessed from any device through the Windows App or browser, billed at a **flat per-user-per-month subscription** that bundles compute, storage, networking, and the Windows entitlement. Three editions — **Business** (≤300 seats, self-service / SMB), **Enterprise** (any size, [[Microsoft Intune]]-managed, hybrid-identity-capable), and **Frontline** (3 users share 1 license for shift workers / contractors / occasional users). Pricing per user per month: **Basic $31** (2 vCPU / 4 GB / 128 GB) → **Standard $41** (2 vCPU / 8 GB / 128 GB) → **Premium $66** (4 vCPU / 16 GB / 128 GB), plus a GPU-enabled tier and Frontline configs. **Microsoft positions Windows 365 as the simplicity-first Cloud PC for personal-desktop scenarios** — complementary to (not a replacement for) [[Azure Virtual Desktop]]'s multi-session Azure-consumption-billed model.

## What it is

Windows 365 is **a packaged Cloud PC** — Microsoft sizes the Azure VM, Microsoft assigns it on license activation, Microsoft handles the broker / gateway / image / storage layers, and the customer sees one fixed line item per user per month. It is the **operationally simple sibling** to [[Azure Virtual Desktop]]: the same underlying Microsoft Cloud PC platform, but consumed as a per-user subscription rather than as Azure consumption. **Each Windows 365 Cloud PC is single-session-per-user** — one VM, one user, persistent state, just like a physical PC sitting on a desk except it lives in Azure.

The user accesses their Cloud PC through the **Windows App** (Windows / macOS / iOS / Android), a **web browser** at `windows365.microsoft.com`, or — for purpose-built kiosk-style endpoints — a **[Windows 365 Link](https://learn.microsoft.com/en-us/windows-365/link/overview) device**.

### The three editions

| Edition | Target customer | Seat ceiling | Identity model | Management plane | Notable |
|---|---|---|---|---|---|
| **Windows 365 Business** | SMB up to 300 seats | **300 seats per tenant** | [[Microsoft Entra ID]] (Entra-only join) | Self-service via `windows365.microsoft.com`; basic admin in M365 admin center | **No M365 prereq** — buy standalone. **Intune is not bundled** (extra). Cleanest fit for small businesses without an existing Intune deployment. |
| **Windows 365 Enterprise** | Any size, Intune-managed estates | **Unlimited** | [[Microsoft Entra ID]] cloud-only **or** Microsoft Entra hybrid join (with Entra Connect to AD DS) | **[[Microsoft Intune]] required** — Cloud PCs enroll automatically as Intune-managed Windows endpoints | The mainstream enterprise SKU. Intune-driven provisioning policies, image management, custom images, ASR rules, Defender for Endpoint integration. Hybrid join unlocks Kerberos auth to on-prem file servers / SQL Servers. |
| **Windows 365 Frontline** | Shift workers, contractors, occasional users | **Unlimited** | Same as Enterprise | Same as Enterprise (Intune required) | **One license = up to 3 named users** in **Dedicated mode** (one Cloud PC active at a time per license) **or** one shared Cloud PC accessed by multiple users non-concurrently in **Shared mode**. The cost-per-named-user math gets attractive when ≥2 of 3 actually use it. |
| **Windows 365 Government** | US federal / state / local | Same as Enterprise | Sovereign-cloud Entra ID | Sovereign-cloud Intune | Same shape as Enterprise, deployed to GCC / GCC High. **Self-service purchase not available — government tenants buy through licensing programs.** |

### Per-user-per-month pricing (2026)

**Windows 365 Enterprise + Business** — same headline configs and prices:

| Config | vCPU | RAM | Storage | Per user / month |
|---|---|---|---|---|
| Basic | 2 | 4 GB | 128 GB | **$31** |
| Standard *(most popular)* | 2 | 8 GB | 128 GB | **$41** |
| Premium | 4 | 16 GB | 128 GB | **$66** |
| GPU-enabled Standard *(Enterprise only)* | 4 | 16 GB | 128 GB + 8 GB VRAM | **Contact Sales** |
| Premium-tier with larger storage / GPU variants | varies | varies | up to 1 TB / GPU | varies — see Microsoft pricing page |

**Windows 365 Frontline** (1 license shared across up to 3 named users in Dedicated mode):

| Config | vCPU | RAM | Storage | Per license / month |
|---|---|---|---|---|
| Frontline 2 vCPU | 2 | 4 GB | 64 GB | **$42** |
| Frontline 4 vCPU | 4 | 16 GB | 128 GB | **$99** |
| Frontline 8 vCPU | 8 | 32 GB | 128 GB | **$185** |

**Windows 365 Frontline Standard at $42/license/month covers up to 3 named users at $14/user/month effective rate** when all 3 are assigned and 1 is concurrent — the cost-per-named-user driver behind the SKU.

**Windows Hybrid Benefit** — discount on the per-user Windows 365 price when the customer attests the user already has a qualifying Windows 11 Pro / Enterprise license (e.g., from M365 E3+ or standalone Windows Pro). Reduces the per-user fee by approximately 16% (verify current discount + qualifying license list at the [Windows 365 pricing page](https://www.microsoft.com/licensing/product-licensing/windows-365) at quote time — Microsoft updates this periodically).

**Annual (yearly) commitment vs monthly** — a yearly pre-paid commit reduces the per-user price; monthly is no-commit but ~17–20% more expensive per user. The math favors annual for any production-stable Cloud PC population.

### Frontline mechanics — the 3:1 mental model

- **Dedicated mode (the headline pattern):** one Frontline license can be assigned to **up to 3 named users**. Each assigned user gets their **own personalized Cloud PC** with their settings, apps, and data. **Only one of the 3 can be connected at a time.** When a second user signs in, the first is disconnected. Built for **shift-work scenarios** (3-shift call centers, 24×7 operations, contractor rotations) where 3 named workers share a license over the day but never overlap.
- **Shared mode:** **one generic Cloud PC** assigned to a license; **multiple users access it non-concurrently** with no personalization persistence between sessions. Closer to a kiosk / non-persistent VDI pattern.
- **The 3:1 economics are real but conditional on usage shape.** Frontline only beats Enterprise when at least 2 of 3 named users genuinely use the same license. **Don't sell Frontline to a customer with 1 user per Cloud PC** — Enterprise is cheaper and operationally simpler in that case.

### Windows 365 Link (the purpose-built endpoint)

**[Windows 365 Link](https://learn.microsoft.com/en-us/windows-365/link/overview)** is Microsoft's **first Cloud PC hardware device** — a small (120 × 120 × 30 mm, 418 g) purpose-built endpoint that boots straight into a user's Cloud PC. **Announced November 2024, GA April 2025.** Sold as hardware (one-time purchase) separately from the Windows 365 license; the device requires an active Windows 365 license and Intune-managed enrollment.

- **Locked-down by design:** no local apps, no local admin, no local data storage, hypervisor-based code integrity, BitLocker, Defender EDR sensor, Application Control on by default.
- **Intune-managed:** Windows 365 Link devices enroll as Intune endpoints alongside regular Windows PCs.
- **Target use case:** call centers, manufacturing-floor PCs, healthcare nurse stations, shared-shift workstations, regulated environments where local-data persistence is a compliance liability.
- **Verify current MSRP and channel availability at quote time** — Microsoft sells Link through Surface commercial channels.

### Windows 365 Boot, Switch, App, Offline

A handful of features for the Windows 365 endpoint experience:

- **Windows 365 App** — the native Cloud PC client; ships with Windows 11 24H2+ and is the default Cloud PC entry point on managed endpoints. **Replaces the standalone "Windows 365 app" downloads.** *GA today.*
- **Windows 365 Boot** — a Windows 11 endpoint can boot **directly into the Cloud PC sign-in screen**, bypassing the local Windows desktop. Used on dedicated-purpose endpoints (kiosks, frontline workstations). *GA today.*
- **Windows 365 Switch** — switch between local Windows 11 desktop and Cloud PC desktop with Task View / keyboard shortcut, like switching virtual desktops. *GA today.*
- **Windows 365 Offline** — Cloud PC stays usable when the network is down (work continues; syncs back on reconnect). **Preview as of April 2026** — verify current GA status at quote time before promising it on a deal.

### Identity, join, and management options

- **Microsoft Entra ID join (cloud-only)** — the default. Cloud PCs join the customer's Entra tenant; users sign in with Entra credentials. SSO into M365, no AD DS dependency.
- **Microsoft Entra hybrid join** — Cloud PCs join AD DS via Entra Connect; required when the user needs **Kerberos authentication to on-prem file servers, SQL Servers, or legacy line-of-business apps** that don't support Entra-only auth. Available on **Enterprise** and **Frontline**, **not Business**.
- **Intune management** — required for Enterprise, Frontline, and Government. Cloud PCs enroll automatically and receive provisioning policies, image assignments, configuration profiles, ASR rules, compliance policies, and Defender baseline.
- **Custom images** — Enterprise and Frontline support customer-built gallery images for Cloud PC provisioning (line-of-business apps baked in). Business uses Microsoft's gallery images only.

## Pricing model

**Per-user-per-month subscription. The price includes the Windows 11 Enterprise entitlement, the Azure VM compute, the storage, the networking, and the Microsoft management plane.** The customer's Windows 365 bill is one line per user per month — no Azure consumption math, no VM SKU choices, no Reservations decisions.

- **Subscription channels** — purchased through **Volume Licensing** (EA, MCA-E, CSP, Open Value), **Microsoft 365 admin center self-service** (Business edition only — quick credit-card buy for SMBs), or **Cloud Solution Provider partners**.
- **Annual vs monthly commit** — annual commit is the common path for production estates; monthly is no-commit at a ~17–20% premium per user.
- **Windows Hybrid Benefit** — applies to **Windows 365 Enterprise** (and Frontline) when the customer attests the user already has a qualifying Windows 11 Pro or Enterprise license. **Does not apply to Windows 365 Business.** Reduces the per-user price by roughly 16% at the time of writing — verify at quote time, as Microsoft has historically adjusted the discount.
- **Microsoft Intune** — included in Enterprise / Frontline / Government per-user price. **Not included in Business** — customers wanting Intune for SMB Cloud PCs need to either upgrade to Enterprise (often more economical) or add a standalone [[Microsoft Intune]] Plan 1 license.
- **No reservations, no autoscale.** The fixed per-user-per-month model means there are no Azure-VM-style cost-optimization levers — what you see on the SKU page is what you pay. **The optimization conversation is "right-size the SKU" (don't put everyone on Premium when Standard fits) and "use Frontline for shift workers"**, not Reservations math.
- **Hardware (Windows 365 Link) is separate.** The endpoint device is a one-time purchase through Surface commercial channels; the per-user Windows 365 subscription is unchanged.
- **The "new customer 20% off" promo** that surfaces on Microsoft's marketing pages is a customer-acquisition discount; **don't bake it into a multi-year quote** unless the customer's deal explicitly captures the promo terms — it doesn't apply at renewal.

## Licensing and prerequisites

**Windows 365 Business**

- **No prerequisite license.** Buy standalone for users without M365.
- **Microsoft Entra ID** required (free tier is sufficient for the basic Cloud PC sign-in, but Entra ID P1+ is recommended for Conditional Access).
- **Intune is NOT included** — Cloud PCs are not Intune-managed under Business.
- **Self-service purchase** through `microsoft.com/windows-365/business` (credit card) or M365 admin center (existing tenant).
- **300-seat ceiling per tenant** — the cliff that flips the customer to Enterprise.

**Windows 365 Enterprise**

- **[[Microsoft Intune]] license required** for every Cloud PC user. Intune is bundled in [[Microsoft 365 E3]] / E5 / F3 / [[Microsoft 365 Business Premium]] / EMS E3 / E5; standalone Intune Plan 1 also qualifies.
- **[[Microsoft Entra ID]] P1 license required** for every Cloud PC user. Entra ID P1 is bundled in M365 E3 / E5 / F3 / Business Premium / EMS E3 / E5.
- **The canonical bundle: M365 E3 (or higher) covers Intune + Entra ID P1 + Windows 11 Enterprise + Windows Hybrid Benefit eligibility in one purchase.** This is why Enterprise is the natural fit for any customer already on M365 E3+.
- **Windows 365 Enterprise itself** — the Cloud PC subscription, billed per user per month per config.

**Windows 365 Frontline** — same prerequisites as Enterprise (Intune + Entra P1).

**Windows 365 Government** — same prerequisites as Enterprise but in the GCC / GCC High tenant.

- **No Software Assurance attach** — Windows 365 is subscription-only; SA doesn't apply.
- **Multi-geo support** — Cloud PCs can be provisioned in any of the supported Azure geographies; data residency follows the geography choice.

## Where it surfaces

- **[windows365.microsoft.com](https://windows365.microsoft.com/)** — the primary user portal; sign in to access your Cloud PC in the browser or launch the Windows App.
- **Windows App** — modern unified RDP client across Windows / macOS / iOS / Android. Same client connects to Windows 365, [[Azure Virtual Desktop]], Microsoft Dev Box, and on-prem [[Remote Desktop Services]].
- **[Windows 365 Link](https://learn.microsoft.com/en-us/windows-365/link/overview) device** — purpose-built Cloud PC endpoint hardware.
- **[[Microsoft Intune]] admin center** — `intune.microsoft.com` → Devices → Windows 365. Provisioning policies, custom images, gallery images, user assignments, Cloud PC reset/restore/resize. **Enterprise / Frontline / Government only.**
- **Microsoft 365 admin center** — license assignment, Business-edition self-service admin.
- **Cloud PC web client** — `windows365.microsoft.com` → connect in browser; no client install required.
- **Microsoft Entra admin center** — Cloud PCs appear as Entra-joined or hybrid-joined Windows 11 devices.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Windows 365** (this note) | Single-session per-user fixed-price Cloud PC | [[Azure Virtual Desktop]] | Windows 365 is **single-session** (1 Cloud PC per user), **fixed-price-per-user-per-month** (SKU + config = one number), **operationally simple** (Microsoft sizes / hosts / scales). [[Azure Virtual Desktop]] is **multi-session** (many users per VM), **Azure-consumption-billed** (you pick the VM SKU and pay metered), **operationally rich** (host pools, autoscale, image management). **Different cost model entirely.** Both are right answers for different shapes; not interchangeable. |
| **[[Azure Virtual Desktop]]** | Azure-managed multi-session VDI / RemoteApp | Windows 365 | See above. AVD wins for **shared multi-session pools** (call centers, contact centers, contractors), heavy autoscale needs, Server-OS workloads, regulated environments needing full Azure VM control. Windows 365 wins for **personal-desktop scenarios** (assigned PCs, knowledge workers, executives, BYOD endpoints), simplicity-first SMBs, predictable per-user budgeting. |
| **[[Remote Desktop Services]]** | On-prem session virtualization on [[Windows Server]] | Windows 365 | RDS is **on-prem, server-OS, multi-session, CAL-licensed**. Windows 365 is **cloud-hosted, client-OS, single-session, subscription-licensed**. Entirely different products in entirely different operational models — comparing them is a frequent customer miscue. RDS wins for on-prem-bound + CAL-already-owned + server-OS-app-compat scenarios; Windows 365 wins for cloud-personal-PC scenarios. |
| **Microsoft Dev Box** | Per-developer Azure-hosted dev workstation, Intune-managed | Windows 365 | Dev Box is a **developer-targeted single-session Azure VM** with developer-specific image catalog (Visual Studio, dev SDKs, dev tools), hibernation, dev-team self-service provisioning. **Same shape as Windows 365 Enterprise but aimed specifically at developers**, with developer-friendly admin model and pricing tied to compute consumption (closer to AVD's billing shape). Often run alongside Windows 365 in the same customer (W365 for the general workforce, Dev Box for the developers). |
| **[[Windows 11 Enterprise]]** (the OS edition) | Edition of Windows 11 licensed via M365 / standalone Windows Enterprise | Windows 365 | Windows 11 Enterprise is the **OS edition** (entitlement, activation, features). Windows 365 is **the Cloud PC service running that OS edition in Azure**. M365 E3+ entitles users to **both** — the Windows 11 Enterprise edition on their physical PC AND the Windows Hybrid Benefit discount on a Windows 365 Cloud PC if they buy one. |
| **Citrix DaaS for Azure / Citrix DaaS Standard** | Citrix-managed DaaS on Azure | Windows 365 | Citrix DaaS sits on top of Azure VMs (or on-prem) with Citrix's broker, profile management, HDX protocol, FlexCast, and management console. **Customer pays Citrix licensing on top of Microsoft Windows / M365 entitlement + Azure VM consumption.** Wins on Citrix-shop history and HDX optimization; loses on cost vs Windows 365 simplicity. Common in regulated enterprises. |
| **VMware Horizon Cloud (Omnissa Horizon Cloud) / Horizon DaaS** | VMware/Omnissa's cloud-hosted VDI | Windows 365 | Same shape as Citrix — premium broker on top of cloud VMs. Post-Omnissa-spinoff cost pressure has driven net-new W365 evaluations at former Horizon shops. |
| **AWS WorkSpaces (single-session) / AWS WorkSpaces Pools (multi-session)** | AWS's per-user persistent VDI / multi-session VDI | Windows 365 / AVD | AWS competitor. WorkSpaces is single-user persistent (W365-shaped); WorkSpaces Pools is multi-session (AVD-shaped). Customer choice typically follows existing cloud investment. |
| **Google ChromeOS Flex / Chromebooks + Google Workspace** | Google's lightweight cloud-first endpoint | Windows 365 | Different OS family. ChromeOS targets browser-first / SaaS-only workloads; Windows 365 delivers a full Windows 11 desktop. Customers occasionally evaluate both for frontline / shared workstations; Windows 365 wins when Windows app compatibility matters, ChromeOS wins on hardware cost + simplicity for genuine browser-only users. |
| **Cameyo / Apporto / Frame (Dizzion) / Workspot / Nutanix Frame** | Independent third-party DaaS providers | Windows 365 | Various third-party Cloud-PC-shaped offerings, often built on AVD or Azure VMs. Niche but credible for vertical-specific scenarios; uncommon in mainstream Microsoft-shop deals. |

**Rule of thumb:** Windows 365 = **per-user fixed-price, single-session, simplicity-first Cloud PC** for personal-desktop scenarios. [[Azure Virtual Desktop]] = **Azure-consumption-billed, multi-session, operationally rich** virtual desktops for shared / scale-out / cost-optimized scenarios. The right answer depends on **workload shape** (personal vs shared) and **operational appetite** (fixed-price simplicity vs Azure-consumption optimization). Many customers run **both**.

## Recommended companions

- **[[Azure Virtual Desktop]]** — the multi-session sibling. Customers commonly run **W365 for the assigned-PC population + AVD for shared multi-session pools** in parallel. Different SKUs, different billing, complementary footprint.
- **[[Microsoft 365 E3]] / E5 / F3 / [[Microsoft 365 Business Premium]]** — the canonical bundle for Windows 365 Enterprise (Intune + Entra ID P1 + Windows Hybrid Benefit eligibility in one purchase).
- **[[Microsoft Intune]]** — required for Enterprise / Frontline / Government editions; manages the Cloud PC estate as Windows 11 endpoints.
- **[[Microsoft Entra ID]]** — required identity layer; Conditional Access enforces MFA on Cloud PC sign-in.
- **[[Microsoft Defender for Endpoint]]** — Plan 1 or Plan 2 covers the Cloud PC estate (Cloud PCs are full Windows 11 endpoints; Defender is the appropriate EDR layer).
- **[[Microsoft Purview Information Protection]]** — sensitivity-label enforcement and DLP on Cloud PCs; particularly relevant when Cloud PCs replace BYOD endpoints with looser data-protection posture.
- **[[Microsoft Configuration Manager]]** — legacy on-prem management; co-management with Intune is the current path for hybrid-joined Cloud PCs that also have AD DS group-policy needs.
- **Windows 365 Link** — purpose-built endpoint hardware for kiosk / shift-worker / regulated scenarios where local data persistence is a compliance liability.
- **Microsoft Dev Box** — the developer-targeted Cloud-PC-shaped sibling. Run alongside Windows 365 for the developer population on the same Intune admin surface.

## VAR positioning

- **Windows 365 sells on simplicity, not cost.** The line-item is one number per user per month — no VM SKU debates, no Reservations math, no autoscale parameters, no FSLogix profile-storage sizing. **For SMB and mid-market customers without an existing VDI operations capability, this matters more than the per-user price** vs a hypothetically-cheaper [[Azure Virtual Desktop]] estate. **Lead with operational simplicity, not headline cost — the right comparison is "what does it cost to run the desktops" (W365 license + zero ops) vs "what does it cost to run AVD" (Azure consumption + ops headcount + image management + autoscale tuning).**
- **The W365-vs-AVD diagnosis is the most important conversation in the desktop-virt category.** **Personal-desktop workloads** (knowledge workers, executives, dedicated machines, BYOD-replacement, contractor laptops in a regulated environment) are W365-shaped. **Multi-session pooled workloads** (call centers, claims processors, contact centers, shared task workers) are AVD-shaped. **The most common over-quote is reflexive AVD on a 30-person personal-desktop estate** that would be cheaper, simpler, and faster on W365 Enterprise. **The mirror over-quote is W365 on a 200-seat call center** that would be substantially cheaper as a multi-session AVD pool. **Diagnose first; quote second.**
- **Business vs Enterprise — the 300-seat ceiling is the cliff.** Business is the **right answer for SMBs ≤300 seats without an existing Intune deployment** — self-service buy, no M365 prereq, no Intune license to add. Enterprise is the **right answer for any organization on M365 E3+** (Intune + Entra ID P1 are already paid for) **or any deployment >300 seats**. **The Enterprise edition is the mainstream SKU**; Business is a niche fit for SMBs starting from scratch. Don't reflexively pick Business because it's "simpler" — for an existing M365-shop the incremental admin surface is minimal.
- **Frontline only beats Enterprise when ≥2 of 3 named users genuinely use the same license.** The 1:3 license sharing is real but conditional on usage shape. **3-shift call centers, 24×7 operations, contractor rotations** are genuine Frontline fits. **A single user per Cloud PC is just Enterprise at a worse per-license rate.** Run the math on the customer's specific shift pattern before reflexive-Frontline-pitching.
- **Windows Hybrid Benefit is a real but unsold lever.** Customers on M365 E3+ already have Windows 11 Enterprise entitlement — meaning they qualify for **Windows Hybrid Benefit on every Windows 365 Cloud PC they buy**, reducing the per-user price by roughly 16%. **This is rarely surfaced at quote time** unless the seller specifically attaches it; customers often pay full retail when they're entitled to the discount. **Always check qualifying-license attestation before quoting Windows 365 Enterprise pricing** — leaving 16% on the table for every user, every month, compounds quickly.
- **Annual commit beats monthly by ~17–20%.** Annual is the correct default for any production-stable Cloud PC population. **Don't reflexively quote monthly** — monthly is for short-term contractors, proof-of-concept rollouts, or seasonal-flex scenarios. The annual commit penalty for early termination is far cheaper than the cumulative monthly premium over 12 months.
- **Right-size the SKU — Premium is over-quoted.** Most knowledge-worker workloads run comfortably on **Standard ($41/mo)** — 2 vCPU / 8 GB RAM is enough for browser + Office + Teams + LOB apps. **Premium ($66/mo)** is for engineering / power-user workloads where 4 vCPU / 16 GB RAM is genuinely needed (large datasets, multiple concurrent virtual machines, video editing, CAD-adjacent workflows). Quoting Premium across a 200-seat knowledge-worker estate is a $50,000+/year overcharge on a basic-fit deployment.
- **Windows 365 Business has no Intune — the gotcha for any compliance conversation.** SMB customers who buy Business and then realize they need Intune-managed device compliance, configuration profiles, ASR rules, or Defender for Endpoint integration discover they need to **either add standalone Intune Plan 1 per user** or **migrate to Enterprise**. **Enterprise is usually cheaper than Business + standalone Intune.** Diagnose the compliance/management appetite before recommending Business.
- **Windows 365 Link is the kiosk / frontline / regulated-endpoint story.** A purpose-built locked-down endpoint with no local data, no local apps, no local admin — boots straight into the Cloud PC. **Real fit for shared workstations** (nurse stations, manufacturing-floor PCs, call-center desks, retail back-office), **regulated environments** (data can't leave the cloud), and **BYOD-replacement scenarios** (locked-down hardware instead of trusting the user's device). **Quote Link separately as hardware**; the per-user Windows 365 subscription is unchanged.
- **Microsoft Dev Box is the developer-specific cousin — quote separately for developer teams.** Customers with a meaningful developer population should evaluate **Microsoft Dev Box** instead of (or alongside) Windows 365 for the developer population. Dev Box has the developer image catalog, hibernation, and dev-team self-service that Windows 365 doesn't, and it's billed closer to an AVD-style consumption model. **Don't put 50 developers on Windows 365 Premium when Dev Box is the better-fit SKU.**
- **The cyber-insurance / compliance angle is real for net-new Windows 365 deals.** Cloud PCs eliminate the "lost laptop with PHI / PCI / IP" exposure entirely — there's nothing on the endpoint. For regulated industries (healthcare, financial services, defense contractors, professional services with HIPAA / GLBA / CMMC obligations), **Windows 365 + Windows 365 Link + Defender for Endpoint + Conditional Access is a demonstrable security-posture upgrade** that maps cleanly to most compliance frameworks.
- **Windows 365 Government is available but operationally distinct.** GCC / GCC High customers can run Windows 365 in sovereign Azure; **self-service purchase isn't available** (must go through licensing programs). Some commercial features lag behind sovereign-cloud parity (verify specific features at quote time).
- **Competitive landscape:**
  - **[[Azure Virtual Desktop]]** — Microsoft's multi-session sibling; complementary, not competitive. See "AVD vs W365" framing above.
  - **Microsoft Dev Box** — developer-specific cousin; complementary in customers with meaningful developer populations.
  - **Citrix DaaS / Citrix Cloud** — premium DaaS broker; sits on top of Azure VMs or on-prem. Wins in Citrix-shop history; loses on cost vs Windows 365 simplicity.
  - **VMware Horizon Cloud (Omnissa Horizon Cloud)** — VMware/Omnissa cloud DaaS; same shape as Citrix. Post-spinoff cost pressure is driving W365 evaluations at former Horizon shops.
  - **AWS WorkSpaces** — direct AWS single-session-Cloud-PC competitor. Customer pick typically follows their cloud investment.
  - **Google ChromeOS / Chromebooks + Google Workspace** — different OS family; competes for browser-first / SaaS-only workloads on cost grounds.
  - **Cameyo / Apporto / Frame (Dizzion) / Workspot / Nutanix Frame** — third-party DaaS providers. Niche.
- **Position vs competitors:** for Microsoft-shop customers (M365 E3+ tenants, Entra ID identity, Intune-managed endpoints), **Windows 365 Enterprise is the strongest fit on operational simplicity** — the integration with Intune, Entra Conditional Access, Defender for Endpoint, and Purview is native and zero-effort. **Don't undersell the Microsoft-tenant-native integration story** — it's the differentiator that flips the business case against Citrix / Horizon / WorkSpaces. For SMBs without M365, the **Windows 365 Business** standalone path is genuinely the simplest cloud-desktop pitch in the market.

## Related

- [[Azure Virtual Desktop]] — Azure-managed multi-session VDI sibling; complementary, not competitive
- [[Remote Desktop Services]] — on-prem session-virtualization predecessor; different operational model entirely
- [[Windows 11 Enterprise]] — the OS edition that runs on the Cloud PC; M365 E3+ entitles users to both
- [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 F3]] / [[Microsoft 365 Business Premium]] — the canonical bundles for Windows 365 Enterprise (Intune + Entra ID P1 included)
- [[Microsoft Intune]] — required for Enterprise / Frontline / Government editions; manages the Cloud PC estate
- [[Microsoft Entra ID]] — required identity layer; Conditional Access enforces MFA on Cloud PC sign-in
- [[Microsoft Defender for Endpoint]] — EDR for the Cloud PC estate; P1 or P2 appropriate
- [[Microsoft Purview Information Protection]] — sensitivity-label enforcement on Cloud PCs
- [[Microsoft Configuration Manager]] — legacy on-prem management; co-managed with Intune for hybrid-joined Cloud PCs

## External links

- [Windows 365 overview (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-365/overview)
- [Windows 365 Business pricing](https://www.microsoft.com/en-us/windows-365/business/compare-plans-pricing)
- [Windows 365 Enterprise pricing](https://www.microsoft.com/en-us/windows-365/enterprise/compare-plans-pricing)
- [Windows 365 Frontline pricing](https://www.microsoft.com/en-us/windows-365/frontline)
- [Windows 365 licensing (Microsoft licensing terms)](https://www.microsoft.com/licensing/product-licensing/windows-365)
- [Windows 365 Link overview (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-365/link/overview)
- [Windows 365 Enterprise documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-365/enterprise/)
- [Compare RDS, AVD, and Windows 365 (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/virtual-desktop/compare-remote-desktop-options)
- [Windows 365 Business sizing options (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-365/business/windows-365-business-sizing)
- [Windows 365 service description](https://learn.microsoft.com/en-us/windows-365/enterprise/service-description)
