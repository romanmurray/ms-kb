---
type: license
suite: Azure
aliases: [MCA, MCA-E, MCA Online, Customer Agreement]
part-of:
  - "[[Microsoft Azure]]"
tags: [license, agreement, commercial-lever]
---

# Microsoft Customer Agreement

> Microsoft's standard perpetual purchase agreement, replacing most Enterprise Agreement (EA) and MOSP scenarios for new cloud business. Three variants — MCA Online (self-serve), MCA-E (Microsoft-direct), MCA via CSP partner. Per-transaction T&Cs; no renewal cycle. The billing agreement under which [[Azure Reservations]], [[Azure Savings Plan for Compute]], and [[Azure Hybrid Benefit]] are purchased and applied.

## What it is

The Microsoft Customer Agreement (MCA) is Microsoft's modern, evergreen, per-transaction purchase agreement for commercial cloud and product purchases — Azure, Microsoft 365, Dynamics 365, Power Platform. Signed once (electronically), then stays in place while active purchases exist. Replaces the EA's 3-year term with rolling purchase activity.

MCA is NOT a pricing agreement. Prices come from standard price sheets, negotiated discounts (MCA-E), partner pricing (CSP), or the consumption meters of the purchased service. MCA governs the T&Cs under which purchases happen — the commercial relationship envelope, not the line-item cost.

## Variants

- **MCA Online (web direct)** — self-serve via the Azure portal or Microsoft commerce experiences. No negotiated discounts, list price, credit card or invoice. Appropriate for small customers, ISVs, startups, or any scenario where deal velocity beats procurement discipline.
- **MCA-E (Enterprise)** — Microsoft-direct, negotiated-discount variant. Microsoft is seller of record; Microsoft invoices the customer. The dominant path for new enterprise Azure customers replacing EA.
- **MCA via CSP (partner-led)** — Cloud Solution Provider partner is the seller of record. Partner sets pricing, invoices, owns tier-1 support, retains margin. Typically bundled with partner-delivered managed services.
- **Legacy: Enterprise Agreement (EA)** — 3-year term with annual true-ups. Microsoft is steadily migrating eligible EA customers to MCA-E at renewal; new EA sign-ups are restricted for most customer profiles. Most new enterprise customers land on MCA-E or CSP.

## Commercial terms

- **Term** — perpetual. No renewal cycle; the agreement stays active while purchases exist.
- **Commitment** — none required at the agreement level. Any commitment comes from individual purchases ([[Azure Reservations]], M365 annual subscriptions, Azure consumption commits).
- **Azure consumption commit (ACC)** — available under MCA-E, replacing the EA's Monetary Commitment. Typically 1- or 3-year usage-only commit; no minimum drawdown penalty (unlike some legacy EA shapes).
- **Billing cadence** — monthly (MCA-E and CSP); on-demand for MCA Online.
- **Support model** — Unified Support available under MCA-E (direct from Microsoft). CSP partners typically provide tier-1 support themselves and escalate to Microsoft Premier/Unified behind the scenes.

## When to choose MCA-E vs CSP vs MCA Online (VAR lens)

- **MCA Online** — customers under ~$250k/year cloud spend with no need for negotiated discounts, a named partner, or Unified Support. Deal motion in hours, not weeks.
- **MCA via CSP** — customers who want partner-managed services, consolidated billing across Azure + M365 + third-party, and a partner as the first line of support. Partner margin is built into price; customer trades pricing transparency for services coverage and relationship depth.
- **MCA-E (Microsoft-direct)** — large enterprises with internal cloud FinOps capability, direct-to-Microsoft negotiation leverage, and preference for Microsoft as the billing relationship. Typical threshold: >$1M/year Azure spend.
- **Hybrid (MCA-E + CSP services)** — MCA-E for the billing and negotiated Microsoft discount, a services partner engaged separately without resale markup. Increasingly common for mid-market and larger customers who want the MCA-E pricing AND partner delivery without paying both costs.

## How MCA interacts with the discount levers

All three Azure discount levers are agreement-agnostic at the technical level — they apply to Azure consumption regardless of whether it bills through MCA-E, CSP, EA, or MCA Online. The agreement affects *who earns margin* and *how flexibly the customer can negotiate*, not *whether the discount applies*.

- **MCA + [[Azure Reservations]]** — purchasable under any MCA variant. CSP partners earn margin on Reservation resale; MCA-E direct passes Microsoft's published discount straight to the customer. EA similarly.
- **MCA + [[Azure Savings Plan for Compute]]** — purchasable under any MCA variant. Partner margin in CSP is typically thinner than on Reservations; factor this into channel strategy.
- **MCA + [[Azure Hybrid Benefit]]** — AHB eligibility is tied to the underlying [[Software Assurance]] (on perpetuals) OR a [[Windows Server]] / [[SQL Server]] subscription license (Microsoft consolidated MCA Subscription Product Terms April 1, 2026 to grant subscription customers AHB rights equivalent to SA-covered perpetual customers), NOT to the MCA itself. Customers with SA on a legacy EA for on-prem licensing can apply AHB to Azure purchased through a new MCA-E or CSP. The on-prem and cloud agreements are independent.

## Common mistakes (VAR lens)

- **Letting an EA auto-renew when MCA-E is the better path** — Microsoft sellers often default to "renew what you have" for EA customers. For customers with variable Azure consumption, stable M365 seat counts, and no need for EA-specific benefits (Server & Cloud Enrollment's on-prem licensing bundle), MCA-E typically delivers cleaner monthly billing and more consumption flexibility. Don't renew EA just because it's familiar — model MCA-E against the actual renewal quote.
- **Flipping MCA-E → CSP mid-term without modeling margin impact** — CSP partner pricing includes partner margin (varies by product and partner). A customer moving from MCA-E to CSP for services coverage may see the Azure line rise, offset by partner-delivered services. Model total cost (Azure + services), not just the Azure line, before greenlighting the switch.
- **Assuming MCA Online is the cheapest option past a threshold** — MCA Online is list price with no negotiation. MCA-E unlocks Microsoft negotiation. Customers who grow past ~$250k/year Azure spend should engage Microsoft for MCA-E conversion; sitting on MCA Online past that threshold leaves negotiated discount on the table — often 5-15% on the Azure line alone.
- **Not aligning SA tenure with MCA-E negotiation cycles** — on-prem Software Assurance (under EA, Open, or MPSA) renews independently from MCA-E. Schedule SA renewals and MCA-E consumption commits to overlap so AHB eligibility and Azure commitments can be negotiated as one conversation, not two separate fire drills 18 months apart.
- **Treating CSP partner-of-record as immutable** — customers can change CSP partners under the same MCA without re-papering the underlying agreement. Don't assume a customer must move off MCA to change services partner; partner-of-record transfers are mechanical. This matters when a partner relationship sours or when a new partner wins competitive displacement.
- **Missing that CSP direct bills can exceed Microsoft-direct MCA-E for reserved-heavy customers** — for customers whose Azure spend is dominated by Reservations + Savings Plan + Hybrid Benefit (not services/support), CSP margin layered on top of Microsoft pricing can exceed what MCA-E delivers direct. Always model the customer profile: services-heavy → CSP; commodity-consumption-heavy → MCA-E.

## External links

- [Microsoft Customer Agreement (overview)](https://www.microsoft.com/licensing/docs/customeragreement)
- [Microsoft Learn — Understand your Microsoft Customer Agreement billing account](https://learn.microsoft.com/en-us/azure/cost-management-billing/understand/mca-overview)
- [Microsoft — Transition from EA to MCA](https://learn.microsoft.com/en-us/azure/cost-management-billing/manage/mca-setup-account)
- [Microsoft Partner Center — MCA for CSP partners](https://learn.microsoft.com/en-us/partner-center/customers/microsoft-customer-agreement)
