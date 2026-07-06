---
type: product
suite: M365
category: productivity
pillars: [Office-365]
deployment-model: [cloud]
in-skus: [M365-Apps-Business, M365-Business-Standard, O365-E3]
aliases: [Access, MS Access]
part-of:
  - "[[Microsoft 365]]"
  - "[[Microsoft 365 Apps for enterprise]]"
  - "[[Microsoft 365 Business Standard]]"
  - "[[Microsoft 365 Business Premium|Premium]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 F1]]"
  - "[[Microsoft 365 F3]]"
  - "[[Microsoft 365 Apps for Business]]"
related:
  - "[[Azure SQL]]"
  - "[[SQL Server]]"
  - "[[SharePoint Online]]"
  - "[[Microsoft Dataverse]]"
  - "[[Power BI]]"
vendor: Microsoft
status: ga
tags: [product, m365, productivity, legacy]
url: https://www.microsoft.com/microsoft-365/access
---

# Microsoft Access

> Desktop relational-database application for Windows. Still shipping in [[Microsoft 365 Apps for enterprise]], still maintained — but **Microsoft's recommended path for new database apps is [[Power Apps]] + [[Microsoft Dataverse]]**. Access is legacy-strategy: support and modernize existing `.accdb` apps; don't start new projects on it.

## What it is

A Windows desktop application for building and running relational database apps — tables, queries, forms, reports, macros, VBA code — all packaged inside a single `.accdb` (or older `.mdb`) file. Historically the default SMB / departmental database tool; today a maintenance-mode product that remains in the Microsoft 365 Apps bundle and ships updates, but without a mobile, web, or Mac version and without significant new capability.

**Key constraints to know up front:**
- **Windows only.** No Mac build. No web client. No iOS/Android app. The database file can *live* on SharePoint / OneDrive for sync, but the Access application itself must run on a Windows desktop.
- **Single-user or small-LAN concurrency only.** Access's file-based locking doesn't scale past ~5-10 concurrent users reliably. Beyond that, split front-end / back-end with [[SQL Server]] (or [[Azure SQL]]) as the back-end.
- **Access Services in SharePoint is retired** (sunset completed 2023). Access Web Apps and Access Data Projects (ADP) are also gone. The product today is pure desktop.

## Part of

- ⬆ Suite: [[Microsoft 365]]
- 📦 Ships inside: [[Microsoft 365 Apps for enterprise]] (included in [[Microsoft 365 Business Standard]] / [[Microsoft 365 Business Premium|Premium]] / [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]]) and in Office LTSC 2024 Professional Plus. **Not** in [[Microsoft 365 Business Basic]] (no desktop apps), **not** in [[Microsoft 365 F1]] / [[Microsoft 365 F3]] (frontline desktop tier is web/mobile only), and **not** in [[Microsoft 365 Apps for Business]] (Apps for Business is the smaller SMB variant without Access or Publisher).

## Included in licenses

<!-- Populated by enrich.py from reverse links. Expected targets: Microsoft 365 Business Standard, Microsoft 365 Business Premium, Microsoft 365 E3, Microsoft 365 E5, Microsoft 365 E7. NOT Microsoft 365 Business Basic, NOT Microsoft 365 F1/F3, NOT Microsoft 365 Apps for Business. -->

## Migration path (Microsoft's current recommendation)

For **new** database applications, Microsoft steers customers to the modern stack:

- **[[Power Apps]]** (canvas or model-driven) as the UI layer — cross-platform (web, mobile, desktop), low-code, integrates with M365 identity and Conditional Access
- **[[Microsoft Dataverse]]** as the data layer — governed, secure, Entra-integrated, multi-user at enterprise scale
- **[[Microsoft Dataverse|Dataverse connector in Access]]** (GA since 2021) is the official migration bridge — Access can link Dataverse tables as if they were ODBC-linked tables, letting customers move data to Dataverse while keeping existing Access forms/reports/macros working during transition

Migration is **not free** — Access forms, reports, and VBA code do not map 1:1 to Power Apps. Typically the data layer migrates first (tables → Dataverse), then forms/reports get rebuilt in Power Apps incrementally over months. A single-user "expense tracker" Access file might not be worth migrating at all.

## Integrates with

- [[Azure SQL]] / [[SQL Server]] — the classic "Access front-end, SQL back-end" split-database pattern for departmental apps needing >10 concurrent users
- [[SharePoint Online]] — Access can link to SharePoint lists as data sources; the list becomes the multi-user-safe back-end
- [[Microsoft Dataverse]] — via the Dataverse connector, the formal migration bridge
- [[Power BI]] — Access `.accdb` files can be imported directly as Power BI data sources for reporting
- ODBC / OLE DB — Access as a reporting front-end to virtually any database

## Talking points (VAR lens)

- **"Access is dead" is the wrong framing.** It's shipping, supported, and in every enterprise M365 Apps install. What's dead is *greenfield* Access work — Microsoft hasn't added significant capability since Dataverse connector in 2021, and public roadmap items are maintenance-tier. Sell it as "here to stay for what you already have; stop building new on it."
- **The Access install base is massive and mostly invisible.** Finance teams, HR departments, and operations groups run critical workflows on `.accdb` files that IT doesn't know about. A typical mid-market customer has 5-50 production Access databases scattered across network shares. The discovery conversation is often more valuable than the migration project.
- **[[Microsoft 365 Business Basic]] customers don't have Access.** Common trap when SMB customers ask "can we just use our existing Access file?" on a Basic-tier deployment — answer is no, they need Standard or Premium at minimum. Real migration: upgrade the user to Business Standard (if they only need Access) or Business Premium (if endpoint security matters too).
- **Access Runtime is the deployment lifeline for "pay for one author, many users" scenarios.** Access Runtime is free and lets users open/run (but not modify) `.accdb` apps without having Access installed. If a customer has one "power user" who built the app and 20 users who just consume it, only the power user needs an Access-enabled license. Note: the power user still needs full Access (not Runtime) to develop/modify.
- **"Is this a Power Apps migration opportunity?" — depends on three signals:** (1) mobile/web access needed, (2) >10 concurrent users, (3) governance/audit requirements. If any are yes, Power Apps + Dataverse is a real conversation. If it's a 3-user departmental tool with no mobile need, migration is usually not worth it — leave the Access app alone.
- **Split databases (front-end `.accdb` linked to SQL back-end) are Microsoft's recommended Access pattern.** Avoids the file-locking concurrency ceiling. Common in regulated industries where the data needs to live in SQL for audit/backup reasons but the user-facing app is Access.
- **Don't quote Access as a feature differentiator** — it ships by default in the desktop-apps-included tiers. It becomes a talking point only when a customer is on Business Basic / F-series and needs to step up.

## External links

- [Microsoft Access (Microsoft 365 product page)](https://www.microsoft.com/microsoft-365/access)
- [Access developer documentation](https://learn.microsoft.com/en-us/office/client-developer/access/access-home)
- [Migrate an Access database to Dataverse](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/migrate-access-to-dataverse)
- [Download Access Runtime](https://www.microsoft.com/download/details.aspx?id=50040)
