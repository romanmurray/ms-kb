---
type: license
suite: D365
sku-family: Field Service
aliases: [D365 FS, Dynamics 365 Field Service license]
includes-products:
  - "[[Dynamics 365 Field Service]]"
compatible-addons:
  - "[[Power BI Pro]]"
tags: [license, d365, field-service]
url: https://www.microsoft.com/en-us/dynamics-365/products/field-service
---

# Dynamics 365 Field Service (licensing)

> Per-user licensing for dispatchers and technicians. Full tier for employees; Contractor tier for third-party/contingent field workers.

**Tiers & price (per user/month):**
- **Field Service (full):** $105 — dispatchers, technicians, and supervisors; full access to work orders, scheduling, mobile app, IoT, mixed reality
- **Field Service Contractor:** $50 — reduced-rights tier for third-party/contingent technicians; per MCA Product Terms, Contractor SLs may be used **only by vendors or contractors** engaged by Customer and assigned a Microsoft Entra ID **guest account** — **not by employees of Customer**.

**Subsequent qualifying app:** $20/user/month (universal D365 CRM-side attach rate).

**Channels:** CSP/NCE, Web Direct (MCA-E), MPSA (USGCC tagged on User SL + Device SL), EA/EAS/SCE (USGCC tagged on User SL + Device SL; plus Contractor + Resource Scheduling Optimization), EES (Student Offering — academic-priced; same User SL + Device SL + RSO). **Not in OVOVS Availability**.
**Cross-agreement notes:**
- **Contractor SL eligibility restriction** (per MCA): vendors/contractors with Microsoft Entra ID guest accounts only — never employees. Misassignment is a compliance violation.
- **Resource Scheduling Optimization** is a separate metered SKU available across MCA + EA + MPSA + EES.
- **OVOVS exclusion**: customers on Open Value/OVS/Open License do not get D365 server use rights regardless of tier.
- **Prices verified** against live D365 Field Service pricing page (April 2026).

## VAR positioning
- **The on-site-service default.** Field Service is Microsoft's only field-workforce SKU. Customers evaluating ServiceMax (Salesforce), IFS Field Service Management, or Salesforce Field Service are the primary comparison set. The Microsoft angle: native integration with [[Dynamics 365 Customer Service]] (customer-initiated cases trigger on-site dispatch in a single Dataverse-backed flow) and Remote Assist for technician-SME collaboration (runs on HoloLens or mobile; HoloLens 2 device is sunsetting, mobile is the forward path).
- **Contractor tier economics.** At roughly half the full seat price, Contractor is essential for customers with significant contingent workforce (HVAC, utilities, telecom subcontractors). Audit contingent-staff headcount at renewal — common over-licensing trap.
- **Mixed reality is bundled.** Remote Assist (HoloLens / mobile annotated video assist) is included with Field Service seats at no additional SKU — HoloLens 2 as a device is sunsetting but Remote Assist as a capability persists on mobile. Worth mentioning to customers who've considered standalone Remote Assist.
- **IoT-driven service.** Field Service integrates with Azure IoT Hub to trigger proactive work orders from device telemetry. This is the differentiator against pure-dispatch competitors — pitch against IFS / ServiceMax when the customer has a connected-devices angle.

## Step-up paths
- **Contractor → Field Service (full)** — when a third-party technician is brought in-house or needs administrative rights.
- **Field Service → Field Service + [[Dynamics 365 Customer Service]] Enterprise** — when the customer wants a unified case-to-dispatch flow rather than separate service desk and field systems.

## Compatible add-ons
- 🎫 HoloLens — for Remote Assist hands-free scenarios; device purchase is one-time, Remote Assist software is bundled with Field Service seats. HoloLens 2 device is sunsetting; new deployments should plan on mobile Remote Assist.
- 🎫 Azure IoT Hub — for telemetry-driven proactive service (separate Azure consumption meter)
- 🎫 [[Power BI Pro]] — for scheduler / dispatch analytics beyond built-in views

## Includes (products)
- [[Dynamics 365 Field Service]]

## Includes (key features)
**Field Service (full)**
- Work order management (create, assign, track, close)
- Scheduling optimization (AI-assisted scheduler)
- Technician mobile app (offline-capable)
- IoT-triggered proactive service (Azure IoT Hub integration)
- Remote Assist (mixed-reality annotated video assist — HoloLens or mobile)
- Copilot in Field Service (native agent-assist features)

**Field Service Contractor**
- View and update assigned work orders
- Mobile app access (same app as full tier)
- NO: schedule board, administrative actions, work-order creation from scratch

## Best for
- **Industries:** HVAC, utilities, telecom, medical equipment service, manufacturing after-sale service
- **Roles:** dispatchers, field technicians, service supervisors
- **Adjacent:** [[Dynamics 365 Customer Service]] for case-to-dispatch flows

## External links
- [D365 Field Service pricing](https://www.microsoft.com/en-us/dynamics-365/products/field-service-pricing)
- [D365 Field Service docs](https://learn.microsoft.com/en-us/dynamics365/field-service/)
