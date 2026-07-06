---
type: feature
category: content-ai
aliases: [Syntex, SharePoint Premium, Document Processing for Microsoft 365]
provided-by:
  - "[[SharePoint Online]]"
  - "[[OneDrive for Business]]"
related-features:
  - "[[Document Libraries]]"
  - "[[Microsoft Search]]"
  - "[[Microsoft 365 Copilot]]"
tags: [feature, content, ai, sharepoint, payg]
url: https://learn.microsoft.com/en-us/microsoft-365/documentprocessing/
---

# SharePoint Syntex

> AI content processing over SharePoint and OneDrive libraries — OCR, classification, metadata extraction, content assembly, translation. Now marketed as **"Document Processing for Microsoft 365."** See [[Microsoft Syntex]] for the full product view.

## Provided by

- [[SharePoint Online]] (primary surface)
- [[OneDrive for Business]]

## Related features

- [[Document Libraries]] (the storage layer Syntex runs over)
- [[Microsoft Search]] (Syntex-extracted metadata improves search results)
- [[Microsoft 365 Copilot]] (Syntex metadata dramatically improves Copilot grounding quality)

## Licensing shape — pay-as-you-go, NOT included in any M365/O365 SKU

Microsoft retired the $5/user per-user Syntex SKU during the SharePoint Premium transition. Billing is **pay-as-you-go via an Azure subscription** attached to the tenant, metered per transaction.

### Document processing meters

- OCR / image tagging: $0.001/transaction
- Autofill / unstructured document processing: $0.005/transaction
- Prebuilt document processing: $0.01/transaction
- Structured / freeform / taxonomy tagging: $0.05/transaction
- Content assembly: $0.15/transaction
- Document translation: $15/million characters
- eSignature: $2/request

### Storage services (same Azure billing path)

The pay-as-you-go rails also bill three storage services that share the same Azure subscription model — billed monthly per gigabyte rather than per transaction:

- **Microsoft 365 Archive** — $0.05/GB/month for archived content. Meter only triggers when archived storage + active SharePoint storage exceeds the tenant's licensed SharePoint quota. Reactivation fee was eliminated March 31, 2025; re-archiving newly-reactivated content is restricted for four months. EDU rate is $0.02/GB/month.
- **Archive for unlicensed OneDrive accounts** — $0.05/GB/month for archived data + $0.60/GB on reactivation. Used to retain leaver mailbox/OneDrive content without keeping a paid M365 seat alive.
- **Microsoft 365 Backup** — $0.15/GB/month for backed-up content (live size + recycle bins + archives). Restore-point retention is up to 365 days. ISV-built solutions on the M365 Backup Storage platform bill the customer directly through the partner instead of Microsoft.

### Free monthly capacity

**Free monthly capacity through June 2026** on eligible **document processing** services for tenants with pay-as-you-go billing configured — evaluation runway before the meter starts. **Microsoft 365 Archive and Microsoft 365 Backup are excluded from the free-capacity offer** per current Microsoft documentation; storage-tier meters bill from the first GB.

For pricing nuance, integrations, VAR talking points, and the rebranding history (SharePoint Syntex → Microsoft Syntex → SharePoint Premium → Document Processing for Microsoft 365), see [[Microsoft Syntex]].

## External links

- [Document Processing for Microsoft 365 (current docs)](https://learn.microsoft.com/en-us/microsoft-365/documentprocessing/)
- [Pay-as-you-go pricing for Syntex services (storage + document processing)](https://learn.microsoft.com/en-us/microsoft-365/documentprocessing/syntex-pay-as-you-go-services)
- [Microsoft 365 Archive pricing](https://learn.microsoft.com/en-us/microsoft-365/archive/archive-pricing)
- [Microsoft 365 Backup pricing](https://learn.microsoft.com/en-us/microsoft-365/backup/backup-pricing)
