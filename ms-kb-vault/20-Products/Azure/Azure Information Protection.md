---
type: product
suite: Azure
category: security
status: retired-rebranded
pillars: [EMS, Security]
deployment-model: [cloud]
in-skus: [EMS-E5, M365-Business-Premium]
aliases: [AIP, AIP P1, AIP P2, AIP Premium P1, AIP Premium P2, Azure Information Protection P1, Azure Information Protection P2, Azure Information Protection Premium P1, Azure Information Protection Premium P2, MIP]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Purview Information Protection]]"
  - "[[Microsoft Purview]]"
  - "[[Microsoft Purview Data Loss Prevention]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Enterprise Mobility + Security E5]]"
  - "[[Microsoft Azure]]"
tags: [product, azure, security, legacy, redirect]
url: https://learn.microsoft.com/en-us/azure/information-protection/
---

# Azure Information Protection

> **Legacy brand — Azure Information Protection (AIP) has been absorbed into [[Microsoft Purview Information Protection]].** The AIP Unified Labeling add-in for Office was retired 11 April 2024 and disabled in Office after 1 May 2024; labels and protection are now native in Office apps. The underlying client and scanner have been **renamed** (not retired) to "Microsoft Purview Information Protection Client" and "Microsoft Purview Information Protection Scanner." **For new conversations, use [[Microsoft Purview Information Protection]].** This note exists to redirect older references and preserve the AIP P1 / P2 license-entitlement language used in legacy SKU catalogs (EMS E5, M365 Business Premium, O365 service descriptions).

## What "AIP" means in 2026

Azure Information Protection was Microsoft's classification + labeling + encryption product for documents and email, originally launched as an Azure-branded service on top of the Rights Management Service (RMS). Over 2020-2024 Microsoft progressively consolidated AIP, Microsoft Information Protection (MIP), and Office 365 DLP into a unified stack managed through the Microsoft Purview portal.

**As of April 2026, "AIP" persists only as:**
- **A legacy license-entitlement SKU name** — "Azure Information Protection Premium P1" still appears in service descriptions and add-on catalogs (EMS E5 includes "AIP P2 capabilities"; M365 Business Premium includes "AIP P1"). The underlying capabilities are now delivered through [[Microsoft Purview Information Protection]] and sensitivity labels.
- **The legacy UI label in some tenant configurations** — tenants provisioned before the Purview rename may still see "AIP" in portal breadcrumbs or classic management surfaces being migrated.
- **Renamed components that remain supported** — the AIP unified labeling client for Windows (renamed Microsoft Purview Information Protection client) and its bundled components (information protection scanner, file labeler, viewer, and PowerShell module — now the `purviewinformationprotection` module) continue to work. Microsoft has NOT retired these; they're the same product line under new names. The right-click File Explorer menu is now labeled "**Apply sensitivity label with Microsoft Purview**".

## What's retired vs what's renamed

**Retired (no longer supported):**
- **AIP Unified Labeling add-in for Office** — retired 11 April 2024; disabled after 1 May 2024. Replaced by native labeling built into Microsoft 365 Apps (Word, Excel, PowerPoint, Outlook on Windows/Mac/web/mobile). No action needed — users get the newer UX automatically in supported Office versions.
- **AIP classic client + classic portal** — retired years earlier; customers migrated to unified labeling + Purview portal.
- **AIP mobile viewer / RMS Sharing App** — retirement announced; verify current status at write time for customer quotes.

**Renamed (still fully supported):**
- **Microsoft Purview Information Protection client** (formerly AIP unified labeling client for Windows) — bundles four components: the **information protection scanner**, **file labeler** (right-click in File Explorer), **viewer**, and **PowerShell module** (`purviewinformationprotection`). Installer is now `PurviewInfoProtection.exe` / `.msi`. Windows-only — for Mac, see "Upcoming" below.
- **Information protection scanner** (formerly AIP Scanner) — on-prem file-share scanner for labeling and protecting files at rest on network shares and SharePoint Server libraries.
- **Information protection file labeler / viewer** — Windows File Explorer integration for applying and viewing protected content.
- **Microsoft Purview Information Protection PowerShell module** (formerly AIP PowerShell module) — administration commandlets.

**Upcoming (not yet shipped):**
- **Microsoft Purview Information Protection File Labeler + Viewer for Mac** — announced release before 30 May 2026. Verify current availability at quote time.

## What replaces it

**[[Microsoft Purview Information Protection]]** — the current branded product, portal, and conceptual home. Sensitivity labels, auto-labeling, label policies, protection templates, and the underlying MIP SDK all live under the Purview brand now. License entitlements (AIP P1 / P2) map to Purview Information Protection capabilities one-for-one.

## What to do when you see "AIP" in older docs or customer quotes

- **In Microsoft service descriptions / SKU listings** — "AIP P1 / P2" is still the formal entitlement name in some license catalogs. When quoting, use "Purview Information Protection (includes former AIP P1 / P2 capabilities)" to bridge old-to-new vocabulary for customers.
- **In third-party compliance questionnaires** — customers asked to attest they use "Azure Information Protection" should be guided to answer with the current product name ("Microsoft Purview Information Protection") with a note that it is the successor/rebrand.
- **In customer environments with existing AIP deployments** — there is no migration project required for most customers; labels and protections carry over. Customers still on AIP classic client (deprecated earlier) should be migrated to the current Purview-branded client. The AIP Unified Labeling add-in in Office is already auto-replaced by native labeling.
- **In partner services collateral** — rewrite to "Microsoft Purview Information Protection." Keep a parenthetical "(formerly Azure Information Protection)" for customer recognition during the transition.

## VAR positioning

- **Don't sell AIP as a current product.** It's a legacy brand. Lead with [[Microsoft Purview Information Protection]] — same capabilities, current marketing, current portal.
- **Bridge the SKU vocabulary for customers.** Customer purchasing teams still see "AIP P1 / P2" on renewal paperwork. Clarify once: "AIP P1 / P2" = "Purview Information Protection capabilities delivered as part of [M365 Business Premium / EMS E5 / standalone add-on]." After the first clarification, use the current name.
- **The scanner persists — plan it deliberately.** The on-prem file-share scanner (renamed Purview Information Protection Scanner) is a real tool for labeling files at rest outside M365 (on file servers, SharePoint on-prem, etc.). For customers with significant on-prem unstructured data, scanner deployment is a real services engagement — now and going forward. Don't treat "AIP" as retired when the scanner still carries that operational role.
- **License-entitlement implications are unchanged.** Customers with EMS E5, M365 E5, or M365 Business Premium retain the entitlements formerly called "AIP P1 / P2." New conversations should describe these as sensitivity-label + encryption + DLP capabilities delivered through Purview, not as a separate AIP product line.

## Related

- [[Microsoft Purview Information Protection]] — current product; all new work lives here
- [[Microsoft Purview]] — umbrella portfolio
- [[Microsoft Purview Data Loss Prevention]] — complementary DLP capabilities, same label substrate
- [[Microsoft 365 Business Premium]] — includes "AIP P1" entitlement (now delivered via Purview IP)
- [[Enterprise Mobility + Security E5]] — includes "AIP P2" entitlement (now delivered via Purview IP)
- [[Microsoft Azure]] — historical brand home

## External links

- [Microsoft Purview Information Protection documentation (successor)](https://learn.microsoft.com/en-us/purview/information-protection)
- [AIP removed and sunset services](https://learn.microsoft.com/en-us/azure/information-protection/removed-sunset-services)
- [Retirement notification — AIP Unified Labeling add-in for Office](https://techcommunity.microsoft.com/blog/microsoft-security-blog/retirement-notification-for-the-azure-information-protection-unified-labeling-add-in-for-office/3791908)
- [Microsoft Azure Information Protection service description (legacy reference)](https://learn.microsoft.com/en-us/office365/servicedescriptions/azure-information-protection)
