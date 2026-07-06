---
type: license
suite: M365
sku-family: Apps
price-usd: 10.00
billing: per-user-per-month
seat-cap: 300
aliases: [Apps for Business, M365 Apps for Business]
prerequisites: []
includes-products:
  - "[[Microsoft Word|Word]]"
  - "[[Microsoft Excel|Excel]]"
  - "[[Microsoft PowerPoint|PowerPoint]]"
  - "[[Microsoft Outlook|Outlook]]"
  - "[[Microsoft OneNote|OneNote]]"
  - "[[Microsoft Publisher]]"
  - "[[Microsoft Access]]"
  - "[[OneDrive for Business]]"
includes-features:
  - "[[OneDrive for Business Plan 1]]"
step-up:
  - "[[Microsoft 365 Business Standard]]"
  - "[[Microsoft 365 Business Premium]]"
compatible-addons:
  - "[[Microsoft 365 Copilot]]"
  - "[[Microsoft Defender for Office 365 Plan 1]]"
tags: [license, m365, business, apps]
url: https://www.microsoft.com/en-us/microsoft-365/business/microsoft-365-apps-for-business
---

# Microsoft 365 Apps for Business

> Standalone desktop Office apps + 1 TB [[OneDrive for Business|OneDrive]] for ≤300-seat orgs. **No [[Exchange Online|Exchange]], no [[Microsoft Teams|Teams]], no [[SharePoint Online|SharePoint]].** A side-car SKU for customers keeping their email/collab elsewhere.

**Price:** $10.00 /user/month (annual commitment) — raised from $8.25 on July 1, 2026 (+21%) per Microsoft's [2026 M365 Packaging & Pricing Updates](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates) (Feb 16, 2026 expansion). The enterprise sibling [[M365 Apps for enterprise]] rose to $14.00 in the same round.
**Seat cap:** 300 (counts against the same Business-family ceiling as Business Basic / Standard / Premium).
**Prerequisites:** none — standalone SKU.
**Channels:** CSP/NCE, Web Direct. The 300-seat clause for Apps for business appears as defensive boilerplate in MPSA, EA/EAS, OVOVS, and EES Product Terms, but the SKU is not listed in those agreements' Availability tables — practically a CSP/Web-Direct-only SKU.
**Cross-agreement notes:**
- **300-seat ceiling** applies wherever the SKU appears (MCA, MPSA, EA/EAS, OVOVS, EES).
- **No Office Pro Plus install rights**, no Office Servers Extended Use Rights — those entitlements are reserved for Enterprise/Academic SKUs (E3/E5/A3/A5 under EA/MPSA/OVOVS/EES).
- **Shared computer activation** is **only** allowed when Apps for business is licensed as a component of [[Microsoft 365 Business Premium]] (not when bought standalone).

## VAR positioning

- **Step-up motion:** Apps for Business → [[Microsoft 365 Business Standard]] adds [[Exchange Online]], [[Microsoft Teams|Teams]], [[SharePoint Online|SharePoint]] for **$4.00 more** ($14.00 vs $10.00). Almost every "Apps for Business" customer eventually wants email/Teams — the step-up is dramatic value, especially since the Apps SKU has no real ceiling above it (next jump is full enterprise tier).
- **Common misconception:** customers think "Apps for Business" includes web Office or Teams — it does **not**. It's desktop install rights for Word/Excel/PowerPoint/Outlook/OneNote/Publisher/Access **only**, plus 1 TB OneDrive. No Teams, no Exchange mailbox. Confirm the customer has email/collab covered elsewhere (Google Workspace, on-prem Exchange, another SaaS) before quoting.
- **Competitive vs Google Workspace Business Starter** ($7/user/month for Workspace = full Gmail + Drive + Docs + Meet): Apps for Business at $10.00 only makes sense for customers who **need Microsoft file-format fidelity** (Excel macros, PowerPoint motion, Outlook calendar/PST handling) but already have email/collab. If the customer is starting fresh, Google Workspace Business Starter is competitive at half the bundled scope.
- **When this SKU is right:** Office desktop side-car for Google Workspace shops, transitional SKU during M365 migration, contractor/external-user populations on shared workstations. Rarely the right long-term answer for a primary-employee population.

## Step-up paths

- ⬆ [[Microsoft 365 Business Standard]] — adds [[Exchange Online]] (100 GB), [[Microsoft Teams]], [[SharePoint Online]] for $4.00 more
- ⬆ [[Microsoft 365 Business Premium]] — adds Standard + [[Microsoft Intune]] + [[Microsoft Defender for Business]] + [[Microsoft Entra ID]] P1 for $12.00 more
- (No enterprise tier above — orgs over 300 seats need [[Microsoft 365 E3]])

## Compatible add-ons

- 🎫 [[Microsoft 365 Copilot]] — eligible (desktop Office surfaces present)
- 🎫 [[Microsoft Defender for Office 365 Plan 1]] — only if customer also has Exchange Online standalone (Apps for Business doesn't include Exchange)

## Bundled in

- ❌ Not bundled in any larger SKU (it's a standalone slice — Business Standard / Premium each include desktop Office natively, not as "Apps for Business" wrapped inside).

## Includes (products)

- Desktop install rights for [[Microsoft Word|Word]], [[Microsoft Excel|Excel]], [[Microsoft PowerPoint|PowerPoint]], [[Microsoft Outlook|Outlook]], [[Microsoft OneNote|OneNote]] (Win + Mac, up to 5 PCs/Macs + 5 tablets + 5 phones per user)
- [[Microsoft Publisher]] (Windows only — note: Publisher EOL October 2026)
- [[Microsoft Access]] (Windows only)
- [[OneDrive for Business]] (1 TB per user)

## Includes (key features)

- [[OneDrive for Business Plan 1]] (1 TB)
- Desktop Office install rights (per the 5+5+5 device policy)
- **Not included:** Exchange Online mailbox, Microsoft Teams, SharePoint Online sites, web Office (web apps require a SKU with Exchange/SharePoint backing)

## Best for

- Org size: ≤300 seats with existing non-Microsoft email (Google Workspace, on-prem)
- Use case: Office-only side-car deployments
- Transitional SKU during multi-quarter M365 migration

## External links

- [Microsoft 365 Apps for Business product page](https://www.microsoft.com/en-us/microsoft-365/business/microsoft-365-apps-for-business)
- [M365 Business plan comparison (m365maps.com)](https://m365maps.com/Microsoft%20365%20Business.htm)
- [Microsoft 365 Apps service description (Microsoft Learn)](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-apps-for-enterprise-service-description/microsoft-365-apps-for-enterprise)
