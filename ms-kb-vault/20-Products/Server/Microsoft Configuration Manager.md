---
type: product
suite: Security
category: endpoint-management
pillars: [EMS, Security]
deployment-model: [hybrid, on-prem]
aliases: [ConfigMgr, MECM, Microsoft Endpoint Configuration Manager, SCCM, System Center Configuration Manager, MCM]
part-of:
  - "[[Microsoft Security]]"
  - "[[Microsoft Intune|Intune Plan 1]]"
related:
  - "[[Microsoft Intune]]"
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Defender for Endpoint]]"
vendor: Microsoft
status: ga
tags: [product, security, endpoint-management, co-management, on-prem]
url: https://learn.microsoft.com/en-us/intune/configmgr/
---

# Microsoft Configuration Manager

> **Actively developed, strategically de-prioritized.** Current branch **2509** (December 2025). Starting with version **2609 (September 2026)**, Microsoft is moving ConfigMgr to an **annual release cadence** (down from semi-annual, previously tri-annual) — each release supported for 18 months. Microsoft's public framing is blunt: *"Microsoft Intune is the future of device management, and all new innovations will occur there."* ConfigMgr is not deprecated, not in end-of-support — but the investment narrative is **stability and security, not new features**. Co-management with [[Microsoft Intune]] is the default modernization path; ConfigMgr-only is a deliberate architectural choice for specific scenarios, not a migration target.

*Filed under Server alongside [[System Center]] — Configuration Manager was the sixth System Center component until 2020, and the on-prem endpoint-management surface lives next to the on-prem datacenter portfolio. `suite: Security` reflects licensing parentage (entitled via [[Microsoft Intune|Intune Plan 1]]) and the strategic product family.*

## What it is

The on-premises Microsoft endpoint-management platform for Windows (and some Linux/Mac) — a server-based product with Central Administration Sites, primary sites, management points, distribution points, and SMS/WMI agents on managed endpoints. It handles **OS deployment** (task sequences, bare-metal imaging, zero-touch provisioning), **software deployment** (packages, applications, MSIX), **patch management** (Windows Update for Business integration, third-party update catalogs), **configuration baselines** (drift detection and remediation), **hardware and software inventory**, **content distribution** (branch cache, peer cache, distribution-point hierarchies), and **endpoint protection integration** via [[Microsoft Defender for Endpoint]].

**Current state (2509):** GA, shipping, fully supported — but **releases 2503 and 2509 were explicitly "security and quality updates, no major new features"** under Microsoft's **Secure Future Initiative (SFI)**. **Version 2603 was scheduled for March 2026 but has slipped — not yet shipped as of April 27, 2026** (no `whats-new-in-version-2603` page on Microsoft Learn; release notes still list 2509 as the latest). 2603 is expected to be the same SFI-security pattern when it ships; **2609 (September 2026) becomes the first release on the new annual cadence**. Each version carries 18 months of support from its release date.

**Branding history (for older-doc translation):** SMS Server (1994) → System Center Configuration Manager / SCCM (2007) → Microsoft Endpoint Configuration Manager / MECM (2020) → **Microsoft Configuration Manager / MCM** (current; "System Center" prefix dropped). All four names still appear in customer tickets, vendor docs, and Microsoft articles — they refer to the same product line.

## Part of

- ⬆ Suite: [[Microsoft Security]] (strategic/licensing family — ConfigMgr ships as part of the Intune product family, not the M365 productivity suite)
- 🎫 Licensed via [[Microsoft Intune|Intune Plan 1]] entitlement: "most licenses that include Intune also grant ConfigMgr use rights" (Microsoft Learn). No separate ConfigMgr SKU for volume customers — wherever Intune Plan 1 is included, ConfigMgr is too.
- 🏢 Also available for non-M365 tenants via the **Microsoft Intune** standalone SKU, which includes ConfigMgr use rights for customers without EMS or M365 suites.

## Included in licenses

<!-- Populated by enrich.py from reverse links. Expected targets (via Intune Plan 1): Enterprise Mobility + Security E3, Enterprise Mobility + Security E5, Microsoft 365 Business Premium, Microsoft 365 F1, Microsoft 365 F3, Microsoft 365 E3, Microsoft 365 E5, Microsoft 365 E7, Microsoft Intune (standalone), Microsoft Intune Plan 1. NOT Microsoft 365 Business Basic, NOT Microsoft 365 Business Standard, NOT Microsoft 365 Apps for Business. -->

## Strategic positioning

ConfigMgr is **not** a migration target. The framing for customer conversations is:

**Default modernization path — co-management.** Incrementally shift workloads from ConfigMgr to [[Microsoft Intune]] while keeping ConfigMgr in place. Microsoft designed co-management specifically for this — individual workloads (compliance policies, resource access, endpoint protection, Windows Update policies, device configuration, Office Click-to-Run, client apps) can be flipped from ConfigMgr to Intune one at a time over months or years, with clients reporting to both. This is the durable answer for most enterprise Windows customers.

**When ConfigMgr-only is still the right answer:**
- **Legacy Win32 ISV applications with complex packaging** — line-of-business software that ships MSI installers with intricate dependencies, transforms, reboot suppression, or pre/post scripts. ConfigMgr's application model handles these; Intune's Win32 app model can, but with significantly more effort for the edge cases.
- **Heavy OS deployment / bare-metal imaging** — task sequences remain ConfigMgr's moat. Schools, hospitals, manufacturing floors, government agencies, and lab environments that re-image dozens of machines per week still run ConfigMgr OSD. Intune Autopilot is for OOBE provisioning of new devices from the vendor, not re-imaging.
- **Non-M365 tenants or air-gapped environments** — customers without Entra ID / M365 licensing, or government / defense environments that cannot reach cloud endpoints, need an on-premises tool. ConfigMgr is the only Microsoft answer.
- **Very large estates (>100k endpoints) with paid-for on-prem infrastructure** — the per-device cost economics favor keeping ConfigMgr for customers who have already amortized the hardware.
- **Bandwidth-constrained remote sites** — ConfigMgr's distribution-point hierarchy, peer cache, and pre-staged content beat the "every client downloads from Intune over the internet" model for rural sites with metered or slow links.

**When to move to Intune-only (decommission ConfigMgr):**
- Mostly-remote workforce with no re-imaging requirement (Autopilot + reset covers the new-device flow)
- Cross-platform estate (Intune manages Windows + macOS + iOS + Android in one console; ConfigMgr doesn't)
- Greenfield deployments with no Win32 legacy baggage
- Under ~5,000 endpoints where the ConfigMgr infrastructure footprint isn't amortizing

## Integrates with

- [[Microsoft Intune]] — **co-management**, the primary integration; workloads shift incrementally while clients report to both
- [[Microsoft Entra ID]] — device identity, Conditional Access, hybrid Entra join
- [[Microsoft Defender for Endpoint]] — ConfigMgr deploys the MDE sensor and collects health state
- Windows Autopilot — co-existence with ConfigMgr task sequences (OOBE via Autopilot, re-image via ConfigMgr)
- Windows Update for Business / Autopatch — modern patching model layered over ConfigMgr's traditional software-update capabilities
- WSUS — legacy update catalog integration (being deprecated by Microsoft; ConfigMgr is transitioning to cloud-based update delivery)

## Talking points (VAR lens)

- **"ConfigMgr is dying" is wrong and actively costs deals.** Enterprise Windows customers hear this from junior consultants and panic-plan a rip-and-replace Intune migration that takes 18 months and breaks line-of-business apps. The right message is **co-management**: ConfigMgr stays, workloads move to Intune incrementally, over a multi-year horizon. This keeps the customer solvent and the VAR engaged.
- **2509 "security-and-quality only" is a signal, not an obituary.** The SFI-patterned releases mean: don't plan net-new ConfigMgr-native capability buildouts (no big "let's invest in a ConfigMgr-based process" projects). But existing ConfigMgr deployments are on a **stable, supported, multi-year base** — co-management migration plans measured in years are the sane response, not panic.
- **Annual cadence starting 2609 is a planning win for customers, not a warning sign.** Down from semi-annual (2/yr historically) to **annual (1/yr from Sept 2026 onward)**, per Microsoft's announcement. Microsoft is explicitly saying "plan upgrades with confidence." For enterprise customers with change-control burdens, this is genuinely welcome — half as many upgrade cycles per year, 18 months of support per release.
- **Licensing is via Intune entitlement, not a separate SKU.** If the customer has EMS E3/E5, Business Premium, M365 F1/F3, M365 E3/E5, or M365 E7, they already have ConfigMgr use rights. Cost centers are **infrastructure ([[SQL Server]], [[Windows Server]] VMs, distribution points, storage) and operations**, not per-seat licensing. This is a common quoting surprise — new customers often assume there's a ConfigMgr SKU to buy.
- **OS deployment / bare-metal imaging is ConfigMgr's durable moat.** Build-lab customers — schools, healthcare, government, manufacturing, anywhere that wipes and re-images dozens of machines per week — have no Intune equivalent. Intune Autopilot is for new-device OOBE provisioning, not re-imaging. ConfigMgr task sequences remain the tool of choice.
- **Watch for "we're all Intune now" customer claims — often half-true.** Discovery question: *"What's still imaged via task sequence?"* If the answer is "our kiosk fleet" or "shared-use lab PCs" or "replacement laptops for our call-center floor," the customer is still on ConfigMgr for OSD even if day-to-day policy lives in Intune. That's healthy co-management, not a failed migration.
- **Microsoft's "Intune is the future" phrasing is deliberate and should shape the conversation.** Quote it directly to customers: *"Microsoft Intune is the future of device management, and all new innovations will occur there."* That's not a death-knell for ConfigMgr — it's Microsoft telling you where to invest new effort. Translate to VAR language: *"Stop building new on ConfigMgr; keep operating what you have; plan the multi-year co-management shift."*

## External links

- [Configuration Manager documentation](https://learn.microsoft.com/en-us/intune/configmgr/)
- [What's new in version 2509](https://learn.microsoft.com/en-us/intune/configmgr/core/plan-design/changes/whats-new-in-version-2509)
- [Announcing the annual release cadence for Microsoft Configuration Manager](https://techcommunity.microsoft.com/blog/configurationmanagerblog/announcing-the-annual-release-cadence-for-microsoft-configuration-manager/4464794)
- [Co-management overview](https://learn.microsoft.com/en-us/intune/configmgr/comanage/overview)
- [Configuration Manager licensing and branches](https://learn.microsoft.com/en-us/intune/configmgr/core/understand/learn-more-editions)
