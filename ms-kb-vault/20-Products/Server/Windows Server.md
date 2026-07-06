---
type: product
suite: Server
category: server-os
status: ga
pillars: [Windows]
deployment-model: [on-prem, hybrid]
aliases: [Windows Server 2025, WS2025, Windows Server 2022, WS2022, Windows Server 2019, WS2019]
related:
  - "[[Active Directory]]"
  - "[[Microsoft Configuration Manager]]"
  - "[[Azure Hybrid Benefit]]"
  - "[[Azure Arc]]"
  - "[[Azure Local]]"
  - "[[Azure Migrate]]"
  - "[[Azure Virtual Machines]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Microsoft Defender for Endpoint]]"
  - "[[Azure Monitor]]"
  - "[[Windows 11 Enterprise]]"
tags: [product, server, on-prem, windows-server]
url: https://learn.microsoft.com/en-us/windows-server/
---

# Windows Server

> **Microsoft's flagship server operating system** — the on-prem foundation for [[Active Directory|AD DS]], file/print services, IIS, Hyper-V, Storage Spaces, Failover Clustering, and dozens of other server roles. Sold per-core in two editions (**Standard** and **Datacenter**), with **Datacenter: Azure Edition** for [[Azure Local]] and Azure VMs and **Annual Channel for Containers** for rapid-release container hosts. Windows Server 2025 is the current LTSC release (GA November 2024); 2022, 2019, 2016, and 2012/R2 remain widely deployed under various lifecycle states. License is perpetual with optional Software Assurance, or via Windows Server subscription (CSP / MCA), and User or Device CALs are required separately for any access. Hybrid posture is the dominant 2026 reality: Windows Server in a customer's datacenter, surfaced into Azure via [[Azure Arc]], with [[Azure Hybrid Benefit]] applied when those VMs run in [[Azure Virtual Machines|Azure]].

## What it is

Windows Server is the server-class member of the Windows OS family — same kernel and driver model as Windows 11, but with **server roles**, **Hyper-V hypervisor**, and **enterprise-class clustering and storage** that don't exist on the client OS. It runs on physical servers, in customer-managed VMs (Hyper-V, VMware, KVM), as the guest OS on Azure VMs, and on [[Azure Local]] hyperconverged clusters. Microsoft ships a major LTSC release roughly every three years, with **mainstream support for ~5 years** and **extended support for 5 years more** (paid ESU available beyond that for eligible customers).

### Editions

| Edition | Pricing posture | Best for | Notes |
|---|---|---|---|
| **Standard** | Lower per-core base | Small/medium deployments with up to ~8 virtual OSEs per host (license-stacking) | The default for physical or lightly-virtualized workloads. Each licensed core pair grants **2 virtual OSEs**. **2025 release also adds SMB over QUIC, GPU partitioning (standalone hosts), and hotpatching via paid [[Azure Arc]] subscription** — capabilities that were Datacenter: Azure Edition-only in 2022. |
| **Datacenter** | Higher per-core (~6× Standard) | Densely-virtualized hosts; **unlimited virtual OSEs** per licensed pair | Standard math wins under ~8 virtual OSEs per host; Datacenter wins above that. Includes **Storage Spaces Direct (HCI), Network Controller / SDN, Host Guardian Hyper-V Support (Shielded VMs hosting), and clustered GPU partitioning** — all unavailable on Standard regardless of release. |
| **Datacenter: Azure Edition** | Same as Datacenter | [[Azure Local]] and Azure VMs only | Adds **hotpatching included** (no Arc subscription billed), **Azure Extended Networking**, and the Azure-only activation paths. Only deployable on Azure or [[Azure Local]] — not on customer-supplied hardware. As of Windows Server 2025, hotpatching and SMB over QUIC are no longer Azure-Edition-only differentiators (both available on Standard / Datacenter 2025; hotpatching on those editions is paid via Arc). |
| **Annual Channel for Containers** | Subscription-only | Container hosts needing newer Windows base images | Annual feature releases with 18-month support windows; designed for containerized workloads. Smaller installed footprint, container-only mode. |

**Windows Server Essentials** — the small-business edition (≤25 users / ≤50 devices) — was retired after the 2022 release. The current Microsoft answer for that segment is [[Microsoft 365 Business Premium]] + [[Microsoft Intune]] + [[Microsoft Entra ID]], not a successor server SKU.

### Server roles

Windows Server's value is its **roles** — modular services installed on top of the OS. The major ones:

- **[[Active Directory|AD DS]]** — domain controller; Kerberos/NTLM authentication; Group Policy
- **AD CS / AD FS / AD LDS / AD RMS** — companion identity roles (PKI, federation, lightweight LDAP, rights management). AD FS is deprecated direction; AD RMS is effectively retired.
- **DNS / DHCP** — network infrastructure; AD-integrated DNS is typical
- **File Services + Storage** — SMB file shares, DFS Namespaces, DFS Replication, **Storage Spaces** (software-defined storage), **Storage Replica** (block-level replication), **Storage Spaces Direct (S2D)** for HCI
- **Print Services** — print server role; Universal Print is the cloud successor for endpoint printing
- **IIS (Web Server)** — Microsoft's web server; hosts ASP.NET, .NET Framework, WCF, and modern .NET via the ASP.NET Core Module
- **Hyper-V** — Type-1 hypervisor; the foundation under [[Azure Local]] and many on-prem virtualization estates
- **[[Remote Desktop Services]]** — session-based desktop / RemoteApp delivery; per-User ([[RDS User CAL]]) or per-Device ([[RDS Device CAL]]) RDS CALs required on top of the base CAL
- **Failover Clustering** — high-availability for SQL Server, Hyper-V, file shares, generic services
- **Network Policy and Access Services** — RADIUS / NPS, VPN; DirectAccess is deprecated
- **Windows Admin Center** — modern web-based admin pane; supersedes most legacy MMC snap-ins for new deployments

### Lifecycle and supported versions

| Release | GA | Mainstream end | Extended end | ESU available | Notes |
|---|---|---|---|---|---|
| **Windows Server 2025** | Nov 2024 | Nov 13, 2029 | Nov 14, 2034 | Through ~2037 | Current LTSC. dMSAs, hotpatching for Datacenter, SMB over QUIC. |
| **Windows Server 2022** | Aug 2021 | Oct 2026 | Oct 2031 | Through ~2034 | Most-deployed current release. |
| **Windows Server 2019** | Oct 2018 | Jan 2024 | Jan 2029 | Yes | In extended support; security updates only. |
| **Windows Server 2016** | Oct 2016 | Jan 2022 | Jan 2027 | Yes | In extended support. ESU eligibility narrows annually. |
| **Windows Server 2012 / R2** | Sep 2012 / Oct 2013 | Oct 2018 | Oct 2023 | Through Oct 2026 (free if running on Azure VMs) | Past extended support. **Free ESU when migrated to Azure VMs** — the strongest commercial migration lever for end-of-life Windows Server. |
| **Windows Server 2008 / R2** | retired | retired | Jan 2020 | Ended Jan 2024 | Effectively retired; any deployment is unsupported. |

ESU on-prem is paid annually and price-escalates each year (Year 1 baseline, Year 2 ~2×, Year 3 ~3×). Migration to Azure VMs grants free ESU and is the most economically attractive end-of-life path for most customers.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Windows Server** (this note) | Server OS — perpetual or subscription license, runs on customer hardware or VMs | [[Azure Virtual Machines]] | Azure VMs is the **hosting service**; Windows Server is the **guest OS** running inside those VMs (or on customer hardware). Customers buy both: Azure VMs from Microsoft Azure, Windows Server licenses through volume licensing or CSP. AHB lets the on-prem Windows Server license cover the Azure VM's OS. |
| **[[Azure Local]]** | Hyperconverged-infrastructure platform built on Windows Server Datacenter: Azure Edition | Windows Server | Azure Local is **the platform Microsoft sells for hybrid datacenters** (formerly Azure Stack HCI). It runs Windows Server Datacenter: Azure Edition under the covers and adds Microsoft-managed update orchestration, Azure-billed consumption, and Azure Arc-native management. Pick Azure Local for hybrid HCI; pick Windows Server for traditional server deployments on customer-supplied hardware. |
| **Hyper-V Server** (free standalone) | Free Hyper-V standalone product (no Windows Server license required) | Hyper-V role on Windows Server | **Effectively retired** after Hyper-V Server 2019. The free standalone path is gone; Hyper-V going forward is a **role on Windows Server**, included with Standard or Datacenter. |
| **Windows Server Essentials** | Small-business edition (≤25 users) | Windows Server Standard | **Retired after 2022 release.** Current Microsoft answer for that segment is M365 Business Premium + Intune + Entra ID, not a successor server SKU. |
| **Windows 11 / 10** | Client OS | Windows Server | Same kernel family but **different licensing** (per-device client OS, no server roles, no enterprise-class HA) and different lifecycle. Don't deploy Windows 11 as a server platform — server roles aren't supported, and it's not allowed under commercial server licensing. |
| **[[Windows 365]] / [[Azure Virtual Desktop]]** | Cloud-PC and virtual-desktop services | Windows Server | These deliver **client-OS desktops** to end users (Windows 11 multi-session for AVD, Windows 11 single-session for Windows 365). Windows Server hosts **server workloads**, not user desktops. Different SKUs, different conversations. RDS on Windows Server is the third path — session-based RemoteApps and desktops from a Windows Server host, with RDS CALs. |
| **[[Azure Arc]]-enabled servers** | Management projection of any Linux or Windows server into Azure | Windows Server | Arc is a **management overlay**, not a server OS. It projects existing Windows Server (or Linux) machines into Azure for Defender for Servers, Azure Monitor, Azure Policy, and Update Manager. The server still runs Windows Server; Arc adds management. |
| **Annual Channel for Containers** | Subscription-only container-host edition | Windows Server LTSC (Standard / Datacenter) | Annual Channel ships every year with an 18-month support window, optimized for **containerized workloads** that need newer Windows base images. LTSC is the **3-year-cycle, 10-year-supported** path. Don't run general server roles on Annual Channel; don't run high-velocity container hosts on LTSC. |

**Rule of thumb:** Windows Server is the **OS** running on **a server** — physical, on-prem VM, Azure VM, or Azure Local node. It's distinct from the hosting layer (Azure VMs, Azure Local), the management layer (Azure Arc), and the client OS family (Windows 11).

## Architecture and deployment

- **Installation modes** — **Server with Desktop Experience** (full GUI; familiar admin surface) and **Server Core** (headless; smaller attack surface, faster patching, smaller footprint). Microsoft pushes Server Core for production; Desktop Experience remains common where third-party tooling or admin habits require GUI. Annual Channel ships in a smaller container-only mode.
- **Domain join** — most server deployments are domain-joined to an [[Active Directory]] forest; standalone (workgroup) servers exist for DMZ / Internet-facing roles but are the exception.
- **Patching** — Windows Update, WSUS (legacy), [[Microsoft Configuration Manager]] (legacy), Azure Update Manager (current cloud path; works via [[Azure Arc]] for non-Azure servers), and **hotpatching** on Datacenter: Azure Edition (security updates without reboot).
- **Hybrid extension** — [[Azure Arc]] projects on-prem Windows Server into Azure for Policy, Defender for Servers, Azure Monitor, and Update Manager. Most 2026 enterprise hybrid management runs through Arc.

## Licensing and prerequisites

Windows Server uses Microsoft's **Core+CAL** licensing model — per-core OS license **and** User/Device CALs, both required. Distinct from [[SQL Server]]'s Server+CAL-vs-Per-Core choice (where the customer picks one of two mutually-exclusive modes at purchase); Windows Server has no such alternative.

- **Per-core licensing** with a 16-core minimum per server and 8-core minimum per processor. Both Standard and Datacenter follow this model.
- **Editions are not interchangeable post-purchase** — moving Standard to Datacenter is a separate purchase, or a Software Assurance step-up if SA is current.
- **CALs** — every user or device accessing a Windows Server deployment requires a Windows Server **CAL** (User CAL or Device CAL), purchased separately. RDS workloads also require **RDS CALs** on top of the base Windows Server CAL.
- **External Connector license** — alternative to CALs for high-volume external or anonymous user scenarios (customer-facing portals, public-facing AD FS). Per-server license covering all unauthenticated external users; uncommon in mid-market, real for enterprise customer-facing deployments.
- **Software Assurance** — optional; required to use [[Azure Hybrid Benefit]] and new-version upgrade rights between major releases. SA also unlocks the Datacenter step-up from Standard.
- **Windows Server subscription (CSP / MCA)** — newer cloud-style subscription path; per-core monthly billing through CSP or MCA. Lacks some perpetual-license entitlements (e.g., on-prem ownership) but qualifies for AHB while active.
- **License notes** — see [[Windows Server Standard]] and [[Windows Server Datacenter]] for SKU-specific pricing, edition selection logic, and CAL math. Per-edition licensing details live there.

## Where it surfaces

- **Server Manager** — the legacy GUI for installing roles and features and managing local + remote servers. Still the primary admin surface on Desktop Experience installs.
- **Windows Admin Center** — Microsoft's modern browser-based admin pane (free download); covers most server admin without MMC. Required for [[Azure Local]] cluster admin.
- **PowerShell** — `ServerManager`, `ActiveDirectory`, `Hyper-V`, `Storage`, `NetTCPIP`, `DnsServer`, `DhcpServer` modules. The production scripting and automation surface.
- **MMC snap-ins** — `dsa.msc` (AD Users + Computers), `dnsmgmt.msc`, `dhcpmgmt.msc`, `gpmc.msc`, `dssite.msc`, etc. Legacy but still the daily driver for many AD admins.
- **Group Policy / Intune** — domain-joined Windows Servers obey GPOs; Intune is the cloud equivalent for Arc-enrolled servers (limited GPO-equivalent coverage today).
- **[[Azure Arc]]** — projects any Windows Server (Azure VM, on-prem, multi-cloud) into the Azure portal for unified management.
- **[[Microsoft Defender for Cloud]] + Defender for Servers** — posture management plus MDE-for-servers threat detection across Azure, Arc, AWS, and GCP servers.
- **[[Azure Monitor]]** — performance counters, event logs, custom metrics via the Azure Monitor Agent (Arc-enrolled or Azure VM).
- **[[Microsoft Configuration Manager]]** — legacy on-prem management for OS deployment, patching, software distribution; co-managed with Intune in modern setups.

## Recommended companions

- **[[Azure Hybrid Benefit]]** — apply on-prem Windows Server licenses with active SA to Azure VMs running Windows Server. The single largest commercial lever on Windows-heavy Azure deployments. Quote on every migration deal.
- **[[Azure Arc]]** — unified management of on-prem and multi-cloud Windows Server estates from the Azure portal. The default 2026 hybrid-management plane.
- **[[Microsoft Defender for Cloud]] + Defender for Servers** — server-tier security; Plan 2 bundles [[Microsoft Defender for Endpoint|MDE]] for servers.
- **[[Azure Monitor]] + Log Analytics** — performance and log telemetry for on-prem, Arc, and Azure-hosted servers in one workspace.
- **[[Azure Migrate]]** — assessment and replication for on-prem Windows Server → Azure VM migrations; the standard tool for lift-and-shift modernization deals.
- **[[Active Directory]]** — Windows Server hosts the AD DS role; domain-joined Windows Server is the dominant deployment shape.
- **Windows Admin Center** — modern GUI admin; recommended on every new Windows Server build.
- **System Center suite** — SCOM (monitoring), SCVMM (virtualization management), DPM (backup), Configuration Manager (endpoint + server config). Legacy but still prevalent in enterprise datacenters.

## VAR positioning

- **Lifecycle pressure is the #1 conversation driver right now.** Windows Server 2012/R2 ESU on-prem is in its final paid year (ending Oct 2026); 2016 mainstream support ended Jan 2022 and ESU eligibility narrows annually. Customers running 2012/R2 face a forced decision: **migrate to Azure VMs (free ESU through Oct 2026)**, **upgrade to 2022/2025**, or **pay escalating ESU**. The Azure VM migration is the most commercially attractive — it pairs lifecycle relief with Hybrid Benefit savings and pulls customers into the Azure footprint. **Always raise lifecycle in any conversation with a customer running 2016 or older.**
- **AHB is the headline economic lever for Microsoft-shop Azure migrations.** Customers with Software Assurance on Windows Server (or active Windows Server subscriptions) can apply their licenses to Azure VMs via [[Azure Hybrid Benefit]], cutting the OS-license portion of the VM bill — often 40–50% of the compute meter. Stack with [[Azure Reservations]] for compounding savings (~80% combined on Windows VMs). Every Windows-heavy Azure quote should model AHB explicitly.
- **Edition selection is a real margin lever.** Datacenter costs ~6× Standard per core but unlocks unlimited VMs per licensed pair. Break-even is around 8 VMs per host: above that, Datacenter is cheaper per VM; below that, Standard wins. **Density-modeling is part of any quote** for densely-virtualized customers (typical Hyper-V hosts, [[Azure Local]] candidates). Reflexive Standard quotes cost customers money on consolidation projects.
- **CAL economics are invisible and frequently miscounted.** A 200-user customer running file/print + AD on Windows Server needs 200 User CALs (or 200 Device CALs) — plus RDS CALs if they use RemoteApp / RDSH. CALs aren't on the Azure bill; they're on the volume-licensing contract from years ago, often forgotten in TCO conversations. **Reconcile CAL counts during any new server-licensing review** — under-licensed CALs are a common audit finding.
- **Datacenter: Azure Edition is the [[Azure Local]] story.** Azure Edition includes hotpatching at no extra meter and adds Azure-native networking (Azure Extended Networking), but it only deploys to Azure or [[Azure Local]] hardware — not customer-supplied servers. Don't quote Azure Edition for customer-supplied datacenter hardware; that path doesn't exist.
- **Hotpatching at scale on customer hardware is now a Standard/Datacenter 2025 + [[Azure Arc]] subscription play.** As of Windows Server 2025, hotpatching is no longer Azure-Edition-only — Standard and Datacenter 2025 reach hotpatching via paid Arc subscription on customer-supplied hardware. SMB over QUIC is now in Standard 2025 too. Refresh any quote that pushed Datacenter or Datacenter: Azure Edition purely for hotpatching or QUIC — those features no longer require the upgrade.
- **Subscription edition is the modern path, but perpetual still dominates.** The Windows Server subscription via CSP / MCA is growing — particularly for customers who want OPEX billing or who don't carry SA — but most enterprise Windows Server licensing in 2026 is still perpetual + SA. Frame subscription as an option for customers who want to dodge upfront capex or who are running short-term workloads, not as a default replacement.
- **Hybrid management via Arc is now table stakes.** Customers running Windows Server outside Azure should still see those servers in the Azure portal — for Defender for Servers, Update Manager, Azure Policy, and Azure Monitor. Onboarding to [[Azure Arc]] is fast (one PowerShell command), the per-server cost is effectively free for management (Defender for Servers Plan 2 adds the threat-detection meter on top), and it unlocks the Microsoft security and management story uniformly across on-prem and cloud. **If a customer has on-prem Windows Server and isn't using Arc, that's a service engagement.**
- **Hyper-V is undermarketed.** Most Microsoft customers running VMware are not aware that Hyper-V is a free role in Windows Server they're already paying for. Broadcom's VMware acquisition has driven VMware-licensing conversations in nearly every mid-market and enterprise account; **Microsoft + Hyper-V + Windows Admin Center is a viable alternative** for customers re-evaluating VMware costs, particularly when paired with [[Azure Local]] for HCI and Azure VMs / [[Azure Migrate]] for cloud-leaning workloads. Don't position as a head-to-head VMware replacement (operationally distinct), but do raise it during VMware-budget reviews.
- **Don't quote Windows Server for general-purpose Linux workloads or modern web apps.** Windows Server economics and roles favor Microsoft-stack workloads (AD, IIS, .NET, SQL Server, Exchange, SharePoint, RDS). For greenfield Linux web apps or containerized workloads, Linux on Azure VMs / AKS / Container Apps is cheaper and more idiomatic. Windows Server is the answer when the customer has Windows-bound workloads — not the default for every server need.
- **Competitive landscape:**
  - **Linux distributions (RHEL, Ubuntu Server, SUSE, Rocky, AlmaLinux)** — Linux dominates in greenfield, web, and container infrastructure. Windows Server retains share in identity (AD), legacy LOB apps, file/print + Group Policy, and Microsoft-stack hosting (.NET, SQL Server). Don't argue Windows Server vs Linux on greenfield merits; the Microsoft win is "you already have Windows-bound workloads."
  - **VMware ESXi (Broadcom)** — competes with Hyper-V at the hypervisor layer. Post-acquisition VMware pricing has driven Hyper-V re-evaluation across the mid-market and enterprise. Hyper-V is operationally less polished but often acceptable, and it's already paid for in any Windows Server license.
  - **Nutanix AHV** — Nutanix-shop hypervisor; competes with Hyper-V where the customer has Nutanix HCI. [[Azure Local]] is the Microsoft alternative for HCI-shaped deployments.
  - **AWS Windows Server licensing on EC2** — license-included EC2 Windows VMs vs Azure VMs with AHB. Azure typically wins on Windows + SQL workloads with active SA; AWS wins where the customer has no SA or wants pure consumption. Lead with the AHB math.
- **Position vs Linux:** for net-new general-purpose servers, Linux is usually the right answer. For AD-bound infrastructure, Microsoft-stack hosting (IIS, .NET Framework, SQL Server, Exchange, SharePoint), Group Policy / domain-joined Windows endpoints, file/print services, or RDS, Windows Server is the answer. **Diagnose what the workload depends on before recommending the OS.**

## Related

- [[Active Directory]] — AD DS / CS / FS / LDS roles run on Windows Server domain controllers
- [[Microsoft Configuration Manager]] — endpoint and server configuration management; runs on Windows Server
- [[Azure Hybrid Benefit]] — apply on-prem Windows Server SA to Azure VMs; the largest commercial lever on Windows Azure deployments
- [[Azure Arc]] — project on-prem Windows Server into Azure for unified management
- [[Azure Local]] — hyperconverged infrastructure built on Windows Server Datacenter: Azure Edition
- [[Azure Migrate]] — on-prem Windows Server → Azure VM assessment and replication
- [[Azure Virtual Machines]] — Azure-hosted VMs running Windows Server as guest OS
- [[Microsoft Defender for Cloud]] — Defender for Servers Plan 1/2 covers Windows Server posture and threat detection
- [[Microsoft Defender for Endpoint]] — bundled into Defender for Servers Plan 2 for server threat detection
- [[Azure Monitor]] — metrics and logs from Windows Server (Azure VM, Arc-enrolled, or on-prem-via-AMA)
- [[Windows 11 Enterprise]] — companion client OS; domain-joined Windows 11 endpoints connect to Windows Server-hosted AD DS

## External links

- [Windows Server documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/)
- [Windows Server 2025 — what's new](https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-windows-server-2025)
- [Windows Server lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/windows-server)
- [Windows Server licensing data sheet](https://www.microsoft.com/en-us/windows-server/pricing)
- [Windows Server editions comparison](https://learn.microsoft.com/en-us/windows-server/get-started/editions-comparison-windows-server-2025)
- [Windows Admin Center](https://learn.microsoft.com/en-us/windows-server/manage/windows-admin-center/overview)
