---
type: feature
category: service-plan
in-skus: [O365-E1]
aliases: [SPO Plan 1, SPO P1, SharePoint Plan 1]
provided-by:
  - "[[SharePoint Online]]"
status: retiring
included-in:
  - "[[Office 365 E1]]"
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 Business Standard]]"
  - "[[Microsoft 365 F3]]"
related-features:
  - "[[SharePoint Online Plan 2]]"
  - "[[Document Libraries]]"
  - "[[Team Sites]]"
  - "[[Communication Sites]]"
  - "[[External Sharing]]"
tags: [feature, service-plan, retiring]
---

# SharePoint Online Plan 1

> ⚠️ **Retiring SKU.** Standalone SharePoint Online Plan 1 is on Microsoft's published retirement path: **end of sale June 1, 2026; end of renewal January 2027; full retirement December 2029.** Microsoft has already removed the SKU from the admin-center / Marketplace purchase UI. Do not quote standalone SPO Plan 1 to new customers — recommend a bundled M365/O365 SKU instead.

The entry tier of standalone [[SharePoint Online]]: modern sites, document libraries, Microsoft 365 Groups-connected team sites, hybrid search, and basic compliance. Missing the "advanced" compliance layer ([[Data Loss Prevention|DLP]], advanced eDiscovery, IRM, Information barriers) that [[SharePoint Online Plan 2|Plan 2]] includes.

## What it does

SharePoint Online Plan 1 delivers the modern SharePoint experience: communication sites, hub sites, M365 Groups–connected team sites, document libraries, lists, pages, news, the mobile app, modern search, basic external sharing via [[B2B Collaboration]], and the SharePoint admin center. Storage allocation is 1 TB per tenant + 10 GB per licensed user (pooled).

### What Plan 1 does *not* include (Plan 2 delta)

- **No [[Data Loss Prevention|DLP]]** on SharePoint content
- **No advanced eDiscovery** (content search, hold, export)
- **No InfoPath Forms Services** — the only currently-documented Plan 2-exclusive developer feature (Microsoft Learn: "requires SPO Plan 2 or O365 Enterprise E3/E5")
- **No Information Rights Management (IRM)** for SharePoint libraries
- **No Information Barriers**
- **No [[Sensitivity Labels]]** on SharePoint sites and documents
- **No unified audit log** for SharePoint activity
- **No [[Customer Lockbox]]**

## Talking points

- **Retirement framing is the headline.** A customer asking "should we add SharePoint Plan 1 to our seats?" in 2026 should be steered to [[Microsoft 365 Business Basic]] (which includes SPO Plan 1 features plus Exchange and Teams) rather than the standalone SKU — Basic is cheaper per-seat and isn't retiring.
- **"Basic compliance" still covers a lot.** Plan 1 includes basic retention labels, basic sensitivity labels *on files sync'd from Office clients* (not natively on sites), virus scanning, encryption at rest/in transit, unmanaged-device access control (requires [[Microsoft Entra ID P1]]), and restoring a document library to a prior point in time. The compliance delta to Plan 2 is specifically the *enterprise* tier (DLP, advanced eDiscovery, IRM, barriers, sensitivity on sites).
- **Storage math trips people up.** 1 TB tenant + 10 GB per licensed user is the *SharePoint* pool — distinct from OneDrive per-user storage. A 200-seat customer has 3 TB of SharePoint pool (1 + 200 × 10 GB), not 200 TB.
- **Common architecture pattern:** Business Basic / Standard customers get Plan 1-tier SharePoint; Business Premium and E3+ customers get Plan 2-tier. If compliance matters, the jump to Business Premium or O365 E3 is the real step-up — not the standalone SPO Plan 2 SKU, which is retiring too.

## Provided by

- [[SharePoint Online]]

## Related features

- [[SharePoint Online Plan 2]] — peer tier (also retiring)
- [[Document Libraries]] — core content storage primitive
- [[Team Sites]] — M365 Groups-connected sites
- [[Communication Sites]] — broadcast/intranet sites
- [[External Sharing]] — guest access via B2B

## Included in licenses

- 🎫 [[Office 365 E1]]
- 🎫 [[Microsoft 365 Business Basic]]
- 🎫 [[Microsoft 365 Business Standard]]
- 🎫 [[Microsoft 365 F3]] — SharePoint-limited but Plan 1-tier on compliance

## External links

- [SharePoint service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/sharepoint-online-service-description/sharepoint-online-service-description)
- [Microsoft announcement: standalone SharePoint and OneDrive retirement](https://www.microsoft.com/microsoft-365/sharepoint/compare-sharepoint-plans)
- [Microsoft 365 Enterprise plan comparison](https://aka.ms/M365EnterprisePlans)
