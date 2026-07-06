---
type: feature
category: compliance
in-skus: [M365-E5, M365-E7, O365-E5, Purview-Suite]
aliases: []
provided-by:
  - "[[Microsoft Purview]]"
included-in:
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Office 365 E5]]"
  - "[[Microsoft Purview Suite]]"
related-features:
  - "[[Privileged Access Management]]"
tags: [feature, purview, compliance, access-control]
url: https://learn.microsoft.com/en-us/purview/customer-lockbox-requests
---

# Customer Lockbox

> Approve-or-deny workflow for the rare cases when a Microsoft support engineer needs to access tenant content to resolve a support ticket. Without Customer Lockbox, Microsoft can access content with Microsoft-internal approval only; with it, the customer's designated approver must approve each access request inside a time-limited window.

## Provided by

- [[Microsoft Purview]] — tenant-scoped admin control over Microsoft operator access to Exchange Online, SharePoint Online, OneDrive for Business, and Teams content.

## Related features

- [[Privileged Access Management]] — complements Customer Lockbox by gating tenant admin actions (different principal: M365 PAM covers *your* admins' just-in-time access to high-risk tasks; Customer Lockbox covers *Microsoft's* engineers' access to content).

## Included in licenses

Customer Lockbox is an E5-tier compliance capability. Bundled in the M365 / Office 365 E5 SKUs and in the **Microsoft Purview Suite** (formerly known as Microsoft 365 E5 Compliance) add-on.

- 🎫 [[Microsoft 365 E5]]
- 🎫 [[Microsoft 365 E7]] (includes M365 E5)
- 🎫 [[Office 365 E5]]
- 🎫 [[Microsoft Purview Suite]]

⚠ **Eligibility footgun — Microsoft 365 Business Premium does NOT qualify.** Business Premium customers cannot attach Customer Lockbox via the Microsoft Purview Suite because Purview Suite requires Microsoft 365 E3 (or Office 365 E3) as the base (confirmed in the Purview Suite licensing changes that removed BP's eligibility). BP customers wanting Customer Lockbox must step up to M365 E5, or work with their licensing rep on a narrower add-on path — Microsoft has at various points published BP-eligible Information Protection / Advanced Compliance add-on stacks for this gap, and current eligibility, pricing, and availability shift over time. Verify on Microsoft's security & compliance licensing guidance and Product Terms at quote time before promising any BP-attachable Customer Lockbox path.

## External links

- [Customer Lockbox requests (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/customer-lockbox-requests)
- [Microsoft 365 security & compliance licensing guidance (Microsoft Learn)](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-365-security-compliance-licensing-guidance)
