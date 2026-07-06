---
type: product
suite: M365
category: operating-system
pillars: [Office-365]
deployment-model: [cloud]
in-skus: [M365-E3, Windows-11-Enterprise-E3, Windows-11-Enterprise-E5]
aliases: [Windows Enterprise, Win11 Enterprise]
part-of:
  - "[[Microsoft 365]]"
included-in:
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Microsoft 365 F3]]"
  - "[[Windows 11 Enterprise E3]]"
  - "[[Windows 11 Enterprise E5]]"
related:
  - "[[Microsoft 365]]"
  - "[[Microsoft Intune]]"
  - "[[Microsoft Configuration Manager]]"
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Defender for Endpoint]]"
  - "[[Microsoft Purview Information Protection]]"
tags: [product, m365, windows, operating-system, endpoint]
url: https://learn.microsoft.com/en-us/windows/whats-new/windows-11-overview
---

# Windows 11 Enterprise

> **The top-tier Windows 11 edition with enterprise-grade security, management, and virtualization features.** Bundled into every M365 enterprise SKU from **E3** upward (and F3, A3, A5); also licensed standalone as **Windows 11 Enterprise E3 / E5**. The edition customers running [[Microsoft Intune]] + [[Microsoft Entra ID]] + [[Microsoft Defender for Endpoint]] need to light up zero-trust endpoint controls — BitLocker + pre-boot auth, AppLocker, Windows Defender Application Control, Credential Guard, Device Guard, Windows LAPS, and Windows Autopatch. VAR-critical because "is Windows included in our M365 deal?" is a frequent question — the answer for E3/E5 customers is **yes, at the Enterprise edition**, upgraded from the OEM-supplied Pro.

## What it is

Windows 11 Enterprise is the **edition of Windows 11 licensed to commercial customers for advanced security, management, and deployment controls**. Devices typically ship from OEMs with Windows 11 Pro; an Enterprise entitlement (via M365 E3/E5/F3 or a standalone Windows Enterprise subscription) activates the Enterprise-only features by changing the edition via a digital license. There is no separate Windows 11 Enterprise ISO for most customers — activation flips a Pro device to Enterprise.

### Editions in the Windows 11 Enterprise family

Microsoft Commercial Licensing offers two Windows 11 Enterprise per-user subscriptions — **E3** and **E5** — plus the LTSC per-device path. There is no separate "Windows 11 Enterprise E7" SKU; **[[Microsoft 365 E7]]** (Frontier, GA'd May 1, 2026) is an M365 superset over E5 that inherits the Windows 11 Enterprise **E5** entitlement from its E5 base.

- **Windows 11 Enterprise E3** — standard Enterprise feature set, per-user subscription, bundled in [[Microsoft 365 E3]] / [[Microsoft 365 F3|F3]] (and education M365 A3). **The F3 variant is feature-restricted** vs the standalone E3 — it does **not** include MDOP, Windows LTSC Enterprise rights, or Windows Autopatch. The OS-level features and most cloud capabilities are the same.
- **Windows 11 Enterprise E5** — E3 features **plus** [[Microsoft Defender for Endpoint]] Plan 2 entitlement; bundled in [[Microsoft 365 E5]] (and education M365 A5). Also inherited transitively by [[Microsoft 365 E7]].
- **Windows 11 Enterprise LTSC (Long-Term Servicing Channel)** — specialized edition for fixed-function devices (kiosks, medical equipment, ATMs) with 5 years of servicing for the standard Enterprise LTSC channel (IoT Enterprise LTSC has 10 years); licensed separately via volume licensing, not via M365 subscriptions. Not the customer's default desktop experience.

### Enterprise-only security features (not in Pro)

- **BitLocker with pre-boot authentication + network unlock** — Pro has BitLocker; Enterprise adds the advanced modes (BitLocker Network Unlock specifically requires Enterprise)
- **AppLocker** — fine-grained allow/deny app execution policies; Enterprise-only for full functionality
- **Windows Defender Application Control (WDAC)** — code-integrity policies; broader edition coverage but enforced at scale on Enterprise
- **Credential Guard + Device Guard** — virtualization-based protection for credentials and code-integrity policies; Enterprise-only
- **Personal Data Encryption** — user-profile encryption tied to Windows Hello; Enterprise-only
- **Quick Machine Recovery (QMR) + post-quantum security APIs** — added to the Windows Enterprise E3 commercial packaging in the July 2026 wave (rollout completing by August 1, 2026); QMR remotely remediates devices that fail to boot, post-quantum APIs expose quantum-resistant cryptography to applications
- **Microsoft Defender Application Guard (MDAG) for Edge** — virtualization-based browser isolation; *managed* deployment is Enterprise
- **User Experience Virtualization (UE-V)** — roaming user settings across machines; Enterprise-only

**Windows LAPS** (Local Administrator Password Solution that rotates local-admin passwords to Entra ID or AD) is *not* an Enterprise-only feature — Microsoft ships LAPS in all supported editions of Windows 10 / 11 / Server (including Pro and LTSC) since the April 11, 2023 update. The feature itself is free; backing up to Entra ID requires Entra ID Free or higher.

### Enterprise-only management + deployment features

- **[[Microsoft Intune]] + Windows Autopilot** — works with Pro too but Enterprise unlocks richer compliance policies, attack-surface-reduction rules, and tamper protection
- **Windows Autopatch** — managed update service; included with **standalone Windows Enterprise E3 / E5** and with **M365 E3 / E5** (and inherited via M365 E7). **Not included in M365 F3**'s Windows Enterprise E3 entitlement
- **Always On VPN** — the current enterprise remote-access path. Direct Access is in maintenance mode (no further investment); both Direct Access and Always On VPN are technically present in Pro and Enterprise, but Enterprise is where the management posture is built
- **Windows LTSC Enterprise rights** — included with standalone Windows Enterprise E3 / E5 and M365 E3 / E5; **not** in M365 F3
- **Microsoft Desktop Optimization Pack (MDOP)** — App-V, UE-V; included with standalone Windows Enterprise E3 / E5 and M365 E3 / E5; **not** in M365 F3
- **Cross-device cloud clipboard sync** — clipboard contents roam between Windows 11 endpoints signed in to the same Entra ID account
- **Windows Subsystem for Linux (WSL) enterprise policies** — controlled via Intune
- **Five Windows instances per licensed user** — one user can run Windows on a laptop, a Cloud PC, and a specialized device concurrently under one E3 / E5 license

### Cloud integrations

- **[[Windows 365]] Cloud PC** — Enterprise entitlement covers "use rights" for the local endpoint connecting to a Cloud PC; also drives **Windows Hybrid Benefit** eligibility on Windows 365 Enterprise (~16% per-user discount when the user already has a qualifying Windows 11 Enterprise license)
- **[[Microsoft Entra ID]] hybrid or cloud-only join** — Enterprise supports full cloud-join with SSO into M365 and [[Microsoft Intune]] co-management
- **[[Microsoft Defender for Endpoint]]** — E5 bundles Defender for Endpoint P2; E3 requires add-on licensing

## Pricing model

**Per-user subscription when delivered via M365 or standalone Windows Enterprise SKUs; no per-device licensing at this tier (per-user model).** Licensing is **not included** with the hardware — OEM Windows 11 Pro is the factory-installed edition, and Enterprise entitlement is added via subscription.

- **Bundled in M365** — Windows 11 Enterprise E3 is part of M365 E3 / F3 / A3; Windows 11 Enterprise E5 is part of M365 E5 / A5. Customers buying M365 at those tiers get the Windows edition-upgrade automatically.
- **Standalone** — [[Windows 11 Enterprise E3]] (**$7.63/user/month**) and [[Windows 11 Enterprise E5]] (**$12.81/user/month**) can be purchased without M365 for customers who don't need the broader M365 stack — both raised July 1, 2026 (from $6.63 / $11.81). The legacy per-device Enterprise license rose to $7.63 too, price-matched to per-user E3, and added basic resiliency features + Software Assurance to its packaging. See the license notes for channels and step-up math.
- **LTSC** — licensed via **Microsoft Volume Licensing** (MPSA / Enterprise Agreement), not subscription; per-device model; requires Software Assurance for upgrade rights.
- **Cloud PC ([[Windows 365]])** — not this note; separate Cloud PC SKUs cover hosted Windows 11 Enterprise VMs.

## Included in licenses

- 🎫 [[Microsoft 365 E3]]
- 🎫 [[Microsoft 365 E5]]
- 🎫 [[Microsoft 365 E7]]
- 🎫 [[Microsoft 365 F3]]

Also included in education M365 A3 / A5 (not in vault scope), and available as standalone subscriptions — see [[Windows 11 Enterprise E3]] and [[Windows 11 Enterprise E5]] license notes.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Windows 11 Enterprise** (this note) | Top-tier commercial edition with advanced security, management, virtualization | Windows 11 Pro | Pro is the OEM-factory edition on business laptops; Enterprise is the entitlement customers activate over Pro via M365 E3+ or standalone Windows Enterprise subscription. Pro has BitLocker and basic Intune enrollment; Enterprise adds WDAC, AppLocker, Credential Guard, Autopatch, LAPS, Personal Data Encryption, and more. |
| **Windows 11 Pro** | OEM commercial edition; ships on business hardware | Enterprise | See above. Pro is the baseline; Enterprise upgrades the same install to unlock the advanced features. A device can run Pro without any M365 subscription; Enterprise requires the subscription entitlement. |
| **Windows 11 Home** | Consumer edition | Pro / Enterprise | Home has no domain-join, no Intune MDM, no BitLocker. Not a legitimate commercial-endpoint option; business devices should ship with at least Pro. |
| **Windows 11 Enterprise LTSC** | Long-Term Servicing Channel; fixed-function devices | Standard Enterprise | LTSC lacks the Microsoft Store, Edge (has Edge LTSC), Cortana, most UWP apps; gets only security updates for 5 or 10 years. **Not a general-purpose desktop image.** Fits kiosks, medical equipment, POS terminals, SCADA workstations. Licensed per-device via volume licensing, not by M365 subscription. |
| **[[Windows 365]] Cloud PC** | Hosted Windows 11 Enterprise VM in Azure, streamed to a client | Windows 11 Enterprise on-premises | Same OS edition running as a Cloud PC in Azure; the Cloud PC is a distinct SKU with hosting + compute costs. Local Windows 11 Enterprise entitlement covers the *client* accessing the Cloud PC. Don't conflate. |
| **[[Azure Virtual Desktop]] (AVD)** | Azure-hosted multi-session Windows 11 Enterprise | Cloud PC / Enterprise | AVD runs Windows 11 Enterprise multi-session (a special Enterprise build supporting multiple concurrent users per VM); Cloud PC is single-user-per-VM. Both require the Enterprise entitlement on the accessing client. |
| **Windows Server** | Server OS | Windows 11 Enterprise | Different product line entirely. Windows Server licenses and pricing are separate; not part of M365 or this note. |

**Rule of thumb:** if the customer has M365 E3 or higher, Windows 11 Enterprise is already included — they just need to activate it over OEM Pro. If they don't have M365 and only need the Windows edition-upgrade, standalone Windows Enterprise E3/E5 is the narrower fit. If they need kiosks or fixed-function devices, LTSC (volume-licensed, separate).

## Where it surfaces

- **Settings → System → Activation** — shows edition (Pro vs Enterprise) and activation method (Entra ID subscription, MAK, KMS, digital license)
- **[[Microsoft Intune]] admin center** — compliance policies, configuration profiles, attack-surface reduction rules target Enterprise-edition controls
- **[[Microsoft Configuration Manager]]** (co-managed scenarios) — legacy on-prem management; co-management with Intune is the current path
- **Windows Autopilot** (via Intune) — out-of-box edition-upgrade to Enterprise on first Entra ID signin
- **Group Policy** — advanced policies (AppLocker, WDAC via CI policies) available only on Enterprise
- **[[Microsoft Entra ID]]** — hybrid or cloud-only device join drives Enterprise activation when the user's license entitles it
- **Windows Update for Business / Autopatch** — enterprise-managed update rings

## VAR positioning

- **"Is Windows included in our M365 deal?" — yes, from E3 up.** Customers buying M365 E3 or above get Windows 11 Enterprise **automatically**. The activation isn't always visible to end users (devices ship with OEM Pro and upgrade on Entra ID signin), so customers sometimes don't realize they have it. Flag it explicitly during M365 onboarding — it's a feature they've already paid for that they may not be using.
- **The Pro-to-Enterprise uplift is the customer's quick security win.** Devices running Windows 11 Pro can activate Enterprise features (WDAC, AppLocker, Credential Guard, LAPS) immediately once users sign in with Entra ID tied to an M365 E3+ subscription. Services engagement: review the customer's endpoint security baseline; light up the Enterprise-only features they haven't configured. Typical finding: BitLocker is on, nothing else is.
- **E3 vs E5 at the endpoint = [[Microsoft Defender for Endpoint]] Plan 2.** The primary incremental value moving from M365 E3 to E5 at the *device* layer is Defender for Endpoint P2 (EDR, advanced threat investigation, automated response). Windows 11 Enterprise itself doesn't change meaningfully between E3 and E5 editions — the edition-specific feature set is the same. Don't position "Windows 11 Enterprise E5" as meaningfully richer than E3 at the OS level; the real E5 uplift is Defender P2.
- **Autopatch is a sleeper value driver.** Customers on M365 E3/E5 have Windows Autopatch available — a Microsoft-managed update service that handles ring-based patch deployment, quality-update rollback, and compliance reporting. Many customers don't activate it and continue to run Intune-managed update rings manually. Autopatch adoption is a concrete services engagement: configure registration, define device groups, tune rings.
- **Standalone Windows Enterprise vs upgrading M365 tier.** Customers on O365 E3 (no Windows entitlement — Office 365 SKUs don't include Windows) considering Windows Enterprise have two paths: (a) add standalone **Windows 11 Enterprise E3** / **E5** subscriptions, or (b) upgrade to **M365 E3** / **E5** (which bundles Windows + EMS + Office). Path (b) is almost always more economical when the customer also needs the EMS/Entra ID P1+ stack; path (a) fits customers who are content with their current Office 365 setup and only need the Windows edition uplift. Run the math on the specific customer's seat count.
- **LTSC is a compliance / specialty play only.** Don't propose LTSC for mainstream business desktops — it lacks the Microsoft Store, modern Edge, most UWP apps, Copilot, and routine feature updates. Appropriate for ATMs, medical equipment, POS, SCADA, manufacturing-line PCs. If a customer asks about LTSC for general-use desktops, that's a misread — redirect to standard Enterprise.
- **Competitive landscape:**
    - **macOS Business** — Apple's commercial OS path; Jamf Pro for management. Mixed-device shops run Intune + Jamf side-by-side; Microsoft has been steadily improving Intune's macOS support but Jamf is still the Apple-native leader.
    - **Chrome OS (ChromeOS Flex + ChromeOS Enterprise)** — low-cost / thin-client alternative; wins in education and kiosk scenarios; weaker Windows-app compatibility
    - **Linux desktops (Ubuntu, RHEL Workstation, Fedora)** — niche in enterprise deployment; specific developer / engineering teams. Not a full Windows 11 Enterprise substitute at scale
    - **Windows on ARM** — not a competitor; same edition family running on Qualcomm/Snapdragon hardware. Enterprise edition works on ARM devices; app-compatibility (x64 emulation) is the main technical question.
- **Positioning vs those competitors:** Windows 11 Enterprise's differentiator is **Microsoft-tenant-native manageability** — Intune, Entra ID, Defender for Endpoint, Autopatch, Purview data-protection — all sharing the same admin surfaces and identities. For Microsoft-shop customers the integration is the decision. Mixed-fleet shops accept some operational cost of running Intune + Jamf side-by-side.

## Related

- [[Microsoft 365]] — parent product family; Windows 11 Enterprise is bundled into E3+ tiers
- [[Microsoft Intune]] — primary management surface for Enterprise-edition policies
- [[Microsoft Configuration Manager]] — legacy on-prem management; co-managed with Intune in transition scenarios
- [[Microsoft Entra ID]] — device identity, hybrid/cloud join, SSO for Enterprise activation
- [[Microsoft Defender for Endpoint]] — EDR layer; P2 bundled with Windows 11 Enterprise E5
- [[Microsoft Purview Information Protection]] — endpoint DLP and sensitivity-label enforcement on Windows 11 Enterprise

## External links

- [Windows 11 overview (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/whats-new/windows-11-overview)
- [Compare Windows 11 editions for business](https://www.microsoft.com/en-us/windows/business/compare-windows-11)
- [Windows 11 Enterprise licensing overview](https://learn.microsoft.com/en-us/windows/whats-new/windows-licensing)
- [Windows Autopatch documentation](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/)
