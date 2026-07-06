---
type: product
suite: M365
category: productivity
pillars: [Office-365]
deployment-model: [cloud]
in-skus: [M365-Apps-enterprise]
aliases: [Office 365 ProPlus, Microsoft 365 Apps]
part-of:
  - "[[Microsoft 365]]"
included-in:
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Microsoft 365 F3]]"
  - "[[Office 365 E3]]"
  - "[[Office 365 E5]]"
  - "[[Microsoft 365 Apps for Business]]"
  - "[[M365 Apps for enterprise]]"
related:
  - "[[Microsoft 365]]"
  - "[[Microsoft Word]]"
  - "[[Microsoft Excel]]"
  - "[[Microsoft PowerPoint]]"
  - "[[Microsoft Outlook]]"
  - "[[Microsoft OneNote]]"
  - "[[Microsoft Access]]"
  - "[[Microsoft Publisher]]"
  - "[[Microsoft Intune]]"
  - "[[Microsoft Configuration Manager]]"
  - "[[OneDrive for Business]]"
  - "[[Microsoft 365 Apps for Business]]"
tags: [product, m365, productivity, desktop-apps]
url: https://learn.microsoft.com/en-us/microsoft-365-apps/
---

# Microsoft 365 Apps for enterprise

> **The Office desktop apps as a subscription — Word, Excel, PowerPoint, Outlook, OneNote, plus Windows-only Access and Publisher — licensed per-user for up to 5 PCs/Macs, 5 tablets, and 5 phones.** Formerly *Office 365 ProPlus*; renamed **Microsoft 365 Apps for enterprise** in 2020. Bundled into every commercial M365 enterprise SKU (E3, E5, E7, F3) and the full-client Office 365 SKUs (O365 E3, O365 E5); also available as a **standalone per-user subscription** for customers who only need the desktop apps without Exchange/SharePoint/Teams services. Delivery is **Click-to-Run** with streamed installation, incremental updates, and channel-based release cadence (Current Channel monthly, Monthly Enterprise, Semi-Annual Enterprise).

## What it is

M365 Apps for enterprise is the **commercial-subscription edition of the Office desktop applications**. It's distinct from Office perpetual (Office LTSC, one-time purchase, no feature updates) and from Office Online (browser-only web apps). Customers on this subscription get continuously-updated desktop apps with enterprise-grade deployment, update control, and compliance integrations.

### Included applications

- **[[Microsoft Word]]**, **[[Microsoft Excel]]**, **[[Microsoft PowerPoint]]**, **[[Microsoft Outlook]]**, **[[Microsoft OneNote]]** — cross-platform (Windows, macOS, iOS, Android, web via OneDrive)
- **[[Microsoft Access]]** — Windows only, desktop relational-database app (legacy-maintenance strategy; new database apps should target Power Apps + Dataverse per Access note)
- **[[Microsoft Publisher]]** — Windows only, legacy desktop publishing. Microsoft is retiring Publisher with a hard cutoff on **October 13, 2026** — after that date M365 subscribers lose installation access entirely (the app is removed from M365 Apps and `.pub` files cannot be opened or edited via any subscription). Office LTSC 2024 already does not include Publisher.
- **OneDrive sync client** — desktop-class file sync for [[OneDrive for Business]] and SharePoint libraries
- **Microsoft Teams classic / new Teams** — historically packaged with M365 Apps; Teams is now licensed separately as a product (see [[Microsoft Teams]])
- **Skype for Business client** — retired (Skype for Business Online retired July 31, 2021); the desktop client is deprecated

### Device entitlement per user

- **5 PCs or Macs** — install on up to 5 desktops/laptops
- **5 tablets** — install on iPad, Android tablets, Windows tablets
- **5 phones** — install mobile Office apps on up to 5 smartphones

Activation is per-user via Entra ID signin. If a user signs into a 6th device, the least-recently-used activation is deactivated. Shared-computer activation (SCA) is available for multi-user scenarios (Remote Desktop Session Host, multi-session Windows 11 Enterprise / AVD, kiosks).

### Update channels

- **Current Channel** — monthly feature updates, default for most commercial deployments
- **Monthly Enterprise Channel** — predictable monthly cadence on the second Tuesday of each month; preferred when IT wants synchronized rollouts
- **Semi-Annual Enterprise Channel** — feature updates every 6 months; appropriate for regulated / slow-change environments. Security updates still monthly.
- **Beta Channel** / **Current Channel (Preview)** — early-access channels for pilot groups

### Delivery and deployment

- **Click-to-Run (C2R)** — the installation technology; streams the base install in minutes, then downloads remaining components in background. Updates are incremental.
- **Office Deployment Tool (ODT)** — XML-configured bulk deployment; controls channel, bitness (32-bit vs 64-bit), language packs, excluded apps
- **[[Microsoft Intune]] app policies** — modern cloud deployment; push M365 Apps with channel + app-exclusion configuration
- **[[Microsoft Configuration Manager]]** — on-prem deployment; co-management with Intune during transition
- **Group Policy** — policy-based configuration for Office apps (macro settings, sensitivity labels, telemetry opt-outs)

## Pricing model

**Per-user subscription**. Pricing is per user per month with annual-commitment discounts.

- **Standalone** — the dedicated SKU for customers who want only the desktop apps (no Exchange, SharePoint, Teams services): **$14.00/user/month** since July 2026 (raised from $12.00), with a per-device variant at **$42.00/device/month**. See the [[M365 Apps for enterprise]] license note for channels, step-up math, and the per-device fit.
- **Bundled in M365 E3 / E5 / E7 / F3** — no separate quote; the Apps entitlement is rolled into the M365 per-user price
- **Bundled in O365 E3 / E5** — same; O365 SKUs include M365 Apps for enterprise plus the Exchange/SharePoint/Teams services
- **Not included in O365 E1 or lower** — O365 E1 is web-and-mobile-only; customers on E1 who need desktop apps need to add either standalone M365 Apps for enterprise or upgrade to O365 E3+
- **Microsoft 365 Apps for Business** — SMB variant, 300-user cap, lower per-user price; included in **Microsoft 365 Business Standard** and **Premium**. See [[Microsoft 365 Apps for Business]] license note.

**Typical project spend:** mostly absorbed into M365 / O365 subscription costs. Standalone M365 Apps deals are a narrower motion — customers picking this are usually on a legacy Exchange/SharePoint setup keeping their service layer, only modernizing desktop-app licensing.

## Included in licenses

- 🎫 [[Microsoft 365 E3]]
- 🎫 [[Microsoft 365 E5]]
- 🎫 [[Microsoft 365 E7]]
- 🎫 [[Microsoft 365 F3]]
- 🎫 [[Office 365 E3]]
- 🎫 [[Office 365 E5]]

Also available as the standalone [[M365 Apps for enterprise]] SKU ($14.00/user/month since July 2026). SMB equivalent is [[Microsoft 365 Apps for Business]] (300-user cap, bundled in M365 Business Standard / Premium).

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft 365 Apps for enterprise** (this note) | Subscription Office desktop apps, continuously updated, 5+5+5 devices per user | Office LTSC / perpetual Office | **Subscription vs perpetual.** M365 Apps for enterprise gets continuous feature updates, is licensed per-user on a monthly/annual commitment, and gets deprecated if the subscription lapses. Office LTSC is one-time purchase, 5-year support window, no new features after GA, per-device licensing. |
| **Office LTSC (Long-Term Servicing Channel)** | Perpetual-license Office for fixed / offline / regulated environments | M365 Apps | See above. LTSC fits scenarios where subscription licensing is infeasible (offline installations, specialty devices, some government contracts). Latest is **Office LTSC 2024**. Not a mainstream desktop option. |
| **Office Online / M365 web apps** | Browser-based Word / Excel / PowerPoint / OneNote | M365 Apps | Web apps included in **every** M365 / O365 SKU (including O365 E1 and F1/F3). M365 Apps for enterprise is the *desktop* app subscription on top of that. Many customers have web-app access through their existing O365 E1 but don't know the desktop apps are a separate entitlement. |
| **[[Microsoft 365 Apps for Business]]** | SMB variant, 300-user cap | M365 Apps for enterprise | Same Office app set; **the business SKU has a 300-user maximum** and is bundled into **M365 Business Standard / Premium** (also 300-user-capped SKUs). Enterprise variant has no user cap and bundles into E3/E5/E7/F3. Customers crossing 300 users must migrate to M365 Apps for enterprise. |
| **Microsoft 365 Apps for enterprise (device)** | Per-device shared-computer activation SKU | Per-user M365 Apps | Narrower niche — for multi-user scenarios (RDS farms, shared kiosks). Customers typically get this via shared-computer activation on the standard per-user SKU instead; the dedicated device SKU is for narrow-use cases. |
| **[[Microsoft Teams]]** | The Teams collaboration app | M365 Apps | Historically packaged with M365 Apps installer; **now licensed separately** as [[Microsoft Teams Enterprise]] or [[Microsoft Teams Essentials]]. The Teams-bundle-with-Office unbundling happened under EU regulatory pressure (announced 2023, global in 2024). Don't assume Teams is "part of" M365 Apps anymore. |
| **Copilot in Word / Excel / PowerPoint / Outlook** | The AI features inside M365 Apps | M365 Apps | Copilot requires a separate **[[Microsoft 365 Copilot]]** per-user license. The Office apps are capable of surfacing Copilot once the user has both M365 Apps entitlement AND a Copilot license. Don't position M365 Apps as "includes Copilot." |

**Rule of thumb:** if the customer has M365 E3 or O365 E3 (or higher), M365 Apps for enterprise is included — desktop apps are activated on Entra ID signin. If they're on O365 E1 or F1 and want desktop apps, they need standalone M365 Apps for enterprise or an upgrade to O365 E3. If they need regulatory/offline licensing, Office LTSC is the specialty path.

## Where it surfaces

- **Click-to-Run installer** — streamed install on first launch after entitlement is granted
- **[[Microsoft Intune]] app deployment** — Intune → Apps → Windows → M365 Apps configuration policy
- **[[Microsoft Configuration Manager]]** — M365 Apps deployment via CM (on-prem or co-managed)
- **Office Deployment Tool (ODT)** — XML-driven custom deployment
- **Office customization tool (config.office.com)** — web UI to generate ODT XML
- **M365 admin center** — license assignment and channel policy management per user
- **Group Policy** — Office-specific ADMX templates for policy configuration

## VAR positioning

- **"Is Office included in our M365 deal?" — yes, from E3 up.** Same question pattern as Windows. Customers with M365 E3 / E5 / E7 / F3 or O365 E3 / E5 have M365 Apps for enterprise bundled. Customers on O365 E1 or F1 have web-and-mobile apps but not the desktop apps; that's a common customer blind spot, worth flagging.
- **Standalone M365 Apps is a narrower motion.** Customers who buy M365 Apps for enterprise standalone are typically (a) on a legacy on-prem Exchange / SharePoint they're keeping, or (b) in a scenario where the M365 service layer is licensed some other way. It's not a common fresh-deal anchor SKU; more commonly comes up when disentangling legacy licensing during an audit or renewal.
- **Channel strategy is a services conversation.** Current Channel (monthly features) vs Monthly Enterprise Channel (predictable monthly rollout) vs Semi-Annual Enterprise Channel (6-month features, monthly security) — picking the right channel per user group is a real IT decision with testing and pilot-ring implications. VAR angle: services engagement around Intune deployment policies + pilot-group management + update-cadence optimization.
- **64-bit vs 32-bit migration is still live.** Some legacy M365 Apps installations are still 32-bit. 64-bit is Microsoft's recommended default now (required for >2GB Excel files, advanced Power Query scenarios). Migration is non-trivial — macro-heavy customers with 32-bit ActiveX dependencies face compatibility costs. If the customer has complex Excel or Access apps, a 64-bit migration assessment is a concrete services scope.
- **Click-to-Run vs MSI legacy.** Pre-2020 Office deployments could use MSI installers. M365 Apps for enterprise is **Click-to-Run only**; customers still running MSI-deployed Office installs must convert to C2R for modern updates. Microsoft deprecated MSI-based Office deployment with Office 2021 / LTSC 2024; C2R is the only path forward for subscription customers.
- **Teams unbundling awareness.** Since 2024, Teams is licensed separately from M365 Apps and M365 bundles. Customers with old M365 E3 contracts still include Teams; **new M365 E3 without Teams** is a distinct SKU. Verify the customer's actual Teams entitlement before positioning — don't assume Teams is part of their M365 Apps install.
- **Competitive landscape:**
    - **Google Workspace** — browser-first productivity suite (Docs, Sheets, Slides, Gmail, Drive); strong in education and Chrome-native shops; weaker offline / desktop experience than M365 Apps
    - **LibreOffice / OpenOffice** — open-source desktop suite; no subscription cost but no enterprise support, no Exchange integration, limited macro compatibility with Microsoft Excel/Word
    - **Apple iWork (Pages, Numbers, Keynote)** — Mac/iOS-native; free with Apple hardware; usable as a consumer layer but not competitive for enterprise Office interop
    - **Zoho Workplace, WPS Office, ONLYOFFICE** — alternative productivity suites; niche adoption, not common in Microsoft-shop customers
- **Positioning vs those competitors:** M365 Apps' differentiator is **ubiquity of Office file formats + enterprise-grade management + Microsoft-tenant-native integration**. Customers living in Word, Excel, PowerPoint, and Outlook (which is most commercial customers) find the file-format gravity plus the management stack (Intune, Entra ID, sensitivity labels, Purview DLP) decisive. Where M365 Apps loses: education / Chromebook-heavy customers where Google Workspace has web-first gravity, and cost-sensitive SMBs exploring open-source alternatives.

## Related

- [[Microsoft 365]] — parent product family
- [[Microsoft Word]], [[Microsoft Excel]], [[Microsoft PowerPoint]], [[Microsoft Outlook]], [[Microsoft OneNote]] — the primary included apps
- [[Microsoft Access]] — Windows-only database app; legacy-maintenance strategy
- [[Microsoft Publisher]] — Windows-only desktop publishing; retirement in progress
- [[Microsoft Intune]] — modern cloud deployment surface for M365 Apps
- [[Microsoft Configuration Manager]] — legacy on-prem deployment; co-managed during transition
- [[OneDrive for Business]] — desktop sync client bundled with M365 Apps
- [[Microsoft 365 Apps for Business]] — SMB variant, 300-user cap

## External links

- [Microsoft 365 Apps for enterprise documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoft-365-apps/)
- [Update channels for Microsoft 365 Apps](https://learn.microsoft.com/en-us/deployoffice/updates/overview-update-channels)
- [Office Deployment Tool (ODT)](https://learn.microsoft.com/en-us/microsoft-365-apps/deploy/overview-office-deployment-tool)
- [Microsoft 365 Apps pricing](https://www.microsoft.com/en-us/microsoft-365/business/microsoft-365-apps-for-business)
