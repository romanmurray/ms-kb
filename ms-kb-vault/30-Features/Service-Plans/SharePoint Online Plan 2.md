---
type: feature
category: service-plan
in-skus: [M365-E3, O365-E3]
aliases: [SPO Plan 2, SPO P2, SharePoint Plan 2]
provided-by:
  - "[[SharePoint Online]]"
status: retiring
included-in:
  - "[[Office 365 E3]]"
  - "[[Office 365 E5]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
related-features:
  - "[[SharePoint Online Plan 1]]"
  - "[[Sensitivity Labels]]"
  - "[[Data Loss Prevention]]"
  - "[[Customer Lockbox]]"
tags: [feature, service-plan, retiring]
---

# SharePoint Online Plan 2

> ⚠️ **Retiring SKU.** Standalone SharePoint Online Plan 2 is on Microsoft's published retirement path: **end of sale June 1, 2026; end of renewal January 2027; full retirement December 2029.** Do not quote standalone SPO Plan 2 to new customers — the Plan 2-tier feature set is delivered via Office 365 E3/E5 or Microsoft 365 Business Premium / E3 / E5, which remain the current paths.

The upper tier of standalone [[SharePoint Online]]: [[SharePoint Online Plan 1|Plan 1]] + the enterprise compliance layer (DLP, advanced eDiscovery, IRM, Information barriers, sensitivity labels on sites, unified audit) plus InfoPath Forms Services.

## What it does

SharePoint Online Plan 2 is the compliance/governance tier of SharePoint. Everything in Plan 1 — modern sites, hubs, libraries, M365 Groups-connected team sites, modern search, mobile app, admin center — plus the "advanced security and compliance" layer.

### Key additions over Plan 1

- **[[Data Loss Prevention|Data Loss Prevention]]** on SharePoint content
- **Advanced eDiscovery** (content search, hold, export across SharePoint sites)
- **Information Rights Management (IRM)** for SharePoint libraries (requires [[Sensitivity Labels]] / Azure Information Protection licensing)
- **Information Barriers** — policy-enforced communication boundaries between user segments
- **[[Sensitivity Labels]]** applied natively to SharePoint sites (not just files)
- **Unified audit log** for SharePoint user and admin activity
- **[[Customer Lockbox]]** for Microsoft-side access control
- **InfoPath Forms Services** — the last remaining developer feature explicitly gated to Plan 2 or O365 E3/E5 per Microsoft Learn
- **[[Microsoft Defender for Office 365]] compatibility** for SharePoint/OneDrive/Teams attachments and links (Defender for O365 P1 is still a separate add-on; Plan 2 is the SharePoint-side prerequisite)

## Talking points

- **The retirement doesn't mean Plan 2 *features* go away** — it means the standalone Plan 2 SKU goes away. Customers on [[Office 365 E3]] / [[Office 365 E5]] / [[Microsoft 365 Business Premium]] / [[Microsoft 365 E3]] / [[Microsoft 365 E5]] keep Plan 2-tier SharePoint indefinitely because the SKU they're buying includes it. The retirement only affects customers buying the *standalone* SPO Plan 2 SKU à la carte.
- **InfoPath is the only Plan 2-exclusive developer feature still documented.** Access Services and Excel Services (historical Plan 2 differentiators) are deprecated. If an RFP line-items "SharePoint Plan 2 required," dig into *why* — 95% of the time the answer is DLP or eDiscovery, which comes with the bundled SKU anyway.
- **Plan 2 ≠ enterprise content services.** Customers sometimes think Plan 2 unlocks [[Microsoft Syntex]] or SharePoint Premium features (AI document understanding, e-signature, content assembly, advanced metadata). Those are separate per-transaction or per-user add-ons — Plan 2 is just the enterprise *compliance* tier.
- **Sensitivity labels on sites** are part of Plan 2-tier entitlements — worth highlighting in conversations with customers still on Plan 1-tier who think label-based site protection is an E5-only feature.

## Provided by

- [[SharePoint Online]]

## Related features

- [[SharePoint Online Plan 1]] — peer tier (Plan 2 is a superset)
- [[Sensitivity Labels]] — site-level labeling, Plan 2-gated
- [[Data Loss Prevention]] — SharePoint DLP, Plan 2-gated
- [[Customer Lockbox]] — Microsoft-side access control

## Included in licenses

- 🎫 [[Office 365 E3]]
- 🎫 [[Office 365 E5]]
- 🎫 [[Microsoft 365 Business Premium]]
- 🎫 [[Microsoft 365 E3]]
- 🎫 [[Microsoft 365 E5]]
- 🎫 [[Microsoft 365 E7]]

## External links

- [SharePoint service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/sharepoint-online-service-description/sharepoint-online-service-description)
- [Microsoft 365 Enterprise plan comparison](https://aka.ms/M365EnterprisePlans)
- [SharePoint plans and pricing (Microsoft marketing)](https://www.microsoft.com/microsoft-365/sharepoint/compare-sharepoint-plans)
