---
type: license
suite: Licensing
sku-family: Programs
aliases: [VL, Microsoft Volume Licensing, Volume Licensing program]
related:
  - "[[Microsoft Customer Agreement]]"
  - "[[Software Assurance]]"
  - "[[Azure Licensing Overview]]"
  - "[[Azure Hybrid Benefit]]"
tags: [license, program, agreement, commercial-lever]
url: https://www.microsoft.com/en-us/licensing/licensing-programs/licensing-programs
---

# Volume Licensing

> Microsoft's **commercial purchase programs** for organizations buying software and cloud services in volume. Not a single product — a family of contract vehicles (MCA, EA, MPSA, CSP, OEM, Open Value) that determine *how* a customer purchases, *who* invoices them, and *what* discount and benefit structure applies. The active center of gravity in 2026 is the [[Microsoft Customer Agreement|MCA]] family; legacy [[#Enterprise Agreement (EA, sunsetting)|Enterprise Agreement]] is sunsetting for new business but continues for renewals.

## What it is

Volume Licensing is the umbrella term for any Microsoft commercial purchasing arrangement above retail / OEM. It governs:

- **Pricing** — list prices vs negotiated discounts vs partner-set pricing
- **Channel** — Microsoft direct vs partner (CSP) vs self-serve web
- **Contract terms** — perpetual purchase + [[Software Assurance|SA]] (legacy) vs subscription (modern)
- **Billing relationship** — Microsoft-direct invoicing vs partner-of-record invoicing
- **Benefits eligibility** — [[Azure Hybrid Benefit]], License Mobility, and other SA benefits flow from volume-licensed purchases, not from retail or OEM

Volume Licensing is **not** a pricing agreement by itself. The agreement governs the commercial envelope; specific prices come from price sheets, negotiated discounts, partner pricing, or Azure consumption meters.

## Active programs (2026)

### Microsoft Customer Agreement (MCA) — modern default

The current default purchasing path for new commercial customers. Perpetual, evergreen agreement (signed once, stays active). Three variants:

- **[[Microsoft Customer Agreement|MCA Online (Web Direct)]]** — self-serve via Azure portal / Microsoft commerce. List price, no negotiation. Typical customer profile: small org, ISV, startup.
- **[[Microsoft Customer Agreement|MCA-E (Enterprise)]]** — Microsoft-direct, negotiated-discount variant. Microsoft is seller of record. Dominant path for new enterprise Azure customers.
- **[[Microsoft Customer Agreement|MCA via CSP]]** — partner is seller of record; partner sets pricing, invoices, owns tier-1 support, retains margin. Bundled with partner-delivered managed services.

Within MCA, the **New Commerce Experience (NCE)** introduced in 2022 standardizes commitment terms (monthly with premium, annual, 3-year), cancellation windows (7-day for annual/3-year), and price-protection rules. NCE applies to M365 / D365 / Power Platform purchases on MCA — it's a billing-rules layer, not a separate program.

### Cloud Solution Provider (CSP)

Partner channel — independent of the underlying agreement type. Most CSP transactions today flow through **MCA via CSP**; some legacy CSP-only agreements still exist. CSP partners earn margin on resale, deliver tier-1 support, and typically attach managed services. Common attach for SMB and mid-market customers; also common for enterprises wanting a partner relationship alongside Microsoft-direct.

### Microsoft Products and Services Agreement (MPSA)

Non-EA volume program for mid-size to large customers. Mixes perpetual product purchases (with [[Software Assurance|SA]] attach option) and online services subscriptions on a single agreement. Unlike EA, no enterprise-wide commitment or 3-year term — purchase what you need when you need it. Microsoft has been steadily migrating MPSA customers to MCA-E, but MPSA remains available for customers with active perpetual-licensing buying patterns (especially [[SQL Server]] / [[Windows Server]] / [[Visual Studio]] purchases that haven't moved to subscription).

### Open Value / Open Value Subscription

Volume program for **SMB customers (5–249 seats)** without the volume to justify EA/MPSA. Two flavors:

- **Open Value** — perpetual licenses + [[Software Assurance|SA]], 3-year term, predictable annual payments
- **Open Value Subscription (OVS)** — pure subscription, 3-year term, lower per-year cost than Open Value but no perpetual rights at end of term

Microsoft is deprioritizing Open Value in favor of CSP for SMB — most new SMB customers land on CSP with MCA via CSP. Open Value remains available but receives less Microsoft sales attention.

### OEM (Original Equipment Manufacturer)

Pre-installed Microsoft software on hardware sold to end users — primarily Windows (Home / Pro / Enterprise) and consumer Office on PCs. Per-device, tied to the hardware, **not transferable**. No [[Software Assurance|SA]] attach. Counts as licensed but does not qualify for [[Azure Hybrid Benefit]] or License Mobility. Customers consolidating server estates often discover OEM licenses don't move to Azure — must be re-purchased under volume licensing for AHB eligibility.

### Web Direct / Pay-as-you-go

For Azure consumption only. Self-serve credit-card or invoice purchase via the Azure portal under MCA Online. No commitment, no negotiation, list price.

## Legacy programs (renewals only or sunsetting)

### Enterprise Agreement (EA, sunsetting)

Microsoft's traditional 3-year enterprise agreement with annual true-ups. Two enrollment shapes:

- **Enterprise Enrollment** — user-based subscription (M365, O365, D365, EMS)
- **Server and Cloud Enrollment (SCE)** — on-prem licensing-with-SA for [[Windows Server]], [[SQL Server]], [[System Center]], plus Azure consumption commit. The on-prem licensing path that supplied [[Software Assurance|SA]] benefits for hybrid customers.
- **Enterprise Subscription Enrollment (EAS)** — full subscription variant of Enterprise Enrollment

**Status:** Microsoft has restricted new EA sign-ups for most customer profiles since 2023. Existing EAs continue through their 3-year term. At renewal, Microsoft is steadily migrating eligible customers to MCA-E (with on-prem coverage continuing under SA). Customers with very large or specifically-shaped EA arrangements (heavy on-prem licensing-with-SA, federal, education) may still negotiate EA renewals. Product Terms continue to publish for **EA/EAS/SCE** as a single program family.

**The EA → MCA-E migration is the dominant enterprise renewal motion of 2024–2026.** See [[Microsoft Customer Agreement]] for the comparison.

### Open License (sales-closed, governs existing customers)

Microsoft stopped accepting new Open License purchases **December 31, 2021**; new SMB business was directed to CSP. **Open License is still in active Product Terms (publishing monthly through April 2026)** because it continues to govern existing customers' SA renewals on perpetuals purchased before the cutoff. New customers cannot enter Open License; existing OL customers can still renew SA on prior purchases (with a 90-day grace window after expiration, longer than other programs). Treat any "new business under Open License" mention in old proposals or templates as out-of-date — flag and replace with CSP.

### Select Plus / Select (sales-closed, governs existing customers)

Same shape as Open License. New Select Plus / Select agreements have not been accepted for years; Microsoft directed those customers to MPSA. **Product Terms continue to publish for the S/S+ program family** because existing customer agreements remain governed by current Product Terms. Treat Select Plus / Select in new-business contexts as out-of-date — but don't mistake live Product Terms publication for active sales availability.

### Microsoft Online Subscription Agreement (MOSA, legacy)

The legacy click-through purchase agreement for Microsoft Online Services (Office 365, etc.) before MCA. Largely superseded by **MCA Online** for new commercial customers. MOSA continues to publish in Product Terms for existing customers whose tenants haven't been migrated to MCA. Treat as a transparent legacy detail — most active commercial customers should be on MCA.

## How the programs differ — VAR cheat sheet

| Program | Term | Discount lever | Channel | Best for |
|---|---|---|---|---|
| **MCA Online** | Perpetual agreement, transactional | None (list price) | Self-serve | Small orgs, ISVs, startups |
| **MCA-E** | Perpetual agreement, evergreen | Microsoft-direct negotiated | Microsoft-direct | Enterprise, $1M+/yr cloud spend |
| **MCA via CSP** | Perpetual agreement | Partner-set | CSP partner | Customers wanting partner-delivered services + consolidated billing |
| **MPSA** | Perpetual agreement | Microsoft-direct, volume tiers | Microsoft / partner | Mixed perpetual + subscription mid-market |
| **EA (legacy)** | 3-year fixed term | Microsoft-direct, volume + commit | Microsoft / partner | Existing renewals; large on-prem-SA estates |
| **Open Value** | 3-year term | Volume tiers | Reseller / partner | SMB 5–249 seats, perpetual preference |
| **CSP** | Subscription | Partner-set | Partner | SMB, mid-market, services-led |
| **OEM** | Perpetual, device-bound | None | Hardware OEM | Per-device Windows / Office, no AHB |

## Where the program choice matters most

- **[[Azure Hybrid Benefit]] eligibility** — flows from [[Software Assurance|SA]] attach on perpetual licenses, OR from a [[Windows Server]] / [[SQL Server]] subscription license (Microsoft consolidated MCA Subscription Product Terms April 1, 2026 to grant subscription customers AHB rights equivalent to SA-covered perpetual customers). Available under EA / MPSA / Open Value / MCA. **Not available under OEM or Retail.** When a customer plans to migrate Windows Server / SQL Server workloads to Azure, audit their licensing source first — OEM purchases must be re-bought under volume licensing for AHB.
- **License Mobility** — moving server-application licenses (SQL Server, Exchange Server, SharePoint Server, etc.) to authorized cloud hosting partners. Requires [[Software Assurance|SA]] attach on a volume agreement. OEM and Retail not eligible.
- **Step-up rights** — moving from one edition to a higher edition (e.g., SQL Server Standard → Enterprise) at a discounted price. Requires [[Software Assurance|SA]].
- **From-SA upgrades / Spread payments** — only under EA / Open Value with [[Software Assurance|SA]].
- **Volume discount tiers (A, B, C, D)** — apply to EA, MPSA, Open Value. Don't apply to MCA-E (which uses negotiated commit-based discounts) or CSP (which uses partner-set pricing).

## Common VAR mistakes

- **Quoting under the wrong program at renewal.** Customers on legacy EA approaching renewal need an MCA-E vs CSP vs EA-renewal comparison, not a default EA renewal quote. Most enterprise customers renewing in 2025–2026 should be on MCA-E unless they have a specific shape (large on-prem-SA estates, federal, education) that justifies EA continuation.
- **Assuming all perpetual licenses qualify for [[Azure Hybrid Benefit|AHB]].** OEM and Retail-purchased Windows Server / SQL Server licenses don't qualify. Customers consolidating server estates to Azure often discover gaps — must rebuy under volume licensing or sunset workloads.
- **Treating MCA Online and MCA-E as the same agreement.** Both are MCA, but MCA Online is list price and MCA-E unlocks Microsoft negotiation. Customers growing past ~$250k/year Azure spend should engage Microsoft for MCA-E conversion — sitting on MCA Online leaves 5–15% negotiated discount on the table.
- **Letting CSP partner-of-record default at renewal.** Partner-of-record on a CSP agreement can be transferred without re-papering the underlying MCA. When a partner relationship sours or a competitive partner pursues displacement, the customer has more leverage than the incumbent partner's renewal pitch suggests.
- **Forgetting [[Software Assurance|SA]] tenure when modeling AHB.** [[Azure Hybrid Benefit|AHB]] eligibility requires active SA — if SA lapses, AHB lapses. Schedule SA renewal cycles to overlap with MCA-E commit negotiations so AHB continuity and Azure pricing are negotiated as one conversation.

## Related

- [[Microsoft Customer Agreement]] — the modern default agreement vehicle (MCA Online / MCA-E / MCA via CSP)
- [[Software Assurance]] — the benefits bundle attached to perpetual volume-licensed products
- [[Azure Licensing Overview]] — Azure-specific consumption + commit + discount levers
- [[Azure Hybrid Benefit]] — the highest-leverage SA benefit for hybrid customers

## External links

- [Microsoft Volume Licensing programs (overview)](https://www.microsoft.com/en-us/licensing/licensing-programs/licensing-programs)
- [Microsoft Customer Agreement (overview)](https://www.microsoft.com/licensing/docs/customeragreement)
- [Volume Licensing Service Center (VLSC)](https://www.microsoft.com/Licensing/servicecenter/)
- [Microsoft 365 admin center — billing accounts](https://admin.microsoft.com/)
- [Compare Volume Licensing programs (Microsoft)](https://www.microsoft.com/en-us/licensing/licensing-programs/compare-programs)
