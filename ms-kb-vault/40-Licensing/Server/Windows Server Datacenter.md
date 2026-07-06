---
type: license
suite: Server
sku-family: Windows Server
price-usd: 6771.00
billing: per-16-core-license
seat-cap: 16-core minimum per server, 8-core minimum per processor
aliases: [Windows Server 2025 Datacenter, Windows Server 2022 Datacenter, WS Datacenter, WS2025 Datacenter]
includes-products:
  - "[[Active Directory]]"
compatible-addons:
  - "[[Microsoft Defender for Business Servers]]"
  - "[[Azure Hybrid Benefit]]"
  - "[[RDS User CAL]]"
  - "[[RDS Device CAL]]"
step-up:
  - "[[Azure Local]]"
best-for-roles:
  - "[[IT Administrator]]"
tags: [license, server, on-prem, windows-server]
url: https://www.microsoft.com/en-us/windows-server/pricing
---

# Windows Server Datacenter

> The Windows Server edition for densely-virtualized hosts and hyperconverged infrastructure. Per-core licensing with a **16-core minimum**, **unlimited virtual OSEs** per licensed pair (vs Standard's 2), separate User or Device CALs required. Windows Server 2025 Datacenter MSRP: **$6,771 per 16-core license** (Open NL ERP reference) — ~5.76× the Standard price per core. Datacenter wins above ~8 VMs per host and is the only edition that includes Storage Spaces Direct, Network Controller / SDN, Shielded VMs hosting, and clustered GPU partitioning.

**Price:** $6,771 USD MSRP per 16-core license — Open NL ERP reference; actual pricing varies by program (EA, MCA-E, CSP, Open Value).
**Per-core math:** ~$423 list per core × 16-core minimum = $6,771 floor per server. Add 2-core packs above 16 cores.
**Subscription path:** Pay-as-you-go via [[Azure Arc]] — Datacenter pricing is materially higher than Standard's $33.58 / core / month; check the Azure pricing calculator for current rates and reservation tiers.
**CALs (separate purchase):** Windows Server User CAL **or** Device CAL — ~$45 list per CAL (one CAL per user **or** one CAL per device). External Connector license replaces CALs for high-volume external-user scenarios. Same CAL math as [[Windows Server Standard|Standard]] — Datacenter does not include CALs.
**Channels:** CSP/NCE, MPSA, EA (+EAS, SCE), MCA-E, OVOVS, Web Direct (PAYG via [[Azure Arc]] only). Per Product Terms April 2026 — sales-closed programs (OL, S/S+) carry only legacy / CAL-only line items for Windows Server, not 2025 perpetuals.
**Editions of Windows Server Datacenter in support:** 2025 (current LTSC, GA Nov 2024), 2022 (most-deployed; mainstream support until Oct 2026), 2019 (extended support, security-only), 2016 (extended support, ESU eligibility narrowing).
**Datacenter: Azure Edition** — a deployment-restricted variant of Datacenter that runs **only on Azure VMs or [[Azure Local]]**. Same MSRP; adds **hotpatching included** (no Arc subscription billed), Azure Extended Networking, and Azure-native activation. Not separately purchased on customer-supplied hardware — see [[Windows Server]] for the edition table.

## VAR positioning

- **Edition selection — when Datacenter wins.** Datacenter is the right edition above ~8 virtual OSEs per host. Each licensed core pair grants **unlimited virtual OSEs** vs [[Windows Server Standard|Standard]]'s 2 — Datacenter's flat per-core math beats Standard's stacking math at density. Customers running dense Hyper-V hosts, HCI clusters, Shielded VMs deployments, SDN environments, or clustered GPU workloads belong on Datacenter regardless of host count. Customers running ≤4 VMs per host belong on Standard; the messy middle (5–8 VMs) needs side-by-side modeling at quote time.
- **Datacenter is the only path to Storage Spaces Direct, Network Controller, Shielded VMs hosting, and clustered GPU partitioning.** None of these are reachable on Standard at any release. Customers asking about HCI on customer hardware, software-defined networking, or shielded-VM hosting are Datacenter quotes by definition. The 2025 release didn't shift any of these capabilities into Standard — they remain hard Datacenter differentiators.
- **[[Azure Hybrid Benefit]] math is dramatically better on Datacenter than Standard.** AHB applies 1:1 core-for-core, but Datacenter brings unlimited virtual OSEs per licensed pair to the Azure VM. For dense Azure fleets — multiple Windows VMs per Azure host equivalence — Datacenter + AHB is meaningfully cheaper per VM than Standard + AHB. VARs frequently default to Standard out of habit; **always model Datacenter + AHB for customers running >8 Windows VMs in Azure**. The break-even shifts further toward Datacenter once you stack [[Azure Reservations]] on top.
- **Datacenter: Azure Edition is not a separate purchase — it's a deployment variant.** Customer buys Datacenter; Microsoft serves Datacenter: Azure Edition automatically when the workload runs on Azure VMs or [[Azure Local]]. Azure Edition adds **included hotpatching** (no Arc subscription billed), Azure Extended Networking, and Azure-native activation paths. Don't quote "Azure Edition" as a separate SKU; it's a deployment outcome of Datacenter on Microsoft-operated infrastructure.
- **VMware replacement is the live conversation.** Post-Broadcom-acquisition VMware pricing has driven enterprise re-evaluations across the mid-market. Datacenter + Hyper-V + Storage Spaces Direct + Network Controller is Microsoft's closest answer to vSphere + vSAN + NSX. Operationally less polished than VMware, but materially cheaper once Software Assurance and existing Windows Server entitlements are factored in. Pair with [[Azure Local]] for the Microsoft-operated HCI story when the customer doesn't want to self-operate. **Don't position Datacenter as a feature-parity VMware replacement** — position it as a TCO-driven conversation in the wake of Broadcom pricing.
- **[[Azure Local]] is the architectural step-up from self-operated Datacenter HCI.** Datacenter on customer hardware = customer operates the cluster (deployment, patching orchestration, lifecycle). Azure Local = Microsoft operates the platform (Microsoft-managed update orchestration, Azure-billed consumption, Azure-Arc-native management) running Datacenter: Azure Edition under the covers. Same workloads, different operational model. For customers building net-new HCI capacity in 2026, **lead with Azure Local unless the customer has a strong reason to self-operate** — the operational savings typically dwarf the per-core delta.
- **Lifecycle pressure applies equally on both editions.** Windows Server 2012/R2 ESU on-prem ends Oct 2026; 2016 mainstream support ended Jan 2022; 2019 entered extended support Jan 2024. Datacenter customers running 2012/R2 face the same migrate-to-Azure / upgrade-to-2022-or-2025 / pay-escalating-ESU choice as Standard customers. The Azure-VM migration carries the strongest commercial leverage — free ESU through Oct 2026, plus AHB, plus Reservations.
- **CAL economics are the same trap as Standard.** Datacenter does **not** include Windows Server CALs — every user or device accessing the server still needs a User CAL or Device CAL purchased separately. RDS CALs stack on top for session-based desktop / RemoteApp delivery. Reconcile CAL counts during any new server-licensing review; under-licensed CALs are a common audit finding regardless of edition.
- **Subscription via [[Azure Arc]] for Datacenter is real but uncommon.** Per-core monthly billing through CSP / MCA / Azure exists for Datacenter, but the math rarely beats perpetual + SA on long-lived datacenter estates given Datacenter's higher per-core list. Best fit: short-term densely-virtualized workloads, OPEX-mandate customers, or customers without Software Assurance who need temporary Datacenter capacity. For permanent HCI, perpetual + SA is still the dominant pattern.
- **Don't quote Datacenter for low-density needs.** A 200-user file/print/AD shop running 1–4 VMs on a server has no business on Datacenter — the per-core delta vs Standard ($423 vs $73.50 list) doesn't pay back without the unlimited-OSE entitlement. Reflexive Datacenter quotes burn customer budget. Reserve Datacenter for customers who genuinely need >8 VMs per host or one of the Datacenter-only features.
- **Competitive landscape:**
  - **VMware vSphere + vSAN + NSX (Broadcom)** — the dominant enterprise HCI / SDN stack. Datacenter + Hyper-V + S2D + Network Controller is the Microsoft alternative; cheaper but operationally distinct. Lead with TCO and existing-Windows-entitlement leverage, not feature parity.
  - **Nutanix AHV / Nutanix Cloud Platform** — competes with both Datacenter HCI and [[Azure Local]] in HCI-shaped deployments. Microsoft answer is [[Azure Local]] (Microsoft-operated) or Datacenter + S2D (self-operated).
  - **AWS Outposts / VMware Cloud on AWS** — competes with [[Azure Local]] and on-prem Datacenter. Azure typically wins where customer has heavy Microsoft entitlement or active Software Assurance; AWS wins on net-new greenfield without Microsoft commitments.
  - **Linux + KVM / OpenStack / Proxmox** — open-source HCI alternatives. Generally lose to commercial stacks at enterprise scale on operational maturity, but credible for cost-driven mid-market builds. Datacenter wins when Windows-bound workloads dominate the fleet.

## Step-up paths

- ⬆ **Datacenter: Azure Edition deployment** — same SKU, deployed on Azure VMs or [[Azure Local]]; adds included hotpatching, Azure Extended Networking, and Azure-native activation. Not a separately-purchased license — a deployment outcome on Microsoft-operated infrastructure.
- ⬆ [[Azure Local]] — Microsoft-operated HCI-as-a-service running Datacenter: Azure Edition under the covers. The architectural step-up when the customer wants Microsoft to operate the platform (managed update orchestration, Azure-billed consumption, Arc-native management) rather than self-operate Datacenter clusters.

## Compatible add-ons

- 🎫 [[Microsoft Defender for Business Servers]] — SMB-tier endpoint protection for Windows / Linux servers ($3 / server / month). Hard cap of 60 server licenses per tenant; requires [[Microsoft 365 Business Premium]] or [[Microsoft Defender for Business]] standalone. Above 60 servers (typical for Datacenter customers), move to enterprise [[Microsoft Defender for Endpoint]] Plan 1 / Plan 2.
- 🎫 [[Azure Hybrid Benefit]] — apply on-prem Datacenter licenses with active Software Assurance (or active Windows Server subscription) to Azure VMs running Windows Server. AHB on Datacenter brings unlimited virtual OSE rights to the Azure VM, materially cheaper per VM than Standard + AHB at density.
- 🎫 [[RDS User CAL]] / [[RDS Device CAL]] — required *on top of* the base Windows Server CAL for any session-based [[Remote Desktop Services|Remote Desktop]] / RemoteApp delivery. Per-user or per-device, not interchangeable post-purchase.
- 🎫 External Connector license — alternative to CALs for high-volume external or anonymous-user scenarios (customer-facing portals, public-facing AD FS). Per-server license covering all unauthenticated external users.
- 🎫 Software Assurance — optional on perpetual licenses; enables AHB, new-version upgrade rights, and "Windows Server Management enabled by Azure Arc" benefits (Update Manager, Machine Config, Site Recovery configuration). Typically purchased alongside the perpetual license. (Concept note coming in Batch S8.)

## Includes (products)

- [[Active Directory]] — AD DS / AD CS / AD FS / AD LDS / AD RMS roles ship with the OS. Domain controllers run on Windows Server (Standard or Datacenter); Datacenter is over-spec for pure DC duty unless the host is also dense-virtualized.

## Includes (key features)

Everything in [[Windows Server Standard|Standard]], plus the Datacenter-only set:

- **Unlimited virtual OSEs per licensed core pair** — vs Standard's 2. The headline entitlement.
- **Storage Spaces Direct (S2D)** — HCI clustering; the foundation under Azure Local when self-operated on customer hardware.
- **Network Controller / Software-Defined Networking** — programmable virtual networks, micro-segmentation, network policy automation.
- **Host Guardian Hyper-V Support** — host-side requirements for hosting Shielded VMs (TPM-attested, encrypted-at-rest VMs that even fabric admins can't read).
- **Clustered GPU partitioning** *(2025)* — assign GPU slices across clustered hosts. Standard 2025 supports standalone-host GPU partitioning only.
- **All Standard 2025 features** — Hyper-V, Failover Clustering, file/storage services, IIS, DNS/DHCP, SMB over QUIC, hotpatching via Azure Arc subscription, Windows Subsystem for Linux, etc.
- **Datacenter: Azure Edition deployment** *(when run on Azure VMs or Azure Local)* — adds included hotpatching (no Arc subscription billed) and Azure Extended Networking.

## Best for

- Roles: [[IT Administrator]]
- Workload patterns: densely-virtualized Hyper-V hosts (>8 VMs per host), HCI clusters running Storage Spaces Direct, software-defined networking deployments, Shielded VMs hosting, clustered GPU workloads, VMware-conversion programs targeting customer-operated Hyper-V replacement, Azure VMs running multiple Windows OSEs per equivalent host (with [[Azure Hybrid Benefit]] applied).
- Customer profiles: enterprise datacenters with HCI mandates, post-Broadcom VMware-conversion shops evaluating Hyper-V + S2D, customers building net-new self-operated HCI capacity (push to [[Azure Local]] for Microsoft-operated alternative), shielded-workload regulated industries (finance, healthcare, government).

## External links

- [Windows Server pricing (Microsoft)](https://www.microsoft.com/en-us/windows-server/pricing)
- [Windows Server editions comparison (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/get-started/editions-comparison)
- [Windows Server 2025 — what's new (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-windows-server-2025)
- [Windows Server lifecycle (Microsoft Learn)](https://learn.microsoft.com/en-us/lifecycle/products/windows-server)
- [Storage Spaces Direct overview (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/storage/storage-spaces/storage-spaces-direct-overview)
- [Software Defined Networking on Windows Server (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/networking/sdn/software-defined-networking)
- [Azure Hybrid Benefit for Windows Server (Microsoft)](https://azure.microsoft.com/en-us/pricing/hybrid-benefit/)
