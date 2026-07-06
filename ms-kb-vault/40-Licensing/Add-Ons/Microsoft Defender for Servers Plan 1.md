---
type: license
suite: Security
sku-family: Defender for Cloud
price-usd: 5.00
billing: per-server-per-month
aliases: [Defender for Servers P1, Defender for Servers Plan 1, MDC Defender for Servers P1]
part-of:
  - "[[Microsoft Defender for Cloud]]"
includes-products:
  - "[[Microsoft Defender for Endpoint]]"
step-up:
  - "[[Microsoft Defender for Servers Plan 2]]"
tags: [license, addon, defender, servers, azure, multicloud]
url: https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-servers-overview
---

# Microsoft Defender for Servers Plan 1

> Entry-level server-protection plan inside [[Microsoft Defender for Cloud]]. **EDR-first**: deploys [[Microsoft Defender for Endpoint]] on Windows and Linux servers across Azure, AWS, GCP, and Azure Arc-connected on-premises, with the same alerts/incidents flowing into [[Microsoft Defender XDR]]. Per-resource Azure-meter pricing — not a seat license, not bundled in any M365 SKU.

**Price:** ~$5.00 /server/month list (metered per-resource-hour, ~$0.0073/server/hour). Verify current rate on the [Defender for Cloud pricing page](https://azure.microsoft.com/pricing/details/defender-for-cloud/) at quote time — Microsoft adjusts these periodically.
**Billing model:** consumption, on the Azure meter, billed through whatever channel covers the subscription ([[Microsoft Customer Agreement|MCA-E]], CSP, legacy EA). No per-seat math, no minimum commitment.
**Trial:** 30-day free trial when first enabled on a subscription; can't be paused or extended.
**Cross-posted:** lives in `40-Licensing/Add-Ons/` (alongside [[Microsoft Defender for Office 365 Plan 1|MDO P1]] / P2 conventions); the parent product [[Microsoft Defender for Cloud]] is filed under Security with `suite: Azure`. See the [Folder-vs-suite convention] note for context.

**Prerequisites:**
- Azure subscription with **Defender for Cloud enabled** (Foundational CSPM is free and turns on with it).
- For non-Azure servers: [[Azure Arc]] connected machines (AWS via the multicloud connector, GCP via the multicloud connector, on-prem via direct Arc onboarding). Direct Defender-for-Endpoint-only onboarding works but Arc is recommended for full feature parity.
- Owner / Contributor on the subscription to enable the plan.

**Channels:** Azure subscription (any path — MCA-E, CSP, EA, MCA Online).
**Cross-agreement notes:**
- **Not in Microsoft Product Terms (any agreement)** — Defender for Cloud sub-plans are billed on the Azure consumption meter under the Azure umbrella terms, not as VL/SL line items. The licensing entry point is the Azure subscription's billing channel; the SKU itself doesn't appear in EAEASSCE / MPSA / OVOVS / EES Availability tables.
- **Per-resource enablement** is the differentiator vs Plan 2 (subscription-only enable, per-resource downgrade only).
**Deployment scope:** can be enabled at subscription level or — uniquely vs Plan 2 — at individual resource level. Useful for piloting on a tagged group of VMs before subscription-wide rollout.

## VAR positioning

- **The "EDR for servers, on the Azure meter" pitch.** P1 is the cheapest Microsoft-native way to put real EDR on Windows / Linux server estates without buying [[Microsoft Defender for Endpoint]] seat licenses. For an Azure-majority customer with 50–500 servers, P1 is materially cheaper than seat-licensed MDE Plan 1/Plan 2 because the Azure resource-hour meter prorates to actual VM uptime (deallocated VMs don't bill). For mostly-on-premises estates with always-on machines, model both — sometimes seat-licensed [[Microsoft Defender for Endpoint]] under [[Microsoft 365 E5]] / [[Microsoft Defender Suite]] is cheaper.
- **Step-up forcing function: file integrity monitoring + just-in-time + agentless scanning.** P1 lacks JIT, FIM, OS-update assessment, agentless malware/secrets scanning, and the network map. Customers asking for any of those need P2. Don't try to add them as separate SKUs — they don't exist standalone. The conversation is "P1 covers EDR; P2 covers the rest of the cloud-workload-protection story."
- **Don't double-license.** Customers already on [[Microsoft 365 E5]] or [[Microsoft Defender Suite]] for their user base often *also* enable Defender for Servers — that's correct: M365 E5's MDE coverage is per-user (workstations); P1 adds server coverage on the same Defender XDR pane. Different scope, not duplicate. Confusion goes the other way — customers think "we have MDE" and skip P1, leaving servers unprotected.
- **Resource-level enablement is a real lever.** P1 (unlike P2) can be turned on per-resource via Azure Policy or PowerShell script. Use this for piloting on tagged dev/test VMs, or for keeping production VMs on P2 while leaving sandbox/lab VMs on P1. Brief admins on this — most assume Defender plans are subscription-wide.
- **Multicloud reality check.** P1 covers AWS EC2 and GCP Compute via the Defender for Cloud multicloud connectors. EDR coverage is the same. Quote it confidently for AWS/GCP-heavy estates — you don't have to be Azure-majority to run P1. **But:** verify per-feature support on the [Defender for Servers support matrix](https://learn.microsoft.com/en-us/azure/defender-for-cloud/support-matrix-defender-for-servers) for the specific OS versions; some features are Azure-only and most of those are P2-only anyway.
- **Not the same as [[Microsoft Defender for Business Servers]] ($3/server/month).** That's an SMB SKU capped at 60 servers, requires [[Microsoft 365 Business Premium]] or [[Microsoft Defender for Business]] as prereq, no enterprise investigation surface. Defender for Servers P1 is the enterprise-tier server-protection plan with no cap, full Defender XDR integration, and multicloud support. Different SKUs, different audiences. Customers with >60 servers or any Linux estate should be on Defender for Servers, not the SMB add-on.

## Step-up paths

- ⬆ [[Microsoft Defender for Servers Plan 2]] — adds JIT, FIM, agentless scanning (vuln + malware + secrets), DNS alerts, network map, OS-update assessment, premium Defender Vulnerability Management, 500 MB free Log Analytics ingestion

## Compatible companions

- 🎫 [[Microsoft Defender XDR]] — destination for alerts/incidents (correlation across endpoint/identity/email/cloud)
- 🎫 [[Microsoft Sentinel]] — SIEM for long-retention analytics; MDC alerts flow as Sentinel incidents
- 🎫 Other [[Microsoft Defender for Cloud]] sub-plans (Defender CSPM, Defender for Containers, Defender for SQL, etc.) — independently togglable on the same subscription

## Bundled in

- ❌ Not bundled in any M365 / O365 / E5 SKU. Always purchased on the Azure meter.
- ❌ Not included in [[Microsoft 365 E5]] or [[Microsoft Defender Suite]] (those cover seat-licensed [[Microsoft Defender for Endpoint]] for users; server protection is separate).

## Includes (products)

- [[Microsoft Defender for Endpoint]] capabilities scoped to server OS (Windows Server 2012 R2+, Windows Server 2016/2019/2022/2025, Linux distros: RHEL, Ubuntu, SLES, Debian, CentOS, Oracle Linux, Amazon Linux 2, Rocky, Alma)

## Includes (key features)

- **Defender for Endpoint EDR** — auto-onboarded; full enterprise-grade endpoint detection and response
- **Integrated alerts and incidents** flow to Microsoft Defender XDR (companion product)
- **Software inventory discovery** (powered by Defender Vulnerability Management)
- **Vulnerability scanning (agent-based)** — via the MDE-deployed agent
- **Regulatory compliance assessment** — MCSB plus optional standards (PCI-DSS, ISO 27001, NIST, etc.) per cloud
- **Multicloud support** — Azure VMs, AWS EC2, GCP Compute, Azure Arc-connected on-premises

## Best for

- Azure-majority customers with 50+ Windows/Linux servers wanting native EDR without seat licensing
- AWS/GCP estates already integrated into Microsoft Defender XDR via the multicloud connector
- Customers piloting Defender for Cloud who want subscription-wide EDR coverage before adding posture (Defender CSPM) or workload-specific plans (Containers, SQL, Storage)
- Hybrid environments using [[Azure Arc]] to project on-premises and other-cloud machines into Defender for Cloud

## External links

- [Defender for Servers overview (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-servers-overview)
- [Select a Defender for Servers plan (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/defender-for-cloud/plan-defender-for-servers-select-plan)
- [Defender for Cloud pricing](https://azure.microsoft.com/pricing/details/defender-for-cloud/)
- [Cost calculator (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/defender-for-cloud/cost-calculator)
- [Support matrix for Defender for Servers](https://learn.microsoft.com/en-us/azure/defender-for-cloud/support-matrix-defender-for-servers)
