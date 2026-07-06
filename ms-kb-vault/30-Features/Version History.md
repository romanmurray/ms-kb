---
type: feature
category: content
aliases: [File Versioning, Document Versioning]
provided-by:
  - "[[SharePoint Online]]"
  - "[[OneDrive for Business]]"
included-in:
  - "[[SharePoint Online Plan 1]]"
  - "[[SharePoint Online Plan 2]]"
  - "[[OneDrive for Business Plan 1]]"
  - "[[OneDrive for Business Plan 2]]"
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 Business Standard]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Microsoft 365 F1]]"
  - "[[Microsoft 365 F3]]"
  - "[[Office 365 E1]]"
  - "[[Office 365 E3]]"
  - "[[Office 365 E5]]"
  - "[[Office 365 F3]]"
related-features:
  - "[[Document Libraries]]"
  - "[[File storage and sharing]]"
tags: [feature, content, storage]
url: https://support.microsoft.com/office/enable-and-configure-versioning-for-a-list-or-library-1555d642-23ee-446a-990a-bcab618c7a37
---

# Version History

> Per-file history of changes in SharePoint libraries and OneDrive. New libraries default to **automatic version retention** ("intelligent versioning"); legacy libraries default to 500 major versions. Lets users view, compare, and restore previous versions without IT help.

## Provided by

- [[SharePoint Online]] (document library versioning)
- [[OneDrive for Business]] (per-user file versioning)

## Related features

- [[Document Libraries]] (versioning is a library-level setting)
- [[File storage and sharing]]

## Default retention has shifted

Microsoft has been rolling out **automatic version retention** (intelligent versioning) as the default for newly-created libraries — older versions thin out over time on a graduated schedule rather than being held to a flat ceiling. The historical "500 major versions" default still appears on libraries created before the rollout and remains an admin-configurable target. **Verify the version-retention setting per library at quote time** if a customer is depending on a specific cap for compliance or storage-budget reasons; defaults have changed and continue to evolve. Admins can override to manual limits or count-and-time policies via PowerShell or library settings.

## Included in licenses

Versioning capability is universal across all SharePoint/OneDrive-including SKUs. Admins can raise, lower, or replace the retention policy per library.

- 🎫 [[SharePoint Online Plan 1]] / [[SharePoint Online Plan 2]] (standalone; end-of-sale June 2026)
- 🎫 [[OneDrive for Business Plan 1]] / [[OneDrive for Business Plan 2]] (standalone; end-of-sale June 2026)
- 🎫 [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard]] / [[Microsoft 365 Business Premium]]
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]]
- 🎫 [[Office 365 E1]] / [[Office 365 E3]] / [[Office 365 E5]]
- 🎫 [[Microsoft 365 F1]] / [[Microsoft 365 F3]] / [[Office 365 F3]]

⚠ **F1 reads versions but cannot create them.** Microsoft 365 F1 holds **SharePoint Kiosk** entitlements: F1 users can view a file's version history and read prior versions if they have access to the file, but cannot edit the file (and therefore cannot create new versions). Version history is a side effect of authoring — for F1 it's a read-only audit view.

## External links

- [Enable and configure versioning for a list or library](https://support.microsoft.com/office/enable-and-configure-versioning-for-a-list-or-library-1555d642-23ee-446a-990a-bcab618c7a37)
- [Manage versioning in SharePoint](https://learn.microsoft.com/en-us/sharepoint/manage-versioning)
