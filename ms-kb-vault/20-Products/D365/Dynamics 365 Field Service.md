---
type: product
suite: D365
category: crm
pillars: [Dynamics-365]
deployment-model: [cloud]
in-skus: [D365-Field-Service]
aliases: [D365 Field Service]
related:
  - "[[Dynamics 365 Customer Service]]"
  - "[[Service in Microsoft 365 Copilot]]"
  - "[[Microsoft Cloud for Manufacturing]]"
tags: [product, d365, field-service]
url: https://learn.microsoft.com/en-us/dynamics365/field-service/
---

# Dynamics 365 Field Service

> Mobile workforce dispatch and management — work orders, scheduling optimization, technician mobile app, IoT-triggered proactive service, mixed-reality assist.

## Tiers
- 🎫 **Dynamics 365 Field Service** — $105/user/month (paid yearly) — full product for dispatchers, technicians, and supervisors: work order management, scheduling, mobile app, IoT, Remote Assist
- 🎫 **Field Service Contractor** — $50/user/month (paid yearly) — reduced-rights tier for third-party/contingent technicians (view and update assigned work orders only). Per MCA Product Terms, Contractor SLs may be assigned **only to vendors/contractors with Microsoft Entra ID guest accounts** — never to employees.

> Prices verified against [Field Service pricing page](https://www.microsoft.com/en-us/dynamics-365/products/field-service-pricing), April 2026. Licensing details (channels, Contractor eligibility restriction, Resource Scheduling Optimization metering, cross-agreement notes) on [[40-Licensing/D365/Dynamics 365 Field Service|the Field Service license note]].

## Attach pricing
Subsequent qualifying D365 apps for the same user attach at **$20/user/month** (universal D365 CRM-side attach rate per MCA Product Terms). Field Service is commonly attached to [[Dynamics 365 Customer Service]] when the service-desk → on-site-dispatch workflow is unified in one system.

## Mixed reality
- **Remote Assist** — included with Field Service. Hands-free annotated video assist for technicians; runs on HoloLens or mobile devices. This is the main commercial delivery path for HoloLens 2 as the device itself sunsets.

## Built on
- [[Microsoft Dataverse]]

## Where it surfaces
- Field Service Dispatch workspace — web-based dispatch surface for schedulers
- Field Service mobile app (iOS / Android) — primary technician surface; offline-capable for low-connectivity field work
- Outlook — work order + appointment integration, calendar-based dispatch view for back-office staff
- Microsoft Teams — technician-dispatcher comms, Remote Assist surface, Teams calls inside the mobile app
- Schedule board — drag-and-drop dispatch + RSO-optimized auto-scheduling
- Resource Scheduling Optimizer (RSO) — ML-driven dispatch optimization; separately metered (commitment pricing typical)
- Customer self-service portal — work order tracking, technician ETA, post-visit surveys
- HoloLens 2 / mobile AR — Remote Assist mixed-reality annotated video assist (HoloLens 2 EOL announced; mobile AR is the forward path)
- IoT-triggered work order creation — Azure IoT Hub integration; consumption-priced

## Not the same as
| Product | What it is | Relationship |
|---|---|---|
| [[Dynamics 365 Customer Service]] | Service-side CRM — case records, knowledge base, queues, SLA tracking | Different product. Common attach pattern: CS handles the customer-initiated case; Field Service handles the on-site dispatch + technician work order. CS+FS is the typical case-to-dispatch unified workflow. |
| ServiceNow Field Service Management | Direct competitor; ITSM-native vendor expanding into FSM | ServiceNow wedge is ITSM customers expanding workflows to field. D365 Field Service wedge is M365 + Power Platform + Microsoft-shop preference. |
| Salesforce Field Service | Direct competitor; CRM-native FSM | Common evaluation alongside Salesforce Service Cloud. Acquired ClickSoftware 2019 (then sunset that product). |
| IFS Cloud / IFS Field Service Management | Asset-intensive enterprise FSM (oil-gas, utilities, telco, A&D) | IFS dominates verticals where the asset is the customer (substations, rigs, towers). D365 Field Service narrower scope — knowledge-worker-adjacent service ops, not heavy-asset lifecycle. |
| Oracle Field Service Cloud (formerly TOA Technologies) | Utility + telco specialist | Strong in last-mile telco install/repair. D365 wedge is M365 + Power Platform attach + Customer Service handoff. |
| SAP Field Service Management (formerly Coresystems) | SAP-shop wedge | Common in SAP-S/4HANA-Service customers. D365 wedge is Microsoft-shop preference + lower per-seat list. |
| ClickSoftware (legacy) | Salesforce-acquired-then-sunsetting FSM | Customers on inherited ClickSoftware contracts re-evaluate to Salesforce Field Service or D365 Field Service. |
| **Field Service Contractor SL** | Reduced-rights tier of D365 Field Service ($50/u/mo) | Not a separate product. View + update assigned work orders only. **Per MCA Product Terms, Contractor SLs may be assigned only to vendors/contractors with [[Microsoft Entra ID]] guest accounts — never to employees.** Misquoting this is a contract-compliance risk. |
| HoloLens 2 Remote Assist | Mixed-reality annotated video assist | Bundled into D365 Field Service. Standalone Remote Assist license existed historically — folded; verify on the [[40-Licensing/D365/Dynamics 365 Field Service|Field Service license note]]. |

## Talking points (VAR lens)
- **Standalone Field Service is rare.** Common pattern is [[Dynamics 365 Customer Service]] Enterprise + Field Service for the case-to-dispatch unified workflow — pitch them together unless the customer is explicitly FSM-only.
- **Universal $20 D365 attach.** Subsequent qualifying D365 apps for the same user attach at $20/u/mo per MCA Product Terms — Field Service is commonly the second/third app behind Sales or CS.
- **Field Service Contractor $50 is a real cost saver for contingent workforces.** 200-contractor deployment lands at $10K/mo vs $21K/mo full ($55/seat saving × 200). But the Entra-ID-guest-account-only restriction is a compliance gate — contractors must have guest accounts, not employee accounts. Misassignment is a license-audit finding.
- **HoloLens 2 sunset.** Microsoft announced HoloLens 2 EOL; Remote Assist runs on phone/tablet AR as well. Redirect new deployments to mobile AR; existing HoloLens 2 customers have a hardware-replacement timeline to plan.
- **Resource Scheduling Optimization (RSO) metering.** Separately-metered ML capability (committed-capacity pricing typical) — verify against quoting tools at gate time. Not bundled into the $105 seat price.
- **IoT-triggered work order creation.** Requires Azure IoT Hub consumption — not bundled. Plan for an Azure subscription line item alongside the Field Service seats.
- **[[Microsoft Cloud for Manufacturing]] wrapper.** Layers industry data models on Field Service for plant-floor + asset-intensive scenarios. Doesn't replace Field Service; adds the manufacturing-vertical templates.
- **Connected Field Service legacy branding.** Older Connected Field Service brand for IoT scenarios is consolidated into Field Service — no separate SKU. Customers asking about Connected Field Service are pointing at what's now standard Field Service + Azure IoT.
- **Channel availability.** MCA / EA / EAEASSCE per [[40-Licensing/D365/Dynamics 365 Field Service|the license note]]; not in MPSA. Verify per-channel matrix before quoting EA-EAEASSCE-only customers.
- **Competitive landscape.** ServiceNow FSM (ITSM-adjacent), Salesforce Field Service (CRM-adjacent), IFS Cloud (asset-intensive enterprise), Oracle Field Service Cloud (utility + telco), SAP Field Service Management (SAP-shop), FieldEdge (HVAC SMB), ServiceTitan (trades SMB-mid), Jobber (small-trades), BigChange (UK + Europe FSM), Praxedo (mid-market). D365 Field Service wins on M365 attach + Power Platform extensibility + CS handoff; loses to IFS on heavy-asset lifecycle depth and to ServiceTitan on trades-vertical out-of-the-box ergonomics.

## Related
- [[Dynamics 365 Customer Service]] — customer-initiated cases that trigger on-site dispatch
- [[Service in Microsoft 365 Copilot]] — Copilot surface for service agents (not for field technicians; field-side Copilot is built into the Field Service mobile app)
- [[Microsoft Cloud for Manufacturing]] — industry-cloud wrapper for manufacturing-heavy field deployments

## External links
- [D365 Field Service pricing](https://www.microsoft.com/en-us/dynamics-365/products/field-service-pricing)
- [D365 Field Service docs](https://learn.microsoft.com/en-us/dynamics365/field-service/)
