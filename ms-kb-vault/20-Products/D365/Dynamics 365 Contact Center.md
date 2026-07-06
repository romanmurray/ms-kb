---
type: product
suite: D365
category: crm
pillars: [Dynamics-365]
deployment-model: [cloud]
in-skus: [D365-Customer-Service]
aliases: [D365 Contact Center]
related:
  - "[[Dynamics 365 Customer Service]]"
  - "[[Case Management Agent]]"
  - "[[Customer Intent Agent]]"
  - "[[Microsoft Agent 365]]"
tags: [product, d365, ccaas]
url: https://learn.microsoft.com/en-us/dynamics365/contact-center/
---

# Dynamics 365 Contact Center

> Standalone CCaaS (Contact Center as a Service) — voice, digital channels (chat, SMS, email, social), IVR, agent assist via Copilot. Layers on existing CRMs (Salesforce, ServiceNow) without requiring D365 Customer Service.

## Current offers
- 🔥 **40% channel promo — Oct 1 2025 – Jun 30 2026.** Applies to Contact Center (full), Contact Center Digital, Contact Center Voice, and [[Dynamics 365 Customer Service]] Premium. CSP and EA channels only; not stackable with other discounts. Lead pricing lever for anything in the Contact Center family through Q2 2026.

## Tiers
- 🎫 **Contact Center** (Full) — $110/user/month (paid yearly) — voice + digital channels + IVR + Copilot agent assist
- 🎫 **Contact Center Digital** — $95/user/month — digital-only: chat, SMS, email, social, Copilot agent assist (no voice). No longer displayed on the consolidated Contact Center marketing page; verify against quoting tools at gate time.
- 🎫 **Contact Center Voice** — voice-only tier — inbound/outbound voice, IVR, voice-channel Copilot. Standalone price not displayed on the public marketing page; channel/quoting motion only.
- 🎫 **Customer Service Enterprise attach** — ~$90/user/month — [[Dynamics 365 Customer Service]] Enterprise license holders add full Contact Center functionality at a discounted rate vs the $110 standalone price. Distinct discount from the generic D365 $20 multi-app attach below.

> Contact Center (Full) $110 verified against [Contact Center pricing page](https://www.microsoft.com/en-us/dynamics-365/products/contact-center), April 2026. Digital/Voice tier-specific prices and CS Enterprise attach are no longer on the consolidated marketing page — figures reflect the [[40-Licensing/D365/Dynamics 365 Customer Service|Customer Service license note]]; verify against quoting tools at gate time. Licensing details (channels, MPSA exclusion of standalone Contact Center, EDU variants) on the same license note.

## Voice billing
Voice minutes are billed separately via **Azure Communication Services** — metered usage, not bundled into the $110 seat price. Existing carrier contracts can be preserved through **Azure Direct Routing**, letting customers keep their SIP trunks instead of forcing a cutover to Microsoft-supplied calling plans.

## Copilot in Contact Center
"Copilot agent assist" in each tier above is **native** — no separate Copilot SKU required for contact-center agents. Adjacent Microsoft Copilot products that VARs may hear in the same conversation but which are distinct:

- [[Service in Microsoft 365 Copilot]] — **different buyer.** For customers running third-party contact center + CRM (Salesforce Service Cloud, ServiceNow, Zendesk) who want Microsoft's Copilot layer in Outlook/Teams; delivered at no additional cost via the agent's [[Microsoft 365 Copilot]] license (Oct 2025+). If Contact Center is the contact center, the capability is not applicable — Copilot agent assist is already built in.
- **Service Agent in Microsoft 365 Copilot** — preview, Mar 2026. Distinct product: deeper D365 Customer Service integration delivered through the M365 Copilot surface. Aligns with the broader [[Microsoft Agent 365]] framing; watch for GA date.

**Agent metering.** Autonomous agents ([[Case Management Agent]], [[Customer Intent Agent]], etc.) run on separately-metered **Copilot Credits** — pre-purchased **Copilot Credit Commit Units** or pay-as-you-go against an Azure subscription. Distinct from the Contact Center seat price; plan for two cost lines when agents are in scope.

## Attach pricing
Subsequent qualifying D365 apps for the same user attach at **$20/user/month** (universal D365 CRM-side attach rate per MCA Product Terms). The Customer Service Enterprise → Contact Center attach above is a distinct CS-Enterprise-specific rate on top of that generic framework.

## Built on
- [[Microsoft Dataverse]]

## Where it surfaces
- Customer Service workspace — omnichannel agent surface when Contact Center is paired with [[Dynamics 365 Customer Service]]
- Standalone Contact Center workspace — agent surface when Contact Center layers on Salesforce / ServiceNow / Zendesk (no D365 CS in scope)
- Microsoft Teams — voice channel, queues, Teams-as-a-channel for agent escalation, supervisor monitoring
- IVR designer — bot flows authored in [[Copilot Studio]] / Power Virtual Agents
- Voice channel — inbound/outbound carried by Azure Communication Services
- Digital channels — chat, SMS, email, and social (Facebook Messenger, Twitter/X, WhatsApp Business, Apple Messages for Business, Google's Business Messages)
- Supervisor dashboard — real-time queue metrics + agent-state monitoring + barge/whisper
- Power BI — Contact Center Analytics workspace (call volume / handle time / abandonment / CSAT)
- Native Copilot agent assist — in every tier; no separate Copilot SKU required for contact-center agents

## Not the same as
| Product | What it is | Relationship |
|---|---|---|
| [[Dynamics 365 Customer Service]] | Service-side CRM — case records, knowledge base, queues, SLA tracking | Contact Center is the **channels and voice infrastructure** that delivers conversations into Customer Service (or into Salesforce / ServiceNow / Zendesk). Different product, separately sold. CS Premium **bundles** Contact Center Full; CS Enterprise can attach Contact Center for ~$90. |
| [[Teams Phone]] | Internal business phone — employee-to-employee calling, inbound/outbound PSTN | Contact Center **Voice** is customer-to-business contact routing (IVR, queues, agent-assist, recording). Teams Phone is not a contact center. Frequently conflated. |
| Genesys Cloud CX | Direct CCaaS competitor — category leader | Genesys leads in standalone CCaaS evaluations. Contact Center wedge is Microsoft-shop preference + Teams attach + Copilot agent assist included. |
| Five9 | Direct CCaaS competitor; Salesforce-Service-Cloud-friendly | Common pairing with Salesforce Service Cloud. Contact Center wedge is Microsoft-shop preference + native CS bundling. |
| NICE CXone | Direct CCaaS competitor; analytics + WFM + recording strength | Strong WFM + analytics; Contact Center wedge is M365 attach + Copilot bundling. |
| Amazon Connect | Pay-as-you-go CCaaS; AWS-shop wedge | No per-seat license — purely consumption-priced (per-minute + per-message). Contact Center wedge is per-seat predictability + M365-shop preference. |
| Zoom Contact Center | Zoom Phone CCaaS adjacency | Ramping in Zoom-Phone-anchored customers; Contact Center wedge is Microsoft Teams attach. |
| Cisco Webex Contact Center | Cisco-shop wedge | Common in legacy Cisco UCCX/UCCE migrations. Contact Center wedge is Microsoft-shop preference. |
| Talkdesk / 8x8 / RingCentral CCaaS | Mid-market specialists | Lower-cost mid-market CCaaS. Contact Center wedge is Copilot agent assist + CS bundling + M365 attach. |
| Customer Service Voice (legacy) | Standalone voice SKU before the 2024 Contact Center re-platform | Retired. Customers asking about it are pointing at what's now Contact Center Voice. Redirect explicitly. |
| Contact Center Digital ($95) and Voice (price-not-displayed) standalone tiers | Tier-specific SKUs no longer on the consolidated marketing page | Channel/quoting motion only — verify against quoting tools at gate time. The unified $110 Contact Center SKU is the only tier on the public page. |
| MPSA standalone availability | Channel availability gap | Contact Center as a standalone SKU is **not in MPSA**. CS Premium (which bundles Contact Center) is in MPSA but excluded from MPSA per the license note carve-out — verify channel matrix at quote time. |
| The four CS-Premium-bundled agents (Case Management / Customer Intent / Customer Knowledge Management / Quality Evaluation) | Autonomous agents bundled with CS Premium | Bundled with **CS Premium**, not Contact Center. Autonomous use beyond bundled capacity is metered via [[Copilot Credits]]. Don't confuse with Contact Center's native agent assist (which is the in-tier Copilot for human agents). |

## Talking points (VAR lens)
- **40% channel promo Oct 1 2025 – Jun 30 2026.** Applies to Contact Center (full), Contact Center Digital, Contact Center Voice, and CS Premium. CSP and EA channels only; not stackable. Lead pricing lever for anything in the Contact Center family through Q2 2026.
- **$110 standalone is competitive with Genesys / Five9 / NICE per-seat list.** Native Copilot agent assist is a real differentiator at the price point — competitors charge separately for AI agent-assist or partner-source it.
- **Contact Center Digital $95 visibility gap.** No longer on consolidated marketing page; only the unified $110 tier is shown publicly. Verify against quoting tools at gate time before quoting Digital-only.
- **Contact Center Voice price not on public page.** Voice-only tier is channel/quoting motion only — same verify-at-gate caveat.
- **CS Enterprise → Contact Center attach ~$90.** A CS-Enterprise-specific discount rate distinct from the $20 universal D365 attach. Not on consolidated marketing page; verify against quoting tools.
- **Universal $20 D365 attach.** Contact Center can attach to other D365 apps for the same user at $20/u/mo per MCA Product Terms — distinct from the CS-Enterprise-attach.
- **Voice-minute metering is the most-missed line item.** Voice minutes billed separately via Azure Communication Services (metered usage, **not bundled** into the $110 seat price). Customers consistently miss this — surface in every quote with an order-of-magnitude estimate.
- **Azure Direct Routing preserves existing carrier contracts.** Customers don't have to cut over to Microsoft-supplied calling plans; existing SIP trunks stay. Real wedge for telco-procurement-anchored enterprises.
- **Native Copilot agent assist in every tier.** No separate Copilot SKU required for contact-center agents — distinct from [[Service in Microsoft 365 Copilot]] which is for **third-party** contact centers (Salesforce / ServiceNow / Zendesk).
- **Service in M365 Copilot — different buyer.** Bundled with [[Microsoft 365 Copilot]] at no additional cost (Oct 2025+). For customers running third-party CCaaS who want Microsoft's Copilot in Outlook/Teams. Not for Contact Center customers (where agent assist is already native).
- **Service Agent in M365 Copilot (preview Mar 2026).** Deeper D365 CS integration via the M365 Copilot surface. Aligns with [[Microsoft Agent 365]] framing — watch for GA.
- **Autonomous agents are metered via [[Copilot Credits]].** Pre-purchased Copilot Credit Commit Units or pay-as-you-go against an Azure subscription. Distinct from the Contact Center seat price — plan two cost lines when agents are in scope.
- **[[Microsoft Agent 365]] governance (GA'd May 1, 2026).** Autonomous agents in Contact Center scenarios go through Agent 365 governance.
- **Channel availability.** MCA / EA / EAEASSCE — not in MPSA standalone. CS Premium bundling path also excluded from MPSA per the license note carve-out.
- **Competitive landscape.** Genesys Cloud CX (category leader), Five9, NICE CXone, Amazon Connect (AWS-shop), Cisco Webex Contact Center (Cisco-shop), Zoom Contact Center, Talkdesk, 8x8 Contact Center, RingCentral Contact Center, Salesforce Service Cloud Voice (Salesforce-CCaaS adjacency). Contact Center wins on Microsoft-shop preference + native Copilot agent assist + CS bundling; loses on standalone-CCaaS-vendor maturity to Genesys/Five9/NICE.

## Related
- [[Dynamics 365 Customer Service]] — the CRM side; Contact Center can attach to Enterprise/Premium tiers
- [[Case Management Agent]] — autonomous case creation and triage
- [[Customer Intent Agent]] — intent detection across service conversations
- [[Microsoft Agent 365]] — governance layer for the service-side autonomous agents (GA'd 2026-05-01)

## External links
- [Contact Center pricing](https://www.microsoft.com/en-us/dynamics-365/products/contact-center)
- [Contact Center docs](https://learn.microsoft.com/en-us/dynamics365/contact-center/)
