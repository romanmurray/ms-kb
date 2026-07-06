---
type: feature
category: service-plan
in-skus: [M365-E3, O365-E3]
aliases: [OneDrive Plan 2, ODB P2, ODFB Plan 2]
provided-by:
  - "[[OneDrive for Business]]"
status: retiring
included-in:
  - "[[Office 365 E3]]"
  - "[[Office 365 E5]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
related-features:
  - "[[OneDrive for Business Plan 1]]"
  - "[[Data Loss Prevention]]"
  - "[[Customer Lockbox]]"
  - "[[External Sharing]]"
tags: [feature, service-plan, retiring]
---

# OneDrive for Business Plan 2

> ⚠️ **Retiring SKU — effectively de-marketed already.** Standalone OneDrive for Business Plan 2 is on Microsoft's published retirement path (**end of sale June 1, 2026; end of renewal January 2027; full retirement December 2029**) and Microsoft has *already* dropped "OneDrive Plan 2" from its published storage-limits table in the service description (updated 2026-02-26). Do not quote this SKU. The Plan 2-tier feature set is delivered via Microsoft 365 E3 / E5.

The historical upper tier of standalone [[OneDrive for Business]]: [[OneDrive for Business Plan 1|Plan 1]] + advanced compliance ([[Data Loss Prevention|DLP]], hold, advanced eDiscovery) + historically "unlimited" storage for 5+ users. Microsoft ended the "unlimited" framing — the current M365 E3/E5 entitlement is "1 TB default, 5 TB on request."

## What it does

OneDrive for Business Plan 2 was the compliance-plus-unlimited-storage tier of OneDrive standalone. Everything in Plan 1 — sync, share, mobile, browser, basic retention — plus the advanced compliance layer historically reserved for enterprise SKUs.

### Key additions over Plan 1 (historical)

- **"Unlimited" storage for tenants with 5+ users** — 1 TB default scaling up as needed. **This entitlement no longer exists in practice.** Microsoft ended the "unlimited" framing — the current ceiling for E3/E5 OneDrive is "1 TB by default, up to 5 TB on request," and the service description storage table no longer lists Plan 2.
- **Advanced [[Data Loss Prevention|DLP]]** for OneDrive content
- **In-Place Hold** — preserve deleted files for legal review
- **Advanced eDiscovery** (content search, hold, export)
- **Unified audit log** for OneDrive activity
- **[[Customer Lockbox]]**
- **Information Barriers** applied to OneDrive sharing

## Talking points

- **Don't promise "unlimited OneDrive" to customers in 2026.** That's the single most common stale claim in MSP marketing materials. Microsoft's own service description no longer lists a Plan 2 row; the current ceiling is 5 TB per user (on admin request from Microsoft support), available to M365 E3 / E5 customers. Over 5 TB requires additional paid add-on storage.
- **The Plan 2 *compliance* features still flow through bundled SKUs.** If a customer has M365 E3 / E5, they retain OneDrive DLP, hold, advanced eDiscovery, unified audit, and Customer Lockbox — those came with the bundled SKU, not the standalone Plan 2 SKU, and are unaffected by the Plan 2 retirement.
- **The retirement matters less than it sounds.** Plan 2 was already barely sold standalone — Microsoft's own cited rationale ("low demand"). Most customers who "had Plan 2" actually had it via E3 / E5 bundling. The retirement is cosmetic cleanup of an already-dying SKU.
- **If a customer genuinely needs unlimited cloud file storage**, the current answer is *not* OneDrive — it's [[SharePoint Online]] sites with pooled tenant storage, or [[Azure Storage|Azure Files / Blob Storage]] for non-user workloads.

> Microsoft's 2026 service description no longer lists Plan 2 in its storage-limits table — bundled SKUs now provide Plan 1-equivalent storage (1 TB default, 5 TB on request), not Plan 2's historical "unlimited". The Plan 2-tier *compliance* features (DLP, hold, advanced eDiscovery) still flow through E3/E5 bundled entitlements.

## Provided by

- [[OneDrive for Business]]

## Related features

- [[OneDrive for Business Plan 1]] — peer tier (Plan 2 was a superset)
- [[Data Loss Prevention]] — OneDrive DLP, historically Plan 2-gated
- [[Customer Lockbox]] — Microsoft-side access control
- [[External Sharing]] — Information Barriers apply at this layer

## Included in licenses

- 🎫 [[Office 365 E3]]
- 🎫 [[Office 365 E5]]
- 🎫 [[Microsoft 365 E3]]
- 🎫 [[Microsoft 365 E5]]

## External links

- [OneDrive service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/onedrive-for-business-service-description)
- [Microsoft 365 Enterprise plan comparison](https://aka.ms/M365EnterprisePlans)
- [Compare OneDrive plans (Microsoft marketing)](https://www.microsoft.com/microsoft-365/onedrive/compare-onedrive-plans)
