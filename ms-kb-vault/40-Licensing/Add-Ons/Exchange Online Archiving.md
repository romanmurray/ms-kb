---
type: license
suite: Exchange
sku-family: Archive
price-usd: 3.00
billing: per-user-per-month
aliases: [EOA, Exchange Archiving]
prerequisites:
  - "[[Exchange Online Plan 1]]"
  - "[[Office 365 E1]]"
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 Business Standard]]"
  - "[[Microsoft 365 F3]]"
  - "[[Office 365 F3]]"
includes-features:
  - "[[In-Place Archive]]"
  - "[[Litigation Hold]]"
step-up:
  - "[[Exchange Online Plan 2]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Office 365 E3]]"
  - "[[Microsoft 365 E3]]"
tags: [license, addon, exchange, archiving, compliance]
url: https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-archiving-service-description/exchange-online-archiving-service-description
---

# Exchange Online Archiving (license)

> Per-user add-on that lights up the [[In-Place Archive|archive mailbox]] (100 GB default, auto-expanding to 1.5 TB) plus In-Place Hold and [[Litigation Hold]] for primary Exchange mailboxes on Plan 1-tier SKUs that don't include archive by default. **$3/user/month** — sold in two flavors: EOA for Exchange Online (attach to cloud mailbox) and EOA for [[Exchange Server]] (attach to on-prem mailbox in a hybrid deployment). Same SKU price, same archive entitlement.

**Price:** $3.00 /user/month (annual billing) — **unchanged in the July 2026 update** (standalone SKU, not part of the M365 suite increase).
**Prerequisites:** An active Exchange mailbox on a Plan 1-equivalent SKU — [[Exchange Online Plan 1]], [[Office 365 E1]], [[Microsoft 365 Business Basic]], [[Microsoft 365 Business Standard]], [[Microsoft 365 F3]], or [[Office 365 F3]]. Also eligible per Microsoft's EOA service description: Exchange Online Kiosk, Office 365 A1 (Education), Office 365 G1 (Government). Customers on Exchange Online Plan 2-equivalent SKUs ([[Office 365 E3]] / [[Office 365 E5]] / [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]] / [[Microsoft 365 Business Premium]]) already include the archive mailbox — **do not quote EOA on top**.
**Channels:** CSP/NCE, MPSA (USGCC), EA (+EAS, SCE) [Additional Product, USGCC], MCA-E [Additional Product], OVOVS [Non-Organization Wide in Open Value], EES [Additional Product, Student Offering — plus academic-specific **Exchange Online Archiving for Exchange Server A** SKU for Org-Wide + Student counts], Open License (Open Minimum, renewals only — sales-closed program), Web Direct. Both **EOA for Exchange Online (User SL)** and **EOA for Exchange Server (User SL)** publish across the same channel set. **Near-universal channel coverage** — among the broadest add-on footprints in the vault, comparable to [[Power BI Pro]].

**Cross-agreement notes:** EOA tagged "Additional Product" in EAEASSCE/MCA, "Open Minimum" in OL, "Non-Organization Wide in Open Value" in OVOVS, "USGCC" in MPSA + EAEASSCE — explicit per-user attach required across programs. **ECAL Suite grandfathering**: per identical clauses in MCA / EAEASSCE / MPSA / OVOVS / EES / OL Product Terms, customers with active Software Assurance on Enterprise CAL Suite as of **November 30, 2014** ("Qualifying Customers" — EA, ESE, or EES enrollments only) get rights to **EOA for Exchange Server, Data Loss Prevention, and Exchange Online Protection** as part of the legacy ECAL Suite entitlement. M365 / O365+EMS customers under those same enrollments also inherit EOA for Exchange Server access via the legacy ECAL framing. This grandfathering is narrow (date-locked to 2014 SA status) but can save active SA customers from buying EOA separately. **Bundled-in detection**: NOT bundled in any base SKU — equivalent entitlement comes via Exchange Online Plan 2 inside O365 E3+/E5/M365 E3+/M365 E5/M365 E7/Business Premium (already covered in Bundled in section).

## VAR positioning

- **Always model the Business Premium comparison first (SMB).** A customer on [[Microsoft 365 Business Standard]] ($12.50) asking for the archive lands at $15.50/u/mo with EOA attached. [[Microsoft 365 Business Premium]] is $22/u/mo and delivers the archive *plus* [[Microsoft Intune|Intune]], [[Microsoft Defender for Business]], [[Azure Information Protection|AIP P1]], and [[Microsoft Defender for Office 365 Plan 1|MDO P1]]. For most SMB quotes, the Premium jump is better value than EOA-on-Standard. Quote EOA only when the customer explicitly wants "compliance only, security stack unchanged."
- **Common misconception:** customers assume "if I have Exchange Online, I have an archive." **Plan 1-tier mailboxes have no archive mailbox at all** — compliance tooling (eDiscovery, retention) still works against the primary, but there's no secondary Online Archive folder in Outlook and neither In-Place Hold nor [[Litigation Hold]] is available. EOA adds all three.
- **Auto-expanding is opt-in, not default.** EOA provides a **100 GB base archive**; the documented 1.5 TB ceiling is only reached via admin-enabled auto-expanding (`Set-OrganizationConfig -AutoExpandingArchive $true`). If a customer's driver is "unlimited archive to keep everything forever" — that language is outdated. Microsoft ended the "unlimited" framing and the current ceiling is 1.5 TB per mailbox, admin-enabled, opt-in.
- **[[Exchange Server]] (on-prem) is the less-obvious use case.** EOA for Exchange Server licenses a cloud-hosted archive mailbox for on-prem / hybrid customers — primary mailbox stays on Exchange Server, archive lives in Exchange Online. Useful for statutory retention (7+ year) scenarios on organizations not ready for full cloud migration. Same $3/u/mo price; licensed per user, not per on-prem mailbox. **Three caveats for EOA for Exchange Server in 2026**: (1) **In-Place eDiscovery no longer supported in current Exchange hybrid deployments** — organizations must conduct separate searches for on-prem and cloud mailboxes; (2) **Outlook on the web access to the cloud archive has been discontinued** for EOA for Exchange Server (Microsoft published the OWA archive retirement; on-prem hybrid users access the archive through full Outlook only); (3) **Auto-expanding archive is unsupported on Exchange Server 2010** — only later supported versions of Exchange Server are eligible. Cloud-side EOA (EOA for Exchange Online) retains both In-Place eDiscovery AND Outlook on the web archive access.
- **F3 kiosk archive is technically eligible but narrow.** [[Microsoft 365 F3]] / [[Office 365 F3]] primary mailboxes are 2 GB web/mobile only — archive utility is limited by the small primary, but adding EOA gives frontline workers the same archive + hold entitlement as knowledge workers. Ask the customer *why* they want archive on F3 seats — if the driver is retention/hold compliance across the whole workforce, F3+EOA closes that gap.
- **No competitive frame for the archive itself.** The mailbox archive is a Microsoft-native capability. Third-party archive vendors (Mimecast, Barracuda, Veritas Enterprise Vault) compete on *journaling* + *immutable compliance archive* depth — not on the archive mailbox surface. If a customer is regulated (FINRA, SEC 17a-4, MiFID II), EOA is necessary but not sufficient — they need a journaling + WORM archive solution on top.

## Step-up paths

- ⬆ [[Exchange Online Plan 2]] ($8/u/mo) — includes the archive + In-Place Hold + Litigation Hold + larger primary mailbox (100 GB vs 50 GB); beats EOA+P1 stacking on $/feature when primary mailbox capacity also matters
- ⬆ [[Microsoft 365 Business Premium]] — for SMBs; adds Intune, Defender for Business, AIP P1 on top of the archive entitlement
- ⬆ [[Office 365 E3]] / [[Microsoft 365 E3]] — for enterprise; includes EXO P2 + advanced [[Microsoft Purview|Purview]] retention / DLP / eDiscovery

## Compatible add-ons

- (none specifically pair with EOA — it's a leaf SKU that lights up archive entitlement; stacks freely alongside other add-ons on the same user)

## Bundled in

- ❌ EOA is **not** bundled. The equivalent entitlement (archive mailbox + In-Place Hold + Litigation Hold) is delivered via Exchange Online Plan 2 in:
  - ✅ [[Office 365 E3]] / [[Office 365 E5]]
  - ✅ [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]]
  - ✅ [[Microsoft 365 Business Premium]]
  - ✅ [[Exchange Online Plan 2]] (standalone)

## Includes (key features)

- [[In-Place Archive]] — secondary archive mailbox, 100 GB default, auto-expanding to 1.5 TB (opt-in via `Set-OrganizationConfig -AutoExpandingArchive $true`); shared mailboxes eligible only when growth ≤ 1 GB/day; journaling/transport-rule/auto-forward into the archive is prohibited per service description
- In-Place Hold — preserve specific mailbox content matching a query for a defined period
- [[Litigation Hold]] — preserve all mailbox content (primary + archive) against deletion, typically for legal proceedings
- MRM (Messaging Records Management) retention tags — move items between primary and archive on schedule
- Personal tags + default archive policies for end-user and admin-managed retention
- Retention policies (Microsoft 365 retention applied to the archive)
- In-Place eDiscovery (EOA for Exchange Online only; no longer supported for EOA for Exchange Server in current hybrid deployments)
- IRM via Windows Server AD RMS (both EOA flavors; on-prem RMS server required and managed separately)

## Not included in EOA (common misframing)

- **IRM via [[Azure Information Protection]]** — EOA's archive does not include AIP-based Information Rights Management. Service description explicitly lists this as "No". Buy AIP P1 / E5 Compliance separately for IRM.
- **Purview retention labels / policies** — EOA includes Exchange-native MRM tags only; Purview-wide retention labels (cross-M365) require M365 E3+ or E5 Compliance
- **Advanced eDiscovery** (custodian management, hold notifications, review sets) — E5 / E5 Compliance territory
- **Purview Data Loss Prevention** — separate add-on or bundled in E3+

## Best for

- Plan 1-tier mailbox customers ([[Microsoft 365 Business Basic]], [[Microsoft 365 Business Standard]], [[Office 365 E1]]) with growing mailbox sizes who need archive + hold but aren't ready for Business Premium / E3
- [[Exchange Server]] on-prem customers wanting a cloud-hosted archive mailbox (hybrid stretch-archive) without full migration
- Frontline/F3 workforces where retention or legal-hold compliance needs to cover every mailbox, regardless of primary size
- Compliance / legal-hold scenarios where the primary driver is [[Litigation Hold]] rather than mailbox capacity

## External links

- [Exchange Online Archiving service description (Microsoft Learn)](https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-archiving-service-description/exchange-online-archiving-service-description)
- [Enable auto-expanding archiving (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/enable-autoexpanding-archiving)
- [Exchange Online Archiving pricing (Microsoft)](https://www.microsoft.com/en-us/microsoft-365/exchange/microsoft-365-archiving)
