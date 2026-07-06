---
type: feature
category: information-protection
aliases: [Content marking watermarks, Sensitivity label watermarks]
provided-by:
  - "[[Microsoft Purview Information Protection]]"
included-in:
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Microsoft Purview Suite]]"
  - "[[Office 365 E3]]"
  - "[[Office 365 E5]]"
related-features:
  - "[[Sensitivity Labels]]"
  - "[[Auto-labeling]]"
  - "[[Meeting watermarking]]"
tags: [feature, purview, information-protection, labels]
url: https://learn.microsoft.com/en-us/purview/sensitivity-labels-office-apps
---

# Document watermarking

> Diagonal text overlay ("CONFIDENTIAL", user email, custom string) applied to Office documents (Word, Excel, PowerPoint, Outlook email) via a Purview Sensitivity Label. Rendered by the Office apps when the labeled content is opened, and persisted when the content is exported to PDF with label-preserving export. Layered with headers / footers / encryption as the content-marking toolkit of Sensitivity Labels.

## Provided by

- [[Microsoft Purview Information Protection]] — watermarks are a content-marking capability of Sensitivity Labels.

## Related features

- [[Sensitivity Labels]] — the parent policy mechanism; watermarks are one of the label's content markings.
- [[Auto-labeling]] — when combined with auto-labeling, watermarks are applied automatically to content matching classification rules (E5 / E5 Compliance).
- [[Meeting watermarking]] — the Teams Premium sibling for meeting video / shared content (different provider, different license).

## Included in licenses

Client-side viewing / manual application of labels with watermarks is available from Microsoft 365 E3 / Business Premium and up. Server-side Auto-labeling (automatic application based on classification) requires E5 or the E5 Compliance add-on.

**Manual application (E3-tier and up):**
- 🎫 [[Microsoft 365 Business Premium]]
- 🎫 [[Microsoft 365 E3]] / [[Office 365 E3]]

**Auto-labeling with watermarks (E5-tier):**
- 🎫 [[Microsoft 365 E5]] / [[Microsoft 365 E7]]
- 🎫 [[Office 365 E5]]
- 🎫 [[Microsoft Purview Suite]]

⚠ **Watermarks are a deterrent, not a DRM lock.** They render in the Office apps that honor Sensitivity Labels — other PDF readers may or may not display them depending on export path. Customers expecting bulletproof leak prevention need to pair watermarks with Purview Data Loss Prevention (DLP) policies and encryption. Position watermarks as audit-trail / user-awareness signals, not tamper-proof controls.

## External links

- [Manage sensitivity labels in Office apps (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/sensitivity-labels-office-apps)
- [Content marking with sensitivity labels (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/encryption-sensitivity-labels)
