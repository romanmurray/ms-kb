---
type: license
suite: D365
sku-family: Customer Service
aliases: [D365 CS license, Dynamics 365 Customer Service license]
best-for-roles:
  - "[[Customer Service Agent]]"
includes-products:
  - "[[Dynamics 365 Customer Service]]"
  - "[[Dynamics 365 Contact Center]]"
compatible-addons:
  - "[[Microsoft 365 Copilot]]"
  - "[[Power BI Pro]]"
  - "[[Power Apps]]"
tags: [license, d365, customer-service, ccaas]
url: https://www.microsoft.com/en-us/dynamics-365/products/customer-service
---

# Dynamics 365 Customer Service (licensing)

> Three-tier CRM for service orgs: Professional → Enterprise → Premium. Premium bundles Contact Center; alternatively, CS Enterprise customers can attach Contact Center at a discounted rate. Contact Center is also available standalone as three separate SKUs (Full / Digital / Voice) for non-D365-CS customers.

**Tiers & price (per user/month):**
- **CS Professional:** $50 — basic case management
- **CS Enterprise:** $105 — full CRM-side customer service
- **CS Premium:** $195 — CS Enterprise + Contact Center + base Copilot Credit capacity for four included agents
- **Contact Center (Full, standalone):** $110 — voice + digital + IVR + Copilot agent assist
- **Contact Center Digital (standalone):** $95 — digital-only (chat, SMS, email, social, Copilot)
- **Contact Center Voice (standalone):** voice-only tier — inbound/outbound, IVR, voice-channel Copilot
- **Contact Center, CS Enterprise attach:** ~$90 — existing CS Enterprise seats add full Contact Center at a distinct discounted rate

**Subsequent qualifying app:** $20/user/month (the universal D365 attach rate for CRM-side apps).

**Channels:** CSP/NCE, Web Direct (MCA-E), MPSA (USGCC tagged on CS Enterprise + Professional + Device SL — **no Premium tier in MPSA Availability**), EA/EAS/SCE (USGCC tagged on Enterprise + Device SL; full Premium + Contact Center variants), EES (Student Offering — academic-priced; EDU-specific Contact Center variants exist). **Not in OVOVS Availability**.
**Cross-agreement notes:**
- **CS Premium** is sold via MCA + EA only — **not in MPSA Availability**. Customers on MPSA wanting Premium-equivalent posture must take CS Enterprise + Contact Center attach (parity pricing, agent Copilot Credits billed separately).
- **Contact Center** SKUs (Full / Digital / Voice / Add-ons) appear in MCA + EA Availability; MPSA carries the CS-Enterprise-attach add-on but **not** the standalone Contact Center SKU. EES has EDU-specific Contact Center variants (CS Premium EDU, Contact Center EDU, Digital EDU, Voice EDU).
- **Customer Service Professional** (like Sales Professional) has reduced server use rights — no on-prem server install rights via D365 Plan / CE Plan paths. CS Enterprise/Premium do get server use rights.
- **OVOVS exclusion**: customers on Open Value/OVS/Open License do not get D365 server use rights regardless of tier.
- **Prices verified** against live MS pricing pages (April 2026). Contact Center Digital/Voice tier-specific standalone prices are no longer displayed on the consolidated D365 Contact Center marketing page — only the unified $110 Contact Center SKU is shown publicly. Digital/Voice tier breakouts may still exist as channel/quoting motions; verify at quote time.

**Out-of-seat metering.** Voice minutes on Contact Center are separately billed through **Azure Communication Services** (Azure Direct Routing preserves existing SIP carrier contracts). Autonomous agents run on separately-metered **Copilot Credits** — pre-purchased Copilot Credit Commit Units or pay-as-you-go against an Azure subscription. CS Premium is the only tier that includes base Copilot Credit capacity (see below); all other paths bill agents separately. Plan for three cost lines when Contact Center + agents are in scope on non-Premium paths: seats + voice minutes + Copilot Credits.

## VAR positioning
- 🔥 **Active 40% channel promo through Jun 30 2026.** CS Premium + Contact Center SKUs, CSP and EA only, not stackable (Oct 1 2025 – Jun 30 2026). Lead pricing lever for anything in the CS-Premium / Contact-Center family through Q2 2026.
- **Pro vs Enterprise.** Pro is the case-management-only tier for smaller service ops with no omnichannel or agent productivity needs. Enterprise is the default mid-market quote.
- **Premium vs Enterprise + Contact-Center-attach — parity pricing, content wins.** CS Enterprise ($105) + Contact Center attach (~$90) = ~$195/user/month, matching CS Premium ($195). Same price — Premium wins the default quote because it bundles **base Copilot Credit capacity for four included agents** ([[Case Management Agent]], [[Customer Intent Agent]], [[Customer Knowledge Management Agent]], [[Quality Evaluation Agent]]) that the attach path would bill separately through Copilot Credits. The attach path only makes sense when the customer has no plans to run those agents and wants to isolate Contact Center spend.
- **Contact Center standalone.** Positions against Five9, Genesys, NICE, Amazon Connect. Microsoft's "Contact Center without D365" pitch hinges on (a) CRM-agnostic layering (Salesforce Service Cloud, ServiceNow), (b) built-in Copilot agent assist at no additional SKU, (c) Azure Communication Services carrier flexibility via Direct Routing.
- **Don't double-light-up Copilot alongside Contact Center.** As of October 2025 the customer-service Copilot capability (see [[Service in Microsoft 365 Copilot]]) is bundled into [[Microsoft 365 Copilot]] at no additional cost — it is only relevant when the customer is running *third-party* contact centers + CRMs and wants Microsoft's AI in Outlook/Teams. If the customer is buying [[Dynamics 365 Contact Center]], Copilot agent assist is already built in — don't try to line-item the M365 Copilot capability on top as an incremental service value.
- **CRM-side competition.** CS Enterprise / Premium compete with Salesforce Service Cloud, ServiceNow Customer Workflows, Zendesk Suite. The Microsoft angle: M365 integration (Outlook/Teams-native surfaces), shared Dataverse with Sales, and Copilot/agent entitlements built into the tier rather than billed on top.

## Step-up paths
- **Professional → Enterprise** — the default upgrade when omnichannel (voice/digital routing) or Power BI / custom-app needs appear.
- **Enterprise → Premium** — the default path when Contact Center is in scope. Same price as Enterprise+attach (~$195), but Premium adds base Copilot Credit capacity for four agents.
- **Enterprise → Enterprise + Contact Center attach** — **only when the customer has no plans to run the four included agents.** Same total spend as Premium at the seat level, but agent Copilot Credits would be billed separately.
- **Contact Center standalone (no CS) → CS Enterprise + Contact Center attach** — when a non-D365-CS customer starts adopting Dataverse-native case management and wants to consolidate onto the Microsoft stack.

## Compatible add-ons
- 🎫 [[Microsoft 365 Copilot]] — lights up [[Service in Microsoft 365 Copilot]] for agents running third-party contact-center + CRM stacks (the Copilot capability itself is included at no additional cost with the M365 Copilot license). NOT additive to [[Dynamics 365 Contact Center]], which has Copilot agent assist built in (see VAR positioning above).
- 🎫 [[Power BI Pro]] and [[Power Apps]] — custom reporting and low-code extensions

## Includes (products)
- [[Dynamics 365 Customer Service]]
- [[Dynamics 365 Contact Center]] — bundled in CS Premium; separately SKU'd otherwise

## Includes (key features)
Grouped by tier:

**Professional**
- Case management
- Knowledge base
- Email / web routing

**Enterprise (adds to Pro)**
- Omnichannel routing (voice, digital, SMS)
- Custom apps + Power BI templates
- Advanced workflows

**Premium (adds to Enterprise)**
- Dynamics 365 Contact Center (Full) — see Includes (products) above
- **Base Copilot Credit capacity** for four included agents (billed separately via Copilot Credits on non-Premium paths):
  - Case Management Agent — GA
  - Customer Intent Agent — GA
  - Customer Knowledge Management Agent — GA
  - Quality Evaluation Agent — GA
- All four governed by Microsoft Agent 365 (GA'd 2026-05-01)

**Contact Center (all SKUs)**
- Copilot agent assist — native; no separate SKU

**Contact Center Full + Voice only**
- Inbound/outbound voice, IVR, voice-channel Copilot

**Contact Center Full + Digital only**
- Chat, SMS, email, social, digital Copilot agent assist

## Best for
- **Roles:** [[Customer Service Agent]]
- **Industries:** retail, financial services, telecom, healthcare, utilities — anywhere case volume + omnichannel routing are core
- **Company size:** Pro tier for <100 agents; Enterprise/Premium/Contact Center scale to enterprise operations

## External links
- [D365 Customer Service pricing](https://www.microsoft.com/en-us/dynamics-365/products/customer-service-pricing)
- [D365 Customer Service docs](https://learn.microsoft.com/en-us/dynamics365/customer-service/)
- [D365 Contact Center pricing](https://www.microsoft.com/en-us/dynamics-365/products/contact-center)
