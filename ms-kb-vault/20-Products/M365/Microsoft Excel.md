---
type: product
suite: M365
category: productivity
pillars: [Office-365]
deployment-model: [cloud]
in-skus: [M365-Apps-Business, M365-Business-Basic, M365-Business-Standard, M365-F3, O365-E1, O365-E3, O365-F3]
aliases: [Excel, Microsoft Excel, Excel for the web]
part-of:
  - "[[Microsoft 365]]"
  - "[[Microsoft 365 Apps for enterprise]]"
  - "[[Microsoft 365 Apps for Business]]"
related:
  - "[[OneDrive for Business]]"
  - "[[Power BI]]"
  - "[[Power Automate]]"
  - "[[Sensitivity Labels]]"
  - "[[Microsoft 365 Copilot]]"
included-in:
  - "[[Microsoft 365 Apps for Business]]"
  - "[[Microsoft 365 Business Standard]]"
  - "[[Microsoft 365 Business Premium|Premium]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5|E5]]"
  - "[[Microsoft 365 E7|E7]]"
  - "[[Office 365 E3]]"
  - "[[Office 365 E5|E5]]"
  - "[[Microsoft 365 F3]]"
tags: [product, m365, office-app, spreadsheet]
url: https://support.microsoft.com/excel
---

# Microsoft Excel

> The Office spreadsheet — desktop, web, and mobile. Bundled in every commercial M365/O365 SKU from Apps for Business upward. Excel carries the most workload-heavy customer scenarios in the Office stack — Power Query, Power Pivot, Office Scripts vs legacy VBA, and the 64-bit migration story all land here.

## What it is

Excel ships across four surfaces with shared `.xlsx` format. Surface parity is closer at the body level than for Word — divergence concentrates in advanced data tooling (Power Query / Power Pivot / Office Scripts), VBA support, and large-workbook performance:

- **Excel for Windows** — full desktop client, ships with [[Microsoft 365 Apps for enterprise]] / [[Microsoft 365 Apps for Business]]. The home of Power Pivot data models, Power Query (Get & Transform), full VBA + COM add-ins, and the 64-bit code path. Channel cadence is set at the M365 Apps level.
- **Excel for Mac** — full desktop client. Power Query and Power Pivot support has improved through 2024–2026 but historically lagged Windows; verify per-customer if data-model dependencies are critical. No VBA add-in compatibility with Windows-only XLAs.
- **Excel for the web** — browser client. Power Query refresh works for cloud connectors; legacy VBA macros do not run on the web. Office Scripts (TypeScript) is the web-supported automation path.
- **Excel Mobile (iOS, Android)** — touch-first; full read fidelity, limited authoring of advanced features.

## Part of

- ⬆ Suite: [[Microsoft 365]]
- Bundled into: [[Microsoft 365 Apps for enterprise]] (E3+/O365 E3+/F3) and [[Microsoft 365 Apps for Business]] (Business Standard/Premium)

## Included in licenses

- 🎫 [[Microsoft 365 Apps for Business]]
- 🎫 [[Microsoft 365 Business Standard]] / [[Microsoft 365 Business Premium|Premium]]
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5|E5]] / [[Microsoft 365 E7|E7]]
- 🎫 [[Office 365 E3]] / [[Office 365 E5|E5]]
- 🎫 [[Microsoft 365 F3]] (web + mobile only; no desktop install rights)

## Web-only in

- [[Microsoft 365 Business Basic]], [[Office 365 E1]], [[Microsoft 365 F1]] — Excel for the web only.

## 32-bit vs 64-bit Excel

The most common live migration question on the Excel desktop client:

- **64-bit is the Microsoft default for new installs** since 2019 and is required for workbooks above ~2 GB working memory, deep Power Query / Power Pivot models, and large Power Pivot data models.
- **32-bit lingers** in legacy customers because some old COM add-ins and ActiveX controls were 32-bit only. Macro-heavy customers with old XLA / OLE-DB / 3rd-party 32-bit data connectors face a real compatibility cost on migration.
- **Bitness is set at the M365 Apps installation level via [Office Deployment Tool](https://learn.microsoft.com/en-us/microsoft-365-apps/deploy/overview-office-deployment-tool) XML** — switching bitness on an installed system requires uninstall/reinstall, not an in-place flip.
- VAR angle: a 64-bit migration assessment for macro-heavy customers (financial-services modeling, manufacturing analytics) is a concrete services scope. See parent [[Microsoft 365 Apps for enterprise]] note for the channel-cadence + bitness conversation in IT context.

## Automation surfaces

- **Power Query (Get & Transform)** — ETL inside Excel; refresh from SQL, OData, REST, on-prem gateways. Available on Windows, Mac, and the web (with cloud-connector limitations on Mac/web).
- **Power Pivot** — in-workbook tabular data model, DAX measures. Windows desktop only on the M365 Apps SKUs (Mac partial; web read-only).
- **Office Scripts (TypeScript)** — cross-platform automation (Windows + Mac + web); the modern replacement for VBA, integrates with [[Power Automate]] for scheduled runs.
- **VBA** — legacy macro language; Windows + Mac desktop only, never on the web. Microsoft is not deprecating VBA but is steering net-new automation toward Office Scripts.
- **Office add-ins (Office.js)** — JavaScript task-pane add-ins, web-compatible.

## Integrates with

- [[OneDrive for Business]] / SharePoint — backing store for AutoSave, version history, real-time co-authoring
- [[Power BI]] — `Analyze in Excel`, Excel-as-Power-BI-source for tabular data models
- [[Power Automate]] — Office Scripts triggered by flows; scheduled refresh of Excel-stored datasets
- [[Sensitivity Labels]] — label persists with the workbook; DLP enforcement on E5/E7 conditions
- [[Microsoft 365 Copilot]] — formula generation, chart suggestions, data analysis pane

## Copilot integration

What a [[Microsoft 365 Copilot]] license actually adds in Excel:

- **Generate formulas** — natural-language prompt → suggested formula with explanation; works for most everyday formula patterns and many array / dynamic-array use cases.
- **Suggest charts and PivotTables** — context-aware suggestions over a selected range, including pivoted aggregations.
- **Data analysis pane** — narrative summary of a selected range (trends, outliers, suggested next questions), with one-click insertion of a chart or summary.
- **Python in Excel grounding** — when a workbook uses Python in Excel, Copilot can suggest Python code blocks (in addition to formulas) and explain output.
- **Anthropic Claude routing** — Claude is available as the Copilot reasoning model in Excel via the **"Copilot in M365 apps with Anthropic models"** admin toggle (introduced 2026-04-03; default-on in commercial cloud outside EU/EFTA/UK; default-on for EU/EFTA/UK tenants created after 2026-03-25; default-off for older EU/EFTA/UK tenants). Both this toggle AND the global Anthropic-subprocessor toggle (introduced Jan 7 2026) must be on for Claude to route in Excel. Unavailable in GCC, GCC High, DoD.

## Talking points

- Web Excel is in every commercial M365/O365 SKU; desktop install rights — and therefore Power Pivot, full VBA, and large-workbook performance — are the upgrade trigger from Business Basic / O365 E1 / F1.
- Power Query / Power Pivot are bundled at no additional cost in M365 Apps' desktop Excel — they're not separate SKUs. Customers reaching for a separate "ETL tool" for spreadsheet-scale problems usually already have it.
- The Office Scripts vs VBA conversation is real for net-new automation: Scripts are cross-platform and Power Automate-integrable, VBA isn't. Existing VBA shouldn't be force-migrated; new development should target Scripts.
- 64-bit migration discipline matters for macro-heavy customers — see the bitness section above and the parent [[Microsoft 365 Apps for enterprise]] note.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Excel (this note)** | Subscription Excel, all surfaces | Office LTSC Excel | Subscription gets continuous feature updates, Power Query advances, and Copilot integration; LTSC Excel is perpetual with no new features after GA. |
| **Excel for the web** | Browser client | Excel desktop | Web Excel is in every M365/O365 SKU; full Power Pivot + VBA are Windows-desktop-only. |
| **[[Power BI]]** | BI service, semantic models, dashboards | Excel + Power Pivot | Power BI is the enterprise BI surface for the same Power Query / DAX engine; Excel + Power Pivot is the workbook-scale version. Customers cross-grading from workbook models to enterprise governance go to Power BI. |
| **Power Pivot** | In-workbook tabular data model engine | Power Query | Power Pivot is the data-model engine (DAX); Power Query is the data-load layer (M / Get & Transform). They work together; only Power Pivot is gated on Windows desktop M365 Apps. |
| **Python in Excel** | Optional Python compute pane | Excel formulas | Python in Excel runs server-side via Microsoft Cloud (not on the local machine); included in M365 commercial SKUs at GA, with usage tiers tied to license. |

## External links

- [Excel help & learning](https://support.microsoft.com/excel)
- [Excel for the web](https://www.office.com/launch/excel)
- [Office Scripts overview](https://learn.microsoft.com/en-us/office/dev/scripts/overview/excel)
- [Power Query for Excel](https://learn.microsoft.com/en-us/power-query/power-query-what-is-power-query)
