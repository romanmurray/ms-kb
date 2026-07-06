---
type: feature
category: service-plan
in-skus: [M365-Apps-Business, O365-E1]
aliases: [OneDrive Plan 1, ODB P1, ODFB Plan 1]
provided-by:
  - "[[OneDrive for Business]]"
status: retiring
included-in:
  - "[[Office 365 E1]]"
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 Business Standard]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Microsoft 365 F3]]"
related-features:
  - "[[OneDrive for Business Plan 2]]"
  - "[[Files On-Demand]]"
  - "[[Known Folder Move]]"
  - "[[External Sharing]]"
  - "[[File Sync]]"
tags: [feature, service-plan, retiring]
---

# OneDrive for Business Plan 1

> ⚠️ **Retiring SKU.** Standalone OneDrive for Business Plan 1 is on Microsoft's published retirement path: **end of sale June 1, 2026; end of renewal January 2027; full retirement December 2029.** Microsoft has already removed the SKU from the admin-center purchase UI. Recommend a bundled M365/O365 SKU instead — OneDrive is included in every M365 Business and Enterprise plan.

The entry tier of standalone [[OneDrive for Business]]: 1 TB of cloud storage per user, full sync/share/mobile experience, basic compliance. No advanced DLP, hold, or eDiscovery — that tier historically lived in [[OneDrive for Business Plan 2|Plan 2]] (also retiring), and today lives in bundled M365 E3/E5.

## What it does

OneDrive for Business Plan 1 is per-user cloud file storage: 1 TB per user, the OneDrive sync client (Windows, macOS, iOS, Android), browser access, file sharing (internal and external via [[B2B Collaboration]]), Files On-Demand, Known Folder Move, basic retention, virus scanning, encryption in transit and at rest.

### What Plan 1 does *not* include (Plan 2 delta, historically)

- **No advanced [[Data Loss Prevention|DLP]]** on OneDrive content
- **No In-Place Hold** or legal-hold preservation of deleted files
- **No advanced eDiscovery** (content search, hold, export across OneDrive)
- **No Information Barriers** applied to OneDrive sharing
- **No [[Customer Lockbox]]**
- **No unified audit log** for OneDrive activity (Plan 1 has basic admin activity reports only)

## Talking points

- **The Plan 1 / Plan 2 line has quietly blurred.** Microsoft's current OneDrive service description (updated 2026-02-26) lists only "OneDrive Plan 1" in its storage-limits table — no "Plan 2" row. E3/E5 customers get 1 TB default with up to 5 TB on request, which is Plan 1-tier storage plus expansion, not the historical "unlimited" Plan 2 promise. Microsoft ended unlimited framing on OneDrive in 2023-2024.
- **The compliance delta still matters even if storage doesn't.** A Business Basic / Standard / E1 customer has Plan 1-tier OneDrive *without* DLP, hold, eDiscovery, or advanced audit. Those features come with Business Premium / E3 / E5 — not via OneDrive standalone upgrade.
- **OneDrive for Business is not a personal sync service.** Microsoft's own docs explicitly call out: "Storage of data other than an individual's personal work files, including system back-ups and departmental and organizational level data, is not supported." Point customers trying to use OneDrive as a file server to SharePoint.
- **Retirement framing for new quotes:** if a customer asks about adding standalone OneDrive Plan 1 seats in 2026, steer to [[Microsoft 365 Business Basic]] — costs less per seat, includes Exchange + Teams + SharePoint alongside OneDrive, and isn't retiring.

> Per Microsoft's 2026 service description, E3/E5 provide "1 TB per user (can be increased to 5 TB)" — Plan 1-equivalent storage with expansion on request, not the historical "unlimited for 5+ users" Plan 2 entitlement.

## Provided by

- [[OneDrive for Business]]

## Related features

- [[OneDrive for Business Plan 2]] — peer tier (also retiring)
- [[Files On-Demand]] — placeholder-file sync behavior
- [[Known Folder Move]] — redirect Desktop/Documents/Pictures to OneDrive
- [[External Sharing]] — guest access to OneDrive content
- [[File Sync]] — OneDrive sync client

## Included in licenses

- 🎫 [[Office 365 E1]]
- 🎫 [[Microsoft 365 Business Basic]]
- 🎫 [[Microsoft 365 Business Standard]]
- 🎫 [[Microsoft 365 Business Premium]]
- 🎫 [[Microsoft 365 E3]]
- 🎫 [[Microsoft 365 E5]]
- 🎫 [[Microsoft 365 E7]]
- 🎫 [[Microsoft 365 F3]] — 2 GB Kiosk-tier (not 1 TB)

## External links

- [OneDrive service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/onedrive-for-business-service-description)
- [Compare OneDrive plans (Microsoft marketing)](https://www.microsoft.com/microsoft-365/onedrive/compare-onedrive-plans)
- [Microsoft 365 Enterprise plan comparison](https://aka.ms/M365EnterprisePlans)
