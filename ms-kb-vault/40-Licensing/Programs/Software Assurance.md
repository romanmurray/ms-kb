---
type: license
suite: Licensing
sku-family: Programs
aliases: [SA, Microsoft Software Assurance]
related:
  - "[[Volume Licensing]]"
  - "[[Microsoft Customer Agreement]]"
  - "[[Azure Hybrid Benefit]]"
  - "[[Azure Licensing Overview]]"
tags: [license, program, agreement, commercial-lever]
url: https://www.microsoft.com/en-us/licensing/licensing-programs/software-assurance-default
---

# Software Assurance

> The **benefits bundle attached to perpetual licenses** purchased under [[Volume Licensing]]. Adds version-upgrade rights, [[Azure Hybrid Benefit]] eligibility, License Mobility, step-up rights, planning services, and training vouchers — for an annual fee typically **~25–29% of the underlying license cost**. The single highest-leverage line item for hybrid Microsoft customers — losing SA tenure means losing AHB, License Mobility, and edition-upgrade flexibility simultaneously.

## What it is

Software Assurance (SA) is **not a product**. It's a benefits package layered on top of a perpetual license, purchased annually as an attach. Once SA is attached:

- The underlying license is "covered" for the SA term (typically aligned with the volume agreement's renewal cycle)
- The customer accrues a set of benefits that depend on the product (Windows Server, SQL Server, Office Pro Plus, etc. each have product-specific SA benefit sets)
- When SA lapses, the perpetual license remains valid for the version owned — but the benefits stop. **AHB stops, License Mobility stops, version-upgrade rights stop.**

SA only applies to **perpetual licenses bought under volume licensing** ([[Volume Licensing#Microsoft Customer Agreement (MCA) — modern default|MCA]], EA, MPSA, Open Value). It does **not** apply to:

- Subscription products ([[Microsoft 365 E3|M365]], [[Office 365 E3|O365]], [[Dynamics 365 Sales|D365]], [[Power BI Pro|Power Platform]] subscriptions) — many SA-equivalent benefits are baked into the subscription itself
- OEM-licensed software (pre-installed Windows / consumer Office on hardware)
- Retail / FPP boxed software
- Azure consumption (Azure has its own commit/discount model — no SA concept on Azure itself, but Azure *consumes* SA benefits via AHB on covered Windows Server / SQL Server licenses)

## The SA benefits (current 2026 picture)

### Tier 1 — the high-value benefits

These are the reason customers pay for SA. Lose these and SA isn't worth the annual fee.

- **[[Azure Hybrid Benefit]] (AHB)** — bring on-prem [[Windows Server]] and [[SQL Server]] licenses with active SA to Azure for materially reduced VM compute pricing (Windows Server: pay Linux rate + waive Windows premium; SQL Server: bring license benefit at varying levels). **The single highest-value SA benefit for cloud-migrating customers.** AHB is also extended to specific other clouds (AWS / GCP) under Microsoft's broader Mobility rules; verify per workload.
- **License Mobility** — move qualifying server-application licenses (SQL Server, Exchange Server, SharePoint Server, BizTalk Server, Dynamics on-prem) to **authorized cloud hosting partners** without buying new licenses. Does **not** cover Windows Server (that's AHB territory). Useful for customers consolidating from self-hosted to third-party-hosted before moving to Azure / AWS / GCP.
- **New Version Rights** — automatic upgrade to new product versions released during the SA term. Critical for [[Windows Server]] / [[SQL Server]] / [[Visual Studio]] perpetual customers. **Less relevant** for subscription-product customers (M365 / D365) who already get always-current versions via subscription.
- **Step-up rights** — discounted upgrade between editions during the SA term (e.g., [[SQL Server Standard]] → [[SQL Server Enterprise]], [[Windows Server Standard]] → [[Windows Server Datacenter]]). Saves materially vs buying the higher edition outright. Particularly relevant for customers consolidating VMs onto [[Windows Server Datacenter]] (unlimited virtual OSEs).

### Tier 2 — useful but limited

- **24x7 Problem Resolution Support** — a small bundle of included support incidents for SA-covered products. Most enterprise customers have separate Unified Support / Premier Support contracts that supersede this benefit.
- **Disaster Recovery / Cold DR rights** — for some products (notably [[SQL Server]] and [[Windows Server]]), SA grants the right to run a passive failover instance at no additional license cost under specific conditions (cold/warm standby, not active read-write replicas). The SQL Server SA benefit specifically covers failover servers; verify edge cases against current Product Terms.
- **From-SA Upgrades / Spread Payments** — pay for licenses over the agreement term rather than upfront. Cash-flow lever, not a discount.

### Retired / phased-out benefits

- **Planning Services** — retired from SA benefits **February 1, 2021** (per Product Terms). Formerly: Microsoft Deployment Planning Services, Office Deployment Planning Services, SharePoint Deployment Planning Services. Some legacy Microsoft documentation and old SA quote templates still mention them — flag and replace.
- **Training Vouchers** — retired from SA benefits **February 1, 2021** (per Product Terms). Formerly: funded technical training days at Microsoft Learning Partners, allocated by SA points. Same flag-and-replace situation as Planning Services.
- **Home Use Program (HUP)** — retired April 30, 2023. Previously allowed employees of SA-covered organizations to install Office at home for a small fee. Replaced by Microsoft 365 Family discounts in some regions.
- **Roaming Use Rights** (Office) — pre-cloud-era benefit; functionally replaced by Microsoft 365 subscription portability.
- **Office Multi-Language Pack** — retired; replaced by built-in language packs in Microsoft 365 Apps.
- **TechNet Subscription** — retired 2014. References still appear in old SA documentation.

References to retired benefits still appear in legacy Microsoft documentation and old SA quote line items — flag and replace.

## Pricing model

- **SA cost is a percentage of the underlying license price**, paid annually for the agreement term (typically 3 years on EA / Open Value / MPSA, evergreen on MCA when SA-eligible perpetuals are part of the agreement).
- **Typical range: ~25-29%** of the perpetual license list price per year. Varies by product (server SKUs typically higher percentage, client SKUs lower) and by program (volume tier discounts apply).
- **Example math (illustrative, verify at quote time):** [[Windows Server Datacenter]] perpetual (16 cores) at ~$6,155 list → SA add ~$1,540/year → 3-year SA spend ~$4,620 on top of the underlying license. Compare against the AHB savings on the Azure side (typically the AHB savings recoup SA cost within 12–18 months for actively-migrating customers).
- **SA must be attached at license purchase or within 90 days.** Adding SA to existing licenses outside that window typically requires re-buying the license — a frequent source of customer surprise.

## What doesn't have SA — and how those products deliver equivalents

| Product / agreement | SA equivalent |
|---|---|
| **[[Microsoft 365 E3|Microsoft 365]] / [[Office 365 E3|Office 365]] subscriptions** | Always-current versions, included support tier, included CALs, no per-version upgrade fee — built into the subscription |
| **[[Dynamics 365 Sales|Dynamics 365]] subscriptions** | Always-current versions, included Tier 1 support (Premier/Unified additions on top) |
| **[[Power BI Pro|Power Platform]] subscriptions** | Always-current, no SA concept |
| **Azure consumption** | No SA concept; Azure *consumes* SA benefits via [[Azure Hybrid Benefit|AHB]] on covered Windows Server / SQL Server perpetuals |
| **OEM / Retail / FPP** | None. **Cannot attach SA. Cannot use AHB or License Mobility.** Customers must rebuy under volume licensing for cloud migration eligibility. |

## VAR positioning

- **Lead with [[Azure Hybrid Benefit|AHB]] when modeling SA value.** For customers running [[Windows Server]] or [[SQL Server]] on-premises and planning Azure migration, AHB is the dominant SA benefit by economic value. SA cost typically pays for itself within 12–18 months of Azure consumption on covered cores. **Always model AHB savings against SA cost** — many customers see SA as overhead until you put the AHB number on the slide.
- **Watch for SA tenure gaps at renewal.** SA must be continuously renewed to retain AHB and License Mobility. A lapsed SA period invalidates AHB on the affected licenses; reactivating SA later may require re-buying. Renewals coordination is the highest-leverage hygiene activity for hybrid customers — schedule SA renewal alongside [[Microsoft Customer Agreement|MCA-E]] commit negotiations and Azure consumption modeling so all three are negotiated together.
- **Step-up rights are underused.** Customers running [[Windows Server Standard]] who consolidate VMs onto fewer hosts often need [[Windows Server Datacenter]] (unlimited virtual OSEs vs Standard's 2 virtual OSEs per pair). Step-up rights under SA are materially cheaper than buying Datacenter outright. Audit the customer's virtualization density before quoting Datacenter at full list.
- **Don't position SA on retired benefits.** Planning Services and Training Vouchers were retired from SA February 1, 2021 — old proposal templates may still list them. Position SA on AHB / License Mobility / Version Rights / Step-up; flag and remove any retired-benefit references in renewal collateral.
- **Customers moving fully to subscription products lose the SA conversation.** Once a customer has migrated [[Windows Server]] / [[SQL Server]] workloads to PaaS ([[Azure SQL]], [[Azure Virtual Machines|App Service]], managed services), SA on the underlying perpetuals stops earning AHB on cores that no longer exist. **SA renewal value collapses for these customers** — at next renewal, model whether SA continues to make sense or whether the perpetual+SA spend is better redirected to subscription / consumption.
- **OEM/Retail customers planning Azure migration need a rebuy conversation.** OEM-licensed Windows Server can't carry AHB. Customers about to migrate workloads to Azure need to budget for re-licensing under [[Volume Licensing|volume licensing]] with SA before the migration starts. Common surprise late in the migration process — flag early.

## Related

- [[Volume Licensing]] — the umbrella program family that SA attaches to
- [[Microsoft Customer Agreement]] — the modern agreement vehicle under which SA-eligible perpetuals are purchased today
- [[Azure Hybrid Benefit]] — the dominant SA-derived benefit for cloud-migrating customers
- [[Azure Licensing Overview]] — Azure-side discount levers (Reservations, Savings Plan) that compose with AHB

## External links

- [Microsoft Software Assurance overview](https://www.microsoft.com/en-us/licensing/licensing-programs/software-assurance-default)
- [Software Assurance benefits (Microsoft)](https://www.microsoft.com/en-us/licensing/licensing-programs/software-assurance-by-benefits)
- [License Mobility through Software Assurance](https://www.microsoft.com/en-us/licensing/licensing-programs/software-assurance-license-mobility)
- [Azure Hybrid Benefit (Microsoft)](https://azure.microsoft.com/en-us/pricing/hybrid-benefit/)
- [Microsoft Product Terms (Universal License Terms / Software Assurance benefits)](https://www.microsoft.com/licensing/terms/)
