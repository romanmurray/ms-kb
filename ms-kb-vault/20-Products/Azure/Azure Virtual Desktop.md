---
type: product
suite: Azure
category: end-user-computing
status: ga
pillars: [Azure, Windows]
deployment-model: [cloud, hybrid]
in-skus: [Windows-11-Enterprise-E3]
aliases: [AVD, Microsoft AVD, Azure Virtual Desktop service, Windows Virtual Desktop, WVD]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Windows 365]]"
  - "[[Remote Desktop Services]]"
  - "[[Windows 11 Enterprise]]"
  - "[[RDS User CAL]]"
  - "[[RDS Device CAL]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 F3]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Azure Virtual Machines]]"
  - "[[Azure Storage]]"
  - "[[Azure Local]]"
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Intune]]"
  - "[[Microsoft Defender for Endpoint]]"
  - "[[Azure Hybrid Benefit]]"
  - "[[Azure Reservations]]"
  - "[[Azure Savings Plan for Compute]]"
tags: [product, azure, end-user-computing, vdi, desktop-virtualization, avd]
url: https://learn.microsoft.com/en-us/azure/virtual-desktop/overview
---

# Azure Virtual Desktop

> **Microsoft's Azure-managed multi-session virtual desktop and RemoteApp service.** Runs **Windows 11 Enterprise multi-session** (and Windows 10 multi-session, single-session Windows 11 / 10 Enterprise, and Windows Server 2016 / 2019 / 2022 / 2025) on customer-owned Azure VMs, with **Microsoft operating the broker, gateway, web access, diagnostics, and load-balancing layer as a PaaS** — no on-prem RD Connection Broker / RD Gateway / RD Web Access to manage. **The per-user access entitlement is included at no additional cost** with [[Microsoft 365 E3]] / E5 / F3 / Business Premium, [[Windows 11 Enterprise]] E3 / E5, and Windows VDA per-user — customers pay only for the underlying Azure compute, storage, and networking. Windows Server session hosts still require **RDS CALs with Software Assurance or RDS User Subscription Licenses**. Microsoft positions AVD as the **cloud-native successor to on-prem [[Remote Desktop Services]]** for organizations standardizing desktop virtualization in Azure; complementary to (not a replacement for) per-user fixed-config Cloud PCs delivered by [[Windows 365]].

## What it is

Azure Virtual Desktop is **a managed control plane for desktop and app virtualization on Azure** — Microsoft owns and operates the brokering, gateway, web/diagnostics, and load-balancing services; customers own and pay for the **session host VMs**, **Azure Files / Azure NetApp Files** (for FSLogix profile containers), **virtual networks**, **bandwidth**, and any companion services ([[Microsoft Intune]], [[Microsoft Defender for Endpoint]], etc.). The **AVD per-user access entitlement** that lets a user sign in to a session host is bundled with eligible Microsoft 365 / Windows / RDS licenses; it isn't a separately quoted SKU for internal users.

The service formerly shipped under the name **Windows Virtual Desktop (WVD)** — Microsoft renamed it Azure Virtual Desktop in June 2021. WVD references in older customer documentation point to the same service.

### What Microsoft operates vs what the customer operates

| Layer | Operated by |
|---|---|
| **Service control plane** — broker, gateway, web access, diagnostics, REST API, load balancer | **Microsoft** (PaaS, no separate charge) |
| **Session host VMs** — Azure VMs running Windows 11 multi-session, Windows 10 multi-session, single-session Windows 11/10 Enterprise, or Windows Server | **Customer** (Azure VM compute meter) |
| **Profile storage** — FSLogix Profile Containers | **Customer** ([[Azure Storage|Azure Files]] or Azure NetApp Files; FSLogix software itself is included) |
| **Virtual network + connectivity** | **Customer** (VNet, NSGs, Azure Firewall, ExpressRoute / VPN, RDP Shortpath UDP) |
| **Identity** — [[Microsoft Entra ID]] tenant + optional AD DS / Microsoft Entra Domain Services | **Customer** |
| **OS images, app installs, user data, group policies** | **Customer** |
| **Per-user access license** | **Customer** (covered by eligible M365/Windows/RDS license) |

This split is the defining characteristic. Compared to on-prem [[Remote Desktop Services]], AVD removes the RDSH brokering and gateway burden but leaves customers responsible for every component of the session host estate. Compared to [[Windows 365]], it gives the customer full Azure VM control (and full Azure VM cost responsibility) instead of a fixed per-user-per-month price.

### Session host options

| Host OS | Multi-session | Where it fits |
|---|---|---|
| **Windows 11 Enterprise multi-session** | Yes | The default for new AVD deployments — multiple users on one VM, client-OS UX, FSLogix profile separation, no RDS CAL required (M365/Windows entitlement covers it) |
| **Windows 11 Enterprise** (single) | No (1 user per VM) | Personal-desktop scenarios where each user needs their own VM with persistent state — operationally heavier than multi-session, lighter than [[Windows 365]] (no fixed-price model) |
| **Windows 10 Enterprise multi-session** | Yes | Legacy estates still on Windows 10 — supported through Windows 10 EOL (Oct 14, 2025 mainstream / paid ESU available) |
| **Windows 10 Enterprise** (single) | No | Same lifecycle constraints as Windows 10 multi-session |
| **Windows Server 2025 / 2022 / 2019 / 2016** | Yes (RDSH) | Server-OS RDSH workloads inside AVD's control plane — typically chosen for application compatibility (apps that require Server OS) or because the customer already owns RDS CALs with SA. **RDS CAL with Software Assurance or RDS User Subscription License required** — the M365/Windows entitlement does NOT cover server-OS hosts. |

**Windows 11 / 10 Enterprise multi-session is exclusive to AVD and Windows 365** — it doesn't run on physical hardware or in any other cloud's VDI service; it's a Microsoft-cloud-only OS variant.

### Application delivery patterns

- **Full session desktops** — users log in to a complete Windows 11 / 10 / Server desktop. The dominant pattern.
- **RemoteApp** — single applications stream as if they were local windows on the user's device, no full desktop. Lighter-weight alternative for line-of-business apps where a full desktop adds nothing.
- **Hybrid** — both desktops and RemoteApps published to the same user from the same host pool.

### Where AVD runs

- **Azure public cloud** — the default; published across 20 Azure regions (control-plane metadata regions; session hosts can deploy to any Azure region).
- **Azure for US Government / GCC, GCC High, DoD** — sovereign cloud variants for federal / regulated customers.
- **Azure operated by 21Vianet** — China-only sovereign cloud.
- **[[Azure Local]]** — AVD session hosts can run on-prem on Azure Local hardware with the AVD control plane in Azure. Niche but real fit for **data-residency**, **low-latency-to-LOB-systems**, or **regulated-sovereignty** scenarios where the desktops can't sit in Microsoft's datacenters. Session hosts on Azure Local can only join AD DS (not Entra-only) and require local activation.

## Pricing model

AVD itself is a **free control plane for internal users with eligible licenses** — Microsoft charges nothing for the brokering, gateway, web access, or diagnostics layers. The customer's bill is **Azure consumption** plus **per-user access fees only for external commercial purposes** (see below).

- **Internal users (employees, contractors, students):** **No AVD per-user fee.** The user must have an eligible license assigned (see "Licensing and prerequisites"). Customer pays only for the underlying Azure VM, storage, and networking consumption.
- **External users for external commercial purposes (SaaS app delivery to your customers):** **Per-user access pricing** billed through an enrolled Azure subscription. Two tiers — **Apps** (RemoteApp only) and **Desktops + apps** (any user accessing a full desktop). Charged once per user per billing month if they connect at least once; flat rate regardless of usage hours. Verify current rates at [Azure Virtual Desktop pricing](https://azure.microsoft.com/pricing/details/virtual-desktop/) — Microsoft adjusts these meters periodically. **Server-OS hosts are not eligible for per-user access pricing** — server-OS external users still require RDS CALs with SA or RDS USLs.
- **Azure VM compute** — standard Azure VM pricing for the session-host SKU family (D-series for general-purpose, E-series for memory-heavy, NV-series for GPU, B-series for burstable). **Reservations and Savings Plans apply** — multi-session pools running 24×7 are prime candidates for 1-year or 3-year [[Azure Reservations]] or [[Azure Savings Plan for Compute]].
- **Azure Hybrid Benefit** — applies to **Windows Server session hosts** (on-prem Windows Server license with active Software Assurance covers the server-OS layer in Azure). **Does not apply to Windows 11 / 10 Enterprise multi-session** — that variant has no on-prem equivalent and no on-prem license to "bring."
- **Storage** — [[Azure Storage|Azure Files]] (Premium tier for FSLogix profile containers, Standard tier for shares) or Azure NetApp Files (higher performance, higher cost; needed for very large profile estates or apps with heavy IO). FSLogix software itself is included; storage isn't.
- **Networking** — VNet, peering, optional [[Azure ExpressRoute|ExpressRoute]] / VPN for hybrid connectivity, optional Azure Firewall. Session hosts should not have public IPs; users connect through Microsoft's gateway service via TCP/443 (with optional UDP RDP Shortpath for performance).
- **Companion services** — [[Microsoft Intune]] (manage session hosts as Entra-joined or hybrid-joined Windows clients), [[Microsoft Defender for Endpoint]] for Servers (host security on multi-session and server-OS hosts), [[Microsoft Sentinel]] (security analytics), [[Microsoft Configuration Manager]] (legacy co-management for AD DS-joined hosts).

**The AVD bill is an Azure bill, not a desktop subscription bill.** This is the most common framing miscue at quote time — customers expect a per-user-per-month price like [[Windows 365]] and are surprised by an Azure consumption model with VM SKU choices, redundancy options, autoscale parameters, storage tiers, and reservations math.

## Licensing and prerequisites

**Per-user access for internal commercial purposes** is included with these licenses (any one is sufficient):

| Eligible license | Covers Windows client multi-session / single-session | Covers Windows Server hosts |
|---|---|---|
| [[Microsoft 365 E3]] | ✅ | ❌ |
| [[Microsoft 365 E5]] | ✅ | ❌ |
| Microsoft 365 A3 / A5 (education) | ✅ | ❌ |
| [[Microsoft 365 F3]] | ✅ | ❌ |
| [[Microsoft 365 Business Premium]] | ✅ | ❌ |
| Microsoft 365 Student Use Benefit | ✅ | ❌ |
| Windows 11 Enterprise E3 / E5 (standalone) | ✅ | ❌ |
| Windows Education A3 / A5 (standalone) | ✅ | ❌ |
| Windows VDA per user | ✅ | ❌ |
| [[RDS User CAL]] / [[RDS Device CAL]] **with active Software Assurance** | ❌ | ✅ |
| RDS User Subscription License (RDS USL) | ❌ | ✅ |

- **The eligible-license list does NOT include [[Microsoft 365 E1]], [[Office 365 E1]] / E3 / E5, [[Microsoft 365 Business Standard]], or [[Microsoft 365 Business Basic]]** — these are common over-quote mistakes. Office 365 SKUs and the lower Microsoft 365 Business tiers don't bundle the Windows entitlement that grants AVD access.
- **For Windows Server session hosts, the M365/Windows entitlement does NOT cover access** — RDS CALs with SA or RDS USLs are still required, exactly as on-prem [[Remote Desktop Services]]. **The two-CAL-layers gotcha applies to AVD on server OS** the same way it does on-prem.
- **For external commercial purposes** (SaaS app delivered to your customers, not employees / contractors), eligible licenses don't apply — enroll the Azure subscription in **per-user access pricing** instead.
- **Don't double-pay** — if you have entitled internal users on a subscription enrolled in per-user access pricing, Microsoft will charge those users the per-user fee even though they're already licensed. Best practice: route entitled internal users through a separate Azure subscription that is **not** enrolled in per-user access pricing.
- **FSLogix Profile Containers** is included with every eligible AVD license (and with [[Windows 365]] and on-prem RDS CALs with SA). The software is free; storage to host the profiles is the customer's Azure Files / Azure NetApp Files spend.
- **Identity prerequisites** — a [[Microsoft Entra ID]] tenant is required (it's the user-authentication path). Session hosts can be joined to **Entra ID only** (cloud-only), **AD DS** (with Entra Connect for hybrid identity), or **Microsoft Entra Domain Services**. Entra-only join is the simplest and most modern path for new deployments; hybrid join is required when users still need Kerberos auth to on-prem file servers / SQL Servers.
- **Azure subscription** — required (this is where the session host VMs and storage are billed). The Microsoft.DesktopVirtualization resource provider must be registered on that subscription.
- **Conditional Access + MFA** — table stakes in 2026 for cyber-insurance, CIS, NIST 800-171, CMMC. AVD natively supports Conditional Access policies on the AVD service principal — enforce MFA before allowing connections to the host pool.

## Where it surfaces

- **Azure portal — Azure Virtual Desktop blade** — the admin surface; create host pools, application groups, workspaces; assign users; configure session host scaling.
- **[Windows App](https://www.microsoft.com/store/apps/9N1F85V9T8BN)** — Microsoft's modern unified RDP client across Windows / macOS / iOS / Android / web. **Replaces the legacy Microsoft Remote Desktop client** (which is being retired through 2025–2026). Same client connects to AVD, [[Windows 365]], Microsoft Dev Box, and on-prem [[Remote Desktop Services]].
- **Web client** — `https://client.wvd.microsoft.com/arm/webclient/` (ARM) or `/webclient/index.html` (classic) — browser access without installing anything; common for kiosk and unmanaged-device scenarios. **End of support for public cloud as of March 27, 2026** — migrate browser-access users to Windows App. Azure Government and Azure operated by 21Vianet have no announced end-of-support date yet.
- **REST API + Azure CLI + Azure PowerShell** — automation surfaces for host pool / session host / scaling-plan management.
- **[[Microsoft Intune]] admin center** — Entra-joined session hosts appear as Windows devices for compliance, configuration profile, and (where applicable) Defender for Endpoint enrollment.
- **Azure Monitor / Azure Virtual Desktop Insights workbook** — the diagnostics and performance dashboards. Required for any production AVD estate.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure Virtual Desktop** (this note) | Azure-managed multi-session VDI / RemoteApp service | [[Windows 365]] | AVD is **multi-session** (many users per VM), **Azure-consumption-billed** (you choose the VM SKU and pay metered Azure), and **operationally rich** (host pools, scaling plans, image management, autoscale). [[Windows 365]] is **single-session-per-user** (1 Cloud PC per user), **fixed-price-per-user-per-month**, and **operationally simple** (Microsoft sizes the VM, you pick the SKU). |
| **[[Windows 365]]** | Single-session per-user fixed-price Cloud PC | AVD | One Windows 11 Enterprise VM per user, persistent state, fixed monthly fee that includes Microsoft Azure compute / storage / network. **Different cost model entirely** — AVD billed as Azure consumption, W365 billed as a per-user subscription. **Both are the right answer for different shapes of customer**; not interchangeable. |
| **[[Remote Desktop Services]]** | On-prem session-virtualization role on [[Windows Server]] | AVD | RDS hosts run **Windows Server OS** sessions on customer-managed broker / gateway / web / licensing infrastructure. AVD hosts run **Windows 11 multi-session client OS** in Azure-managed PaaS (or Server OS, with RDS CALs). Different OS, different management plane, different cost story. RDS still wins for **on-prem-bound**, **server-OS-app-compat**, **CAL-already-owned** scenarios. AVD is Microsoft's **cloud-native preferred direction** for new builds. |
| **[[Azure Virtual Machines]]** | Generic IaaS VMs | AVD session hosts | Azure VMs are the underlying compute that AVD session hosts run on, but a plain Azure VM with Windows 11 / Server is **not AVD** — it has no broker, no gateway, no FSLogix integration, no published-app concept. AVD adds the desktop-virtualization PaaS layer on top of those VMs. |
| **Microsoft Dev Box** | Per-developer Azure-hosted dev workstation, Intune-managed | AVD / W365 | Dev Box is a **developer-targeted single-session Azure VM** managed via Intune device pools, with Visual Studio dev images, hibernation, and dev-team self-service provisioning. **Closer to W365 in shape** than to AVD; aimed specifically at developer productivity. Different SKU, different admin surface. |
| **Citrix Virtual Apps and Desktops (CVAD) / Citrix DaaS** | Premium session broker on top of Microsoft RDSH or AVD | AVD | Citrix sits **on top** of AVD (or RDS) as an enhanced session broker with its own management console, profile management (Citrix Profile Management or FSLogix), HDX optimization protocol, app layering, and FlexCast personalization. **Customer pays Citrix licensing on top of Microsoft AVD per-user-eligible license + Azure VM consumption** — an additive cost, not an alternative. Wins in regulated enterprises with Citrix-shop history; loses on cost vs vanilla AVD. |
| **VMware Horizon (Omnissa Horizon)** | VMware's VDI platform | AVD | Same shape as Citrix — sits on top of vSphere or Azure as an enhanced session broker. **Post-Broadcom acquisition + Omnissa spin-off has driven re-evaluation** across mid-market; many former Horizon shops are reconsidering AVD or [[Windows 365]] purely on cost grounds in 2026. |
| **AWS WorkSpaces / WorkSpaces Web / AppStream 2.0 / EUC stack** | AWS's VDI / app streaming offerings | AVD | AWS competitor stack. WorkSpaces is single-user persistent, AppStream is application streaming. Customer's choice between AVD and WorkSpaces typically follows their existing Azure-vs-AWS investment — AVD wins for Microsoft-shop accounts; WorkSpaces wins for AWS-native shops. **Cross-cloud VDI standardization is rare.** |
| **Google Cloud Workstations** | Google's developer-focused cloud workstation service | AVD | Niche. Different target user (developers, not knowledge workers). Less common in customer evaluations. |
| **Cameyo / Apporto / Frame (Dizzion) / Workspot / Nutanix Frame** | Independent third-party DaaS providers | AVD | Various third-party options that often sit on top of AVD or Azure VMs. Most relevant when the customer wants **multi-cloud DaaS abstraction** or **specialized vertical app delivery**. Niche relative to AVD direct. |

**Rule of thumb:** AVD = **multi-session, Azure-consumption-billed, operationally rich** desktop / app virtualization on Azure. [[Windows 365]] = **single-session, fixed-monthly-price, operationally simple** Cloud PC. [[Remote Desktop Services]] = **on-prem, server-OS, CAL-licensed**. The three are **complementary**, not interchangeable — the right answer depends on the workload shape and operational model the customer wants.

## Recommended companions

- **[[Windows 365]]** — the per-user-fixed-price single-session sibling. Many customers run **AVD for shared multi-session workloads + W365 for personal-desktop workloads** in parallel. Don't reflexively pick one over the other; diagnose by workload shape.
- **[[Microsoft Intune]]** — manage session hosts as Entra-joined Windows endpoints; deploy configuration profiles, compliance policies, attack-surface-reduction rules, security baselines.
- **[[Microsoft Defender for Endpoint]] for Servers** — Plan 1 or Plan 2 covers the session host estate for EDR. Multi-session and server-OS hosts are high-value attack targets — Defender for Servers is appropriate.
- **[[Azure Storage|Azure Files]]** — Premium-tier file shares for FSLogix profile containers. Azure NetApp Files is the higher-performance alternative for very large profile estates.
- **[[Azure Reservations]] / [[Azure Savings Plan for Compute]]** — multi-session pools running 24×7 are prime reservation/savings-plan candidates. **The single largest cost-optimization lever for steady-state AVD estates.**
- **[[Azure Hybrid Benefit]]** — applies to Windows Server session hosts (with on-prem WS license + active SA). Does not apply to Windows 11 / 10 Enterprise multi-session.
- **[[Microsoft Configuration Manager]]** — legacy on-prem management; co-management with Intune is the current path for AD DS-joined session hosts.
- **[[Microsoft Entra ID]]** — required identity layer; Conditional Access + MFA on the AVD service principal is the standard hardening pattern.
- **[[Microsoft 365 E3]]** / E5 / F3 / [[Microsoft 365 Business Premium|Business Premium]] — the canonical user-licensing path; the AVD entitlement is bundled.
- **[[Azure Local]]** — on-prem AVD session-host hardware for data-residency, low-latency, or sovereignty scenarios where the desktops can't sit in Microsoft's datacenters.

## VAR positioning

- **AVD costs nothing up front for internal users — but the Azure bill is real.** The most-misread quote in the desktop-virt category. AVD's per-user access entitlement is **included** with eligible M365 / Windows / RDS licenses, so the "AVD license" line item is $0. The actual cost lands on the Azure consumption bill: VM compute (D-series for general-purpose multi-session, ~$0.20–$0.40/hour for typical SKUs), Azure Files Premium (FSLogix), egress / ExpressRoute, autoscale-vs-fixed-cost tradeoffs. **Always model AVD cost as an Azure bill, not a per-user license** — a 50-user multi-session pool can land anywhere from $1,500/month (heavy autoscale + small VMs) to $8,000+/month (always-on + big VMs + redundancy).
- **AVD vs [[Windows 365]] is the defining choice — diagnose by workload shape, not by preference.** **Multi-session pooled workloads** (call centers, contact centers, claims processors, shared task workers, contractors) are AVD-shaped. **Personal-desktop workloads** (knowledge workers, executives, developers, dedicated machines) are [[Windows 365]]-shaped. Many customers correctly run **both at the same time** — AVD for the shared workforce, W365 for the assigned-PC population. **The most common over-quote is reflexive AVD on a 30-person personal-desktop estate** that would be cheaper, simpler, and faster to deploy on W365 Enterprise. **Diagnose first.**
- **Windows 11 multi-session is a free-and-clear AVD-only OS variant — but Windows Server session hosts still pull RDS CALs.** A frequent landmine. **Multi-session Windows 11 on AVD is CAL-free under M365/Windows entitlements**; **Windows Server session hosts on AVD are NOT** — they require RDS CALs with active Software Assurance or RDS User Subscription Licenses, exactly as on-prem [[Remote Desktop Services]]. **The two-CAL-layers gotcha applies to AVD on Server OS the same way it does on-prem.** Audit-and-quote pattern: ask whether the customer needs Server-OS session hosts (legacy app compat, specific server-only software) or whether Windows 11 multi-session covers the workload. Default to multi-session client; escalate to Server only when there's a specific reason.
- **External commercial purposes (SaaS apps to your customers) is per-user access pricing, NOT eligible-license-driven.** A different licensing path entirely — Microsoft prohibits using internal-purpose licenses to serve external SaaS users. ISVs delivering Windows-app-based SaaS to their customers must enroll an Azure subscription in per-user access pricing (Apps tier or Desktops + apps tier). **External collaborators (contractors, vendors) doing internal work are licensed under the internal-purposes regime** — but **AVD does not support B2B guest accounts, B2C, or personal Microsoft accounts** for sign-in. The pattern is to create a member-style identity for the collaborator in your Entra tenant and assign it an internal-eligible license (M365 E3, etc.); a license assigned in the collaborator's home tenant does not confer AVD access in your tenant.
- **Reservations + autoscale are the cost-optimization story.** The two largest cost levers on a steady-state AVD estate. **[[Azure Reservations]] / [[Azure Savings Plan for Compute]]** on the baseline multi-session pool VMs (24×7 hosts) cut compute cost 30–40%. **Autoscale plans** spin session hosts up during business hours and down overnight / on weekends, cutting compute cost 50–70% for workloads with predictable usage patterns. Combine both — reserved VMs for the always-on baseline, autoscale-driven on-demand VMs for peak-hour surge — for the lowest steady-state cost. **A first-quote-without-Reservations on a multi-session production estate is a meaningful overcharge.**
- **Don't sell AVD as "RDS in the cloud."** Customers (and sellers) often pitch AVD as a lift-and-shift target for an existing on-prem RDS deployment. Mechanically possible — AVD does support Server-OS session hosts with RDS CALs, and on-prem RDS images can be migrated. But **the value proposition is different**: AVD removes the broker / gateway / web-access management burden, unlocks Windows 11 multi-session (better client-OS UX, FSLogix native), unlocks Azure-native scale-out and image management, and integrates with Intune / Defender / Entra Conditional Access. Selling AVD as just a different RDS host is a missed differentiation; pitch it as a **modernization** to Windows 11 multi-session with Azure-native management, not as a same-thing-different-place migration.
- **GCC / GCC High / DoD availability matters for federal customers.** AVD is published in **Azure for US Government** sovereign clouds — GCC, GCC High, DoD. Most commercial AVD features are available; some lag behind commercial parity (verify specific feature availability at quote time). For **Azure operated by 21Vianet (China)** AVD is also available but operationally distinct. **Sovereign-cloud AVD is a credible answer for FedRAMP / IL5 / CJIS workloads** that can't sit in commercial Azure.
- **[[Azure Local]] AVD is a niche-but-real fit for data-residency and low-latency scenarios.** Customers who genuinely can't put desktops in Microsoft's datacenters (data-sovereignty laws, latency-sensitive industrial / clinical workflows, regulated specialty workloads) can run AVD session hosts on-prem on Azure Local hardware with the AVD control plane in Azure. **Identity is constrained to AD DS** (no Entra-only join on Azure Local hosts), and the Azure Local hardware investment + ongoing cluster management is non-trivial — only worth it when public-cloud AVD genuinely doesn't meet a binding constraint.
- **Cyber-insurance + compliance pressure is driving net-new AVD interest.** Internet-facing on-prem RDS is increasingly difficult to insure; AVD's Microsoft-managed gateway + Conditional Access + MFA + zero open inbound ports is a **demonstrable security posture upgrade** that maps cleanly to CIS, NIST 800-171, CMMC, HIPAA, and PCI controls. This is a real services-engagement angle for customers running internet-exposed RDS Gateway in 2026.
- **Competitive landscape:**
  - **[[Windows 365]]** — Microsoft's per-user-fixed-price sibling. Not really competitive; complementary. See "AVD vs Windows 365" framing above.
  - **[[Remote Desktop Services]] on-prem** — the legacy alternative. Still GA, still supported, still actively sold for CAL-already-owned + on-prem-bound + server-OS-app-compat customers. AVD is the cloud-native direction; RDS isn't going away.
  - **Citrix Virtual Apps and Desktops / Citrix DaaS** — premium session broker on top of AVD or vanilla RDSH. Wins on advanced HDX protocol, app layering, FlexCast personalization, broad device support. Loses on cost (customer pays Citrix licensing **plus** Microsoft AVD-eligible license + Azure VM consumption). Common in regulated enterprises with Citrix-shop history.
  - **VMware Horizon (Omnissa)** — Citrix's mirror competitor; same shape (premium broker on top of vSphere or Azure VMs). **Post-spinoff cost pressure is driving net-new AVD evaluations** at former Horizon shops.
  - **AWS WorkSpaces / AppStream 2.0** — direct AWS competitor for VDI / app streaming. Customer's pick typically follows their cloud investment.
  - **Google Cloud Workstations** — niche; developer-focused.
  - **Cameyo / Apporto / Frame (Dizzion) / Workspot / Nutanix Frame** — third-party DaaS providers; some sit on top of AVD or Azure VMs. Niche but credible for vertical-specific scenarios.
- **Position vs competitors:** for Microsoft-shop customers with M365 E3+ / Windows Enterprise entitlements already in hand and an Azure tenant in production, **AVD is the strongest-economics multi-session VDI on the market** — the per-user license is free, the broker is free, and Azure VM consumption is the only billable line. Cross-platform Citrix / Horizon shops typically come around to AVD on cost; AWS WorkSpaces only wins in AWS-native accounts. **Don't undersell the "free per-user entitlement" story** — it's the differentiator that flips the business case.

## Related

- [[Windows 365]] — the per-user-fixed-price single-session Cloud PC sibling; complementary, not competitive
- [[Remote Desktop Services]] — on-prem session-virtualization predecessor; AVD is the Azure-native modernization path
- [[Windows 11 Enterprise]] — the client-OS family AVD multi-session is built on; the entitlement that grants AVD access on multi-session hosts
- [[RDS User CAL]] / [[RDS Device CAL]] — required for AVD on Windows Server session hosts; not required for client-OS hosts
- [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 F3]] / [[Microsoft 365 Business Premium]] — the canonical eligible licenses for AVD per-user access
- [[Azure Virtual Machines]] — the underlying compute layer for session hosts
- [[Azure Storage]] — Premium Azure Files for FSLogix Profile Containers
- [[Azure Local]] — on-prem AVD session hosts for data-residency / low-latency scenarios
- [[Microsoft Entra ID]] — required identity layer; Conditional Access enforces MFA on AVD connections
- [[Microsoft Intune]] — manages session hosts as Entra-joined Windows endpoints
- [[Microsoft Defender for Endpoint]] — EDR for the session-host estate (multi-session and Server OS)
- [[Azure Hybrid Benefit]] — applies to Windows Server session hosts; does not apply to Windows 11 multi-session
- [[Azure Reservations]] / [[Azure Savings Plan for Compute]] — primary cost-optimization levers for steady-state pools

## External links

- [Azure Virtual Desktop overview (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/virtual-desktop/overview)
- [Azure Virtual Desktop pricing](https://azure.microsoft.com/en-us/pricing/details/virtual-desktop/)
- [Azure Virtual Desktop prerequisites (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/virtual-desktop/prerequisites)
- [Licensing Azure Virtual Desktop (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/virtual-desktop/licensing)
- [Per-user access pricing for external users (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/virtual-desktop/remote-app-streaming/per-user-access-pricing)
- [Compare RDS, AVD, and Windows 365 (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/virtual-desktop/compare-remote-desktop-options)
- [Windows 11 Enterprise multi-session FAQ (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/virtual-desktop/windows-multisession-faq)
- [FSLogix Profile Container overview (Microsoft Learn)](https://learn.microsoft.com/en-us/fslogix/overview-what-is-fslogix)
- [Windows App (modern unified RDP client)](https://www.microsoft.com/store/apps/9N1F85V9T8BN)
- [Azure Virtual Desktop on Azure Local (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/virtual-desktop/azure-stack-hci-overview)
