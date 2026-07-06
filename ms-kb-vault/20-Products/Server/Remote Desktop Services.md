---
type: product
suite: Server
category: session-virtualization
status: ga
pillars: [Windows]
deployment-model: [on-prem, hybrid, cloud]
aliases: [RDS, Microsoft Remote Desktop Services, Terminal Services, RDSH, Remote Desktop Session Host, Microsoft RDS]
related:
  - "[[Windows Server]]"
  - "[[Windows Server Standard]]"
  - "[[Windows Server Datacenter]]"
  - "[[RDS User CAL]]"
  - "[[RDS Device CAL]]"
  - "[[Active Directory]]"
  - "[[Azure Virtual Desktop]]"
  - "[[Windows 11 Enterprise]]"
  - "[[Microsoft Defender for Endpoint]]"
  - "[[Azure Hybrid Benefit]]"
tags: [product, server, on-prem, rds, session-virtualization]
url: https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/welcome-to-rds
---

# Remote Desktop Services

> **Microsoft's session-based desktop and RemoteApp delivery role on [[Windows Server]]** — the original "Terminal Services" stack, still GA on Windows Server 2025. Lets multiple users share a single Windows Server host running **server OS** and consume either full Windows-Server desktops or **published applications (RemoteApps)** through a Remote Desktop Protocol (RDP) client. Per-User or per-Device **RDS CALs are required on top of the base Windows Server CAL** for any non-administrative session — no exceptions. Microsoft's modern push for new desktop-virtualization deployments is [[Azure Virtual Desktop]] (multi-session client OS in Azure-managed PaaS) or [[Windows 365]] (single-session Cloud PC), but RDS continues to ship and continues to make sense for on-prem-bound, line-of-business app delivery on Microsoft's stack.

## What it is

Remote Desktop Services is a **role on Windows Server** (Standard or Datacenter), not a separate product SKU. It bundles half a dozen sub-roles that together deliver Windows-Server-hosted sessions and apps to remote users:

- **RD Session Host (RDSH)** — the worker role; runs the Windows Server OS and hosts user sessions and RemoteApp processes
- **RD Connection Broker** — load-balances incoming connections across an RDSH farm; tracks which user belongs to which session for reconnection
- **RD Web Access** — browser-launchable feed of published desktops and RemoteApps
- **RD Gateway** — RDP-over-HTTPS reverse proxy for external access without a VPN
- **RD Licensing** — issues per-user or per-device RDS CAL tokens to RDSH hosts; tracks CAL consumption against installed CAL packs
- **RD Virtualization Host (RDVH)** — VDI variant on Hyper-V (single-session client-OS pooled or personal VMs); much less common today than RDSH session-based deployments

A typical small-shop deployment is a **single RDSH server with the Connection Broker, Web Access, and Licensing roles co-located** — adequate for ~25–50 light users on a sized-for-the-role host. Enterprise deployments build **RDSH farms** behind a Connection Broker pair, fronted by RD Gateway servers in the DMZ for internet-side access.

### Session-based desktop vs RemoteApp

Two delivery shapes from the same RDSH host:

- **Session-based desktop** — user sees a full Windows Server desktop in their RDP window; everything runs on the server.
- **RemoteApp** — only the published app's window comes back over RDP; **the app appears as if it's running locally** (own taskbar entry, can mix with local apps). The server-side process is identical to session-based; the difference is purely client-side window rendering.

Most modern RDS deployments lean on **RemoteApp** for legacy line-of-business apps — Sage, AutoCAD-LT-on-server, ERP fat clients, internal-only WPF/WinForms apps — that customers want to deliver to thin clients, BYOD, or web browsers without a full-desktop session.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **RDS** (this note) | Server-OS session/RemoteApp delivery on [[Windows Server]] | [[Azure Virtual Desktop]] | RDS hosts run **Windows Server OS** sessions (server-OS multi-session). AVD hosts run **Windows 11 multi-session client OS** in Azure-managed PaaS. Different OS, different pricing, different management plane. |
| **[[Azure Virtual Desktop]] (AVD)** | Azure-managed multi-session client-OS desktop and app delivery | RDS | Microsoft's **cloud-native successor positioning** for new desktop-virtualization deployments. Runs Windows 11 multi-session, billed per Azure VM compute + storage; no RDS CALs required (covered by [[Microsoft 365 E3|M365 E3/E5/F3/A3]] or per-user external access on Azure). Provisioning, scaling, and management plane is Azure-PaaS — no on-prem brokers/gateways. |
| **[[Windows 365]]** | Single-session Windows 11 Cloud PC, per-user fixed-price subscription | RDS | One Windows 11 VM per user; consumer-grade simplicity, predictable per-user-per-month price; no admin of broker/gateway/licensing. Best for permanent assigned-PC scenarios; not the right tool for shared-session farms. |
| **VDI in general** | Virtual Desktop Infrastructure — the broad category of hosted desktops | RDS / AVD | Industry term covering the category; RDS, AVD, Citrix DaaS, VMware Horizon are all VDI implementations. **VDI** in 2026 conversation usually means **single-session pooled or personal VMs**, distinct from session-based RDSH multi-session. |
| **Citrix Virtual Apps and Desktops / VMware Horizon** | Third-party VDI / app-publishing platforms | RDS | Sit on top of Microsoft RDSH (or AVD, or Hyper-V) as enhanced session brokers with their own management consoles, profile management, optimization protocols (HDX, Blast). **Customer pays Citrix/Omnissa licensing on top of Microsoft RDS CALs**; the underlying Windows Server + RDS CALs are still required. |
| **Remote Desktop client (RDP)** | The client-side app (mstsc.exe / Microsoft Remote Desktop / Windows App) | RDS | The **client** that connects via RDP. Free, ships with Windows. Connects to RDS, AVD, Windows 365, or any single Windows machine with Remote Desktop enabled. Don't conflate the client app with the server-side service. |
| **Remote Desktop for admins (2 sessions)** | Free admin-only RDP into Windows Server | RDS | Every Windows Server allows **2 concurrent administrator RDP sessions for management** — no RDS CALs required. The moment you want a third session, or any non-admin user, RDS CALs are required. **Auditors check this.** |

**Rule of thumb:** RDS = server-OS sessions on Windows Server (with RDS CALs). AVD = Azure-managed client-OS sessions (CAL-free, M365-licensed). Windows 365 = per-user Cloud PC subscription. The three are **complementary**, not interchangeable.

## Architecture and deployment

- **Single-host deployment** — RDSH + Connection Broker + Web Access + Licensing on one server. Sizing rule of thumb: ~10–30 light office users per modern host (varies wildly with workload). The starter pattern.
- **RDSH farm** — multiple RDSH hosts behind a Connection Broker pair (HA), with profile redirection (FSLogix or User Profile Disks) to keep user state portable across hosts. Web Access + Gateway typically on separate DMZ-facing hosts.
- **External access** — **RD Gateway** publishes RDS through HTTPS (TCP/443 + UDP/3391), avoiding direct RDP exposure to the internet. The standard pattern; direct internet-exposed RDP is an immediate audit / insurance failure in 2026.
- **MFA on RDS** — historically a sore spot; modern path is **[[Microsoft Entra ID]] joined RDSH hosts + Conditional Access policies** via Windows Hello for Business / smart cards / RD Gateway with NPS + Azure MFA Extension. Plain-RDP password-only is no longer acceptable for any internet-facing deployment.
- **Profile management** — **FSLogix Profile Containers** ship at no extra cost with [[Microsoft 365 E3|M365 E3/E5/F3/A3]], Windows Server RDS CALs, [[Azure Virtual Desktop]], and [[Windows 365]] entitlements. Effectively the standard for any RDSH farm; legacy User Profile Disks are deprecated for new deployments.
- **Hosting on Azure VMs** — the RDS role runs unchanged on [[Azure Virtual Machines]] running Windows Server. Customers commonly lift RDS estates to Azure VMs to consolidate datacenter capacity while keeping the existing CAL investment. **[[Azure Hybrid Benefit]] applies to the underlying Windows Server license**; the RDS CALs themselves require active Software Assurance to be portable to Azure VMs (a frequent licensing gotcha).
- **Hosting on Azure with subscription RDS CALs (SAL via SPLA)** — hosting providers (CSPs, MSPs delivering hosted desktop services to multiple customers) license RDS through the **Service Provider License Agreement (SPLA)**, not perpetual CALs. SPLA RDS CALs are monthly-billed Subscriber Access Licenses (SALs). This is the only legal way to deliver shared RDSH desktops to **non-employee external users on a hosted/multi-tenant basis**.

## Licensing and prerequisites

RDS sits on top of Windows Server's Core+CAL model and **adds a second CAL layer**:

- **Base requirement:** [[Windows Server Standard]] or [[Windows Server Datacenter]] core licenses on every RDSH host, plus a **base Windows Server CAL** for every user or device that accesses the RDSH host.
- **RDS-specific CAL:** in addition to the base CAL, every non-administrative user or device that creates an RDS session needs an **[[RDS User CAL]]** **or** **[[RDS Device CAL]]**. The two flavors aren't interchangeable post-purchase.
- **CAL version must match or exceed the host OS** — RDS CAL 2019 cannot license a Windows Server 2025 RDSH; RDS CAL 2025 can license a 2019/2022/2025 RDSH. **Software Assurance** on RDS CALs grants automatic version-upgrade rights.
- **2-session admin exception** — every Windows Server allows 2 concurrent administrator RDP sessions for **management purposes only** without RDS CALs. Any non-admin session, or any third concurrent admin session, requires an RDS CAL.
- **Per-user vs per-device math** — **User CAL** when knowledge workers connect from multiple devices (most office scenarios). **Device CAL** when many users share fewer devices (shift-work, kiosks, frontline floors). User CALs are typically ~50% more expensive per seat than Device CALs at list — but Device CAL math wins fast in any 2+-shifts-per-device scenario.
- **External Connector** — alternative to per-user/device RDS CALs for high-volume external/anonymous-user RDS scenarios. Per-RDSH-server license. Real for customer-facing kiosk farms; uncommon in mid-market.
- **SPLA** — hosting providers delivering RDS as a hosted service to external customers license through SPLA (monthly per-SAL billing). Not for end-customer purchase.

## Where it surfaces

- **Server Manager → Remote Desktop Services** — installs and manages RDS roles
- **Remote Desktop Services Manager + Server Manager RDS dashboard** — operational console for sessions, RemoteApps, Collections
- **Set-RDLicenseConfiguration / `licmgr.exe`** — RDS Licensing PowerShell + GUI; tracks CAL consumption
- **FSLogix admin tools** — profile container management
- **RD Web Access portal** — browser endpoint at `/RDWeb`; published RemoteApp + desktop feed
- **Microsoft Remote Desktop client / Windows App** — the modern unified RDP client across Windows / macOS / iOS / Android / web; same client works against RDS, [[Azure Virtual Desktop|AVD]], and [[Windows 365]]
- **Group Policy** — RDS hardening templates (idle timeout, session reconnection, redirected drives/printers, encryption levels)
- **[[Microsoft Configuration Manager]] / [[Microsoft Intune]]** — endpoint management of the RDP client; less relevant to the RDSH server itself, which is typically domain-joined and managed via GPO + Update Manager

## Recommended companions

- **[[Windows Server Standard]] / [[Windows Server Datacenter]]** — the underlying server OS. RDSH hosts are typically Standard for small farms (under 8 VMs per Hyper-V host) and Datacenter for densely virtualized RDSH estates.
- **[[RDS User CAL]] / [[RDS Device CAL]]** — the additive RDS CAL on top of base Windows Server CAL.
- **FSLogix Profile Containers** — included with M365 E3/E5/F3/A3, RDS CALs, AVD, and Windows 365. The de facto profile manager for any RDS farm.
- **[[Microsoft Defender for Endpoint]] for Servers** — RDSH hosts are high-value attack targets (multi-user, internet-adjacent). Defender for Servers Plan 1 or Plan 2 is appropriate.
- **[[Azure Hybrid Benefit]]** — apply on-prem Windows Server SA to RDS-on-Azure-VM migrations; cuts the OS portion of the Azure VM bill 40–50%.
- **[[Active Directory]]** — RDSH hosts are typically domain-joined; Group Policy is the dominant configuration plane.

## VAR positioning

- **RDS is "still here, still supported, still selling" — but Microsoft's modern desktop-virtualization positioning is [[Azure Virtual Desktop|AVD]] and [[Windows 365]].** Microsoft has not announced an end-of-support timeline for RDS as a role; Windows Server 2025 ships RDS unchanged. **For customers asking "should we modernize off RDS," the honest answer in 2026 is "evaluate AVD or Windows 365 for any net-new desktop-virt project, but RDS remains a valid choice when on-prem-bound or cost-sensitive."** Don't sell RDS as a "future-forward" platform; sell it as the right tool for specific workloads.
- **RDS still wins for these workload patterns:** legacy line-of-business apps that **require Windows Server OS** (some won't install on Windows 11 multi-session); on-prem-bound deployments with no cloud connectivity (air-gapped, regulated, sovereignty-constrained); cost-sensitive deployments where customer already owns Windows Server CALs + RDS CALs and Azure compute meters would dominate TCO; per-app RemoteApp delivery to thin clients without cloud egress costs. **AVD wins for Windows-11-client-OS workloads, modern-CA-dependent identity, ephemeral / scale-out user populations, and customers without datacenter capacity.**
- **Per-User vs Per-Device CAL is a real margin and TCO lever.** User CAL ~50% more expensive per seat than Device CAL at list, but Device CAL wins for any 2+-shifts-per-device pattern (frontline manufacturing floor, retail POS, healthcare nurse stations, contact-center hot-desks). Reflexively quoting User CAL on a 3-shift call-center costs the customer materially. **Diagnose the device-to-user ratio before quoting** — cheapest CAL math is User-CAL × users when users >> devices, Device-CAL × devices when devices >> users / 2.
- **Don't quote RDS for Windows-11 desktop-virt without a hard reason.** Windows Server hosts deliver **Windows Server-OS** sessions — visually similar to Windows 11 but with **server-OS app compatibility, server-OS chrome, and server-OS quirks**. End users who expect Windows 11 (Microsoft Store apps, Cortana, modern UWP apps) won't get the experience they expect from RDSH. AVD's Windows 11 multi-session is the right tool when the customer wants a Windows-11 client-OS experience; RDS is the right tool when the customer specifically needs server-OS behavior or has no AVD entitlement.
- **CAL audit exposure is high.** RDS CALs are reported as a top finding in Microsoft licensing audits — under-licensed RDSH farms are the rule, not the exception. **Reconcile** RDSH user/device counts against installed CAL pack counts during any RDS-touching engagement. The 2-session admin exception is frequently abused (real users login as "admin" to avoid CAL consumption). Microsoft's `RD Licensing Diagnoser` exposes CAL state; auditors will pull it.
- **MFA + Conditional Access on RDS is now table stakes for any internet-facing deployment.** Cyber insurance carriers and most security frameworks (CIS, NIST 800-171, CMMC) explicitly require MFA on RDS endpoints in 2026. Plain-password RDP is a fast-track ransomware vector — RDP brute-force remains the single most common initial-access technique tracked by Microsoft Threat Intelligence. **Always quote RD Gateway + Conditional Access / MFA + a privileged account separation for any internet-facing RDS deployment**; RDS without MFA is a discoverable failure mode.
- **Hosting providers — SPLA, not perpetual.** MSPs / CSPs delivering hosted RDSH desktops to external customers must license through SPLA (monthly per-SAL Subscriber Access Licenses). Don't quote perpetual RDS CALs for hosting models — that's a license-violation pattern Microsoft has audited aggressively.
- **AHB applies to the OS, not the RDS CAL.** When migrating an RDS estate to Azure VMs, the underlying Windows Server license benefits from [[Azure Hybrid Benefit]]; **the RDS CALs themselves require active Software Assurance to be portable to Azure VMs**. Customers without SA on their RDS CALs may need to repurchase RDS SAL via SPLA when moving to Azure-hosted RDSH.
- **Competitive landscape:**
  - **[[Azure Virtual Desktop]]** — Microsoft's preferred-direction desktop-virt for new builds. Multi-session Windows 11, Azure-managed brokers, FSLogix included. CAL-free if customers have eligible M365/Windows entitlements. Wins on cloud-native, Windows 11 OS, ephemeral / scale-out workloads.
  - **[[Windows 365]]** — single-session per-user Cloud PC, fixed monthly price. Wins on simplicity (no broker / gateway / RDSH farm to manage) and assigned-PC patterns.
  - **Citrix Virtual Apps and Desktops (CVAD) / Citrix DaaS** — premium session broker on top of Microsoft RDSH or AVD. Customer pays Citrix licensing **plus** Microsoft RDS CALs. Wins on advanced features (HDX protocol, app layering, FlexCast personalization, broad device support); loses on cost vs vanilla RDS or AVD. Common in regulated enterprises with Citrix-shop history.
  - **VMware Horizon (Omnissa)** — competitor to Citrix in the same shape. Post-spin-off Omnissa pricing has driven re-evaluation across mid-market — many former Horizon shops reconsidering AVD or vanilla RDS.
  - **AWS Workspaces / AppStream 2.0** — cloud-VDI on AWS. Underlying OS is Windows Server (Workspaces was historically RDSH-based) or Windows 11. Loses to Microsoft on Microsoft-stack identity / Microsoft 365 integration; wins where customer is already AWS-anchored.
  - **Parallels RAS** — value-tier RDS broker on top of Microsoft RDSH; cheaper than Citrix / Horizon, more capable than vanilla RDS Connection Broker. A common SMB / mid-market alternative to Citrix.
- **Position vs AVD:** **default to AVD for net-new desktop-virt unless the customer has a specific RDS-keeps-it reason** (server-OS app compatibility, no cloud connectivity, deep CAL ownership, on-prem datacenter capacity surplus). RDS modernization stories are still real — quote them where the customer has a concrete reason, not as a default direction.

## Related

- [[Windows Server]] — the underlying OS; RDS is a role, not a separate product
- [[Windows Server Standard]] / [[Windows Server Datacenter]] — RDSH hosts run on either edition; the per-core licensing is the base cost layer
- [[RDS User CAL]] / [[RDS Device CAL]] — the additive CAL required for non-administrative RDS sessions
- [[Active Directory]] — RDSH hosts are typically domain-joined; Group Policy is the configuration plane
- [[Azure Virtual Desktop]] — Microsoft's modern multi-session client-OS desktop-virt service; preferred direction for new desktop-virt projects
- [[Windows 11 Enterprise]] — the client-OS family AVD multi-session is built on; not the same as RDS-on-Windows-Server
- [[Microsoft Defender for Endpoint]] — RDSH hosts are high-value targets; Defender for Servers Plan 1/2 covers them
- [[Azure Hybrid Benefit]] — applies to the underlying Windows Server license when moving RDS estates to Azure VMs

## External links

- [Remote Desktop Services overview (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/welcome-to-rds)
- [License Remote Desktop Services with Client Access Licenses (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/rds-client-access-license)
- [RD Gateway (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/rds-gateway-role)
- [FSLogix overview (Microsoft Learn)](https://learn.microsoft.com/en-us/fslogix/overview-what-is-fslogix)
- [Compare RDS, AVD, and Windows 365 (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/virtual-desktop/compare-remote-desktop-options)
- [Service Provider License Agreement (SPLA) program](https://www.microsoft.com/en-us/licensing/licensing-programs/spla-program)
