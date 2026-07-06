---
type: feature
category: content
in-skus: [M365-Business-Basic, M365-Business-Standard]
aliases: [OneDrive Storage, Personal Cloud Storage]
provided-by:
  - "[[OneDrive for Business]]"
included-in:
  - "[[OneDrive for Business Plan 1]]"
  - "[[OneDrive for Business Plan 2]]"
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 Business Standard]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Microsoft 365 F3]]"
  - "[[Office 365 E1]]"
  - "[[Office 365 E3]]"
  - "[[Office 365 E5]]"
  - "[[Office 365 F3]]"
related-features:
  - "[[File Sync]]"
  - "[[Files On-Demand]]"
  - "[[External Sharing]]"
  - "[[Version History]]"
  - "[[Document Libraries]]"
tags: [feature, content, storage]
url: https://learn.microsoft.com/en-us/office365/servicedescriptions/onedrive-for-business-service-description
---

# File storage and sharing

> Per-user cloud storage in OneDrive for Business — with sync, sharing, versioning, and deep integration into Office apps and Teams.

## Provided by

- [[OneDrive for Business]]

## Related features

- [[File Sync]] / [[Files On-Demand]] (sync-client behavior against this storage)
- [[External Sharing]] / [[Version History]]
- [[Document Libraries]] (SharePoint site storage — separate pool, same underlying tech)

## Included in licenses

Storage quota varies materially by SKU tier:

- 🎫 **1 TB per user (baseline):** [[OneDrive for Business Plan 1]], [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard]] / [[Microsoft 365 Business Premium]], [[Office 365 E1]]
- 🎫 **1 TB per user, expandable to 5 TB on request:** [[OneDrive for Business Plan 2]], [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]], [[Office 365 E3]] / [[Office 365 E5]]
- 🎫 **2 GB per user (frontline):** [[Microsoft 365 F3]], [[Office 365 F3]]

Microsoft 365 F1 has no OneDrive entitlement (SharePoint Kiosk read-only intranet access only) and is excluded.

OneDrive and SharePoint are **separate storage pools** — tenant-level SharePoint site storage (1 TB + 10 GB per licensed user) is independent of per-user OneDrive quotas. Don't quote one as covering the other.

⚠ **5 TB-on-request and beyond — verify at quote time.** Microsoft's published per-SKU OneDrive table has historically carried the on-request expansion path from 1 TB → 5 TB (and the 5 TB → 25 TB additional admin-ticket path beyond that, capped per-tenant by remaining quota math) for the eligible enterprise SKUs above. The Microsoft "OneDrive sync limits and restrictions" article and the OneDrive service description are the authoritative current sources; **the per-SKU expansion ceilings have been periodically tightened over the years**. Confirm the current ceiling on the live Microsoft service description and OneDrive limits page before promising any storage above 1 TB to a customer — it's a recurring quote-miss.

## External links

- [OneDrive service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/onedrive-for-business-service-description)
