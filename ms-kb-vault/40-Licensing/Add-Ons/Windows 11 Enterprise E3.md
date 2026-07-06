---
type: license
suite: M365
sku-family: Windows
price-usd: 7.63
billing: per-user-per-month
seat-cap: unlimited
aliases: [Windows E3, Windows 11 E3, Windows Enterprise E3]
prerequisites: []
includes-products:
  - "[[Windows 11 Enterprise]]"
includes-features:
  - "[[Azure Virtual Desktop]]"
  - "[[Windows 365]]"
  - "[[Quick Machine Recovery]]"
  - "[[Post-quantum security APIs]]"
compatible-addons:
  - "[[Windows 11 Enterprise E5]]"
step-up:
  - "[[Windows 11 Enterprise E5]]"
  - "[[Microsoft 365 E3]]"
best-for-roles:
  - "[[Developer]]"
  - "[[Executive]]"
tags: [license, addon, windows, endpoint]
url: https://www.microsoft.com/en-us/windows/business/compare-windows-11
---

# Windows 11 Enterprise E3

> The standalone per-user subscription that upgrades OEM Windows 11 Pro devices to [[Windows 11 Enterprise]] — for customers who need the Enterprise edition (AppLocker, Credential Guard, WDAC, Autopatch, LTSC rights) without buying the full M365 stack. Same Windows entitlement that ships inside [[Microsoft 365 E3]]; buy standalone only when the customer keeps a non-M365 productivity stack. Price raised from $6.63 to **$7.63 (+15%)** on July 1, 2026.

**Price:** $7.63 /user/month (annual commitment) — raised from $6.63 on July 1, 2026 (+15%) per Microsoft's [2026 M365 Packaging & Pricing Updates](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates) (announced Dec 4, 2025; expanded Feb 16, 2026).
**Per-device variant:** the legacy "Windows 11 Enterprise" per-device license rose from $5.85 to **$7.63 (+31%)** on July 1, 2026 — now price-matched to per-user E3 — and its packaging added basic resiliency features and Software Assurance (notable SA inclusion at this price point). A "Windows 11 Enterprise E3 Per User Add-on (to Enterprise per device)" SKU exists in Product Terms for mixed estates.
**Prerequisites:** none as a SKU — but the subscription activates Enterprise *over* a qualifying OEM Windows Pro base on the device; it is an edition upgrade, not a full OS license.
**Channels:** EA/EAS, MPSA, CSP/NCE, MCA-E, OVOVS; per-device Enterprise via volume licensing with Software Assurance. Listed in SS+ / EAEASSCE / MPSA Availability tables per Product Terms April 13, 2026.

## VAR positioning

- **The narrow-fit SKU.** Standalone Windows E3 exists for customers on [[Office 365 E3]]/[[Office 365 E5|E5]] or non-Microsoft productivity stacks who only need the Windows edition uplift. Anyone who also wants EMS/Entra or is renewing toward security consolidation should price [[Microsoft 365 E3]] instead — it bundles this plus [[Office 365 E3]] + [[Enterprise Mobility + Security E3]] + [[Microsoft Defender for Endpoint]] P1.
- **July 2026 packaging additions:** Windows E3 gained **Quick Machine Recovery (QMR)** for commercial and **post-quantum security APIs** in the July 2026 packaging wave — security-roadmap talking points for compliance-driven customers.
- **Per-device convergence:** the per-device Enterprise license now costs the same $7.63 as per-user E3 — per-user is almost always the better quote (5 installs per user, AVD/Cloud PC use rights, user-roaming entitlement). Per-device only fits shared fixed-function devices.
- Government pricing aligns with the commercial increase; the per-device jump exceeds 10%, so government takes it phased over multiple years — verify year-1 government figures at quote time.

## Step-up paths

- ⬆ [[Windows 11 Enterprise E5]] — adds [[Microsoft Defender for Endpoint]] Plan 2 (EDR)
- ⬆ [[Microsoft 365 E3]] — the consolidation play: Windows E3 + Office + EMS + MDE P1 in one SKU
- ⬇ Windows 11 Pro (OEM) — devices fall back to the factory Pro edition when the subscription lapses

## Compatible add-ons

- 🎫 [[Windows 11 Enterprise E5]] — effectively the E3→E5 step-up; quote the upgrade, not a stack

## Bundled in

- ✅ [[Microsoft 365 E3]] (full entitlement incl. MDOP, LTSC rights, Autopatch)
- ✅ [[Microsoft 365 E5]] / [[Microsoft 365 E7]] (via the E5 tier)
- ✅ [[Microsoft 365 F3]] (feature-restricted: no MDOP, no LTSC rights, no Autopatch)

## Includes (products)

- [[Windows 11 Enterprise]] — edition upgrade rights over OEM Pro, 5 instances per user

## Includes (key features)

- Enterprise-only security: AppLocker, Windows Defender Application Control, Credential Guard, Personal Data Encryption
- Windows Autopatch, Windows LTSC Enterprise rights, MDOP (App-V / UE-V)
- [[Azure Virtual Desktop]] and [[Windows 365]] access rights (Windows Hybrid Benefit eligibility)
- [[Quick Machine Recovery]] — boot-failure cloud remediation, managed via Intune (added July 2026)
- [[Post-quantum security APIs]] — quantum-resistant cryptography (ML-KEM / ML-DSA) via SymCrypt + CNG (added July 2026)

## Best for

- Roles: [[Developer]], [[Executive]]
- Org size: any — but only when the broader M365 stack is explicitly out of scope
- Customers on Google Workspace or on-prem productivity needing managed Windows endpoints

## External links

- [Compare Windows 11 editions for business](https://www.microsoft.com/en-us/windows/business/compare-windows-11)
- [Windows 11 Enterprise licensing overview](https://learn.microsoft.com/en-us/windows/whats-new/windows-licensing)
- [2026 M365 Packaging & Pricing Updates](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates)
