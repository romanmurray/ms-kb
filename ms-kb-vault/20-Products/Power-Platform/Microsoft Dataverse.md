---
type: product
suite: Power-Platform
category: data
pillars: [Power-Platform]
deployment-model: [cloud]
aliases: [CDS, Common Data Service, Dataverse]
tags: [product, power-platform, data]
url: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/
---

# Microsoft Dataverse

> The relational database layer under [[Power Apps]], [[Power Automate]], [[Copilot Studio]], and all [[D365]] apps. Secure, governed, role-based data with built-in business logic.

## Why it matters for VARs

Dataverse is invisible to most buyers but it's where the real per-user cost differences show up. A customer saying "Power Apps is too expensive" is often actually saying "I need Dataverse for production and Premium unlocks it." Every serious Power Platform conversation lands here eventually.

## Capacity model

Three capacity meters, each with per-license entitlements + purchasable add-ons:

- **Database capacity** — structured tables, indexes, logs-of-changes. Most expensive per GB.
- **File capacity** — attachments, images, documents tied to Dataverse records. Cheaper per GB.
- **Log capacity** — audit logs, plug-in trace logs.

Default tenant entitlement = base grant + per-license accrual. Running total lives in the Power Platform admin center; overages block new-row inserts once the tenant cap is hit.

> ⚠️ **December 2025 capacity change** — Microsoft revised default Dataverse capacity entitlements, including base tenant grants and per-license accrual rates. Verify current figures at quote time against the Power Platform licensing guide; older vault references and training-data figures are now stale.

### Standalone capacity add-ons

When seeded capacity isn't enough (typical in D365-heavy tenants, or Power Apps tenants with high transaction volume), buy add-ons separately. Per the Microsoft Learn `power-platform/admin/powerapps-flow-licensing-faq.md` doc (verified April 2026):

- **Dataverse Database Capacity (1 GB)** — **$40/month** per GB add-on (highest per-GB cost)
- **Dataverse File Capacity (1 GB)** — **$2/month** per GB add-on
- **Dataverse Log Capacity (1 GB)** — **$10/month** per GB add-on

Database is the meter that bites first — structured tables and indexes burn capacity faster than file attachments. Re-verify rates against the current Power Platform licensing guide at quote time; Microsoft has historically moved these numbers without changelog highlights.

## Dataverse for Teams carve-out

**Included in most commercial M365 SKUs** — a scoped-down Dataverse environment that exists only inside a Microsoft Team.

- Good for: intra-team apps, survey/request workflows, anything Teams-bounded
- Not good for: external sharing, production workloads, apps needing premium connectors, any scenario needing multiple environments
- Upgrade path: Dataverse for Teams apps can be converted to full Dataverse, which then needs [[Power Apps Premium]] licensing

## Licensing it as part of a stack

- **Included via app license** — [[Power Apps Premium]], [[Power Automate Premium]], and every D365 app include Dataverse use rights for that app's scope
- **Included via M365** — Dataverse for Teams only (scoped as above)
- **Standalone** — capacity add-ons purchased directly when stack entitlements run out

## Built on / provides backing for

- [[Power Apps]] (model-driven apps especially)
- [[Power Automate]]
- [[Copilot Studio]] — agent knowledge and conversation state
- [[AI Builder]] — training data and model metadata
- All [[D365]] apps

## External links

- [Dataverse docs](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/)
- [Power Platform licensing guide](https://go.microsoft.com/fwlink/?linkid=2085130)
