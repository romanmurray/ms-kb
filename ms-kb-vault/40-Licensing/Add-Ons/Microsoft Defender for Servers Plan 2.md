---
type: license
suite: Security
sku-family: Defender for Cloud
price-usd: 15.00
billing: per-server-per-month
aliases: [Defender for Servers P2, Defender for Servers Plan 2, MDC Defender for Servers P2]
part-of:
  - "[[Microsoft Defender for Cloud]]"
includes-products:
  - "[[Microsoft Defender for Endpoint]]"
  - "[[Microsoft Defender Vulnerability Management]]"
tags: [license, addon, defender, servers, azure, multicloud]
url: https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-servers-overview
---

# Microsoft Defender for Servers Plan 2

> Full server-CWPP plan inside [[Microsoft Defender for Cloud]]. **EDR + agentless scanning + JIT + FIM + DNS alerts + premium [[Microsoft Defender Vulnerability Management|Defender Vulnerability Management]] + 500 MB free Log Analytics ingestion**, on the Azure meter, across Azure / AWS / GCP / Azure Arc on-premises. The default server-protection choice for any customer running an active SOC.

**Price:** ~$15.00 /server/month list (metered per-resource-hour, ~$0.0205/server/hour). Verify current rate on the [Defender for Cloud pricing page](https://azure.microsoft.com/pricing/details/defender-for-cloud/) at quote time.
**Billing model:** consumption, on the Azure meter, billed through whatever channel covers the subscription ([[Microsoft Customer Agreement|MCA-E]], CSP, legacy EA). Per-resource-hour proration — deallocated VMs don't bill.
**Trial:** 30-day free trial when first enabled on a subscription; can't be paused or extended.
**Cross-posted:** lives in `40-Licensing/Add-Ons/`; the parent product [[Microsoft Defender for Cloud]] is filed under Security with `suite: Azure`. See the [Folder-vs-suite convention] note for context.

**Prerequisites:**
- Azure subscription with **Defender for Cloud enabled**.
- For non-Azure servers: [[Azure Arc]] connected machines (AWS via the multicloud connector, GCP via the multicloud connector, on-prem via direct Arc onboarding).
- [Log Analytics workspace](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/log-analytics-overview) — required to consume the 500 MB free daily ingestion benefit and for FIM data.
- Owner / Contributor on the subscription to enable the plan.

**Channels:** Azure subscription (any path — MCA-E, CSP, EA, MCA Online).
**Cross-agreement notes:**
- **Not in Microsoft Product Terms (any agreement)** — Defender for Cloud sub-plans are billed on the Azure consumption meter under the Azure umbrella terms, not as VL/SL line items. The licensing entry point is the Azure subscription's billing channel.
- **MCA April 1 2026 Subscription consolidation does NOT apply** — Defender for Servers is not a subscription-license-equivalent of a perpetual Microsoft product, so the Apr 2026 AHB / Subscription Product Terms changes don't shift its shape.
**Deployment scope:** **subscription-level only for enable**. Unlike P1, P2 cannot be enabled at the resource level. It *can* be disabled at the resource level — and individual machines on a P2 subscription can be downgraded to P1 via Azure Policy or the Pricings API for cost control on lower-value workloads.

## VAR positioning

- **The "all-in server CWPP" pitch.** P2 is what most customers actually want when they say "Defender for Servers." It bundles the agent-based EDR (P1) with everything that distinguishes Microsoft's offering from a pure EDR — agentless vulnerability scanning, agentless malware scanning, agentless secrets scanning, FIM, JIT, DNS alerts, network map, OS-update assessment, and premium Defender Vulnerability Management features that are otherwise available only as a separate seat-licensed add-on. **For any customer with a SOC, security operations charter, or compliance requirements (PCI, HIPAA, FedRAMP), P2 is the default. P1 is the cost-control downgrade for noncritical machines.**
- **The 500 MB free ingestion benefit is real money.** P2 includes 500 MB/day of free Log Analytics ingestion for specific Defender data types (security events, FIM events, etc.) per machine. For a 200-VM estate that's ~30 GB/day of free SIEM/log ingestion — at typical Sentinel ingestion rates ~$2.50/GB, that's ~$2,250/month of avoided ingestion cost. **Always model this benefit when comparing P2 against pure-play EDR competitors** — Microsoft pricing looks higher on the surface but the ingestion offset narrows the gap.
- **Mixed-tier strategy: P2 subscription + P1 downgrade for low-risk VMs.** Customers with mixed estates (production-critical + dev/test + sandbox) can run P2 at the subscription level and use the Pricings API or Azure Policy assignment to downgrade specific tagged VMs to P1. Saves the $10/server/month delta on machines that don't need agentless scanning or JIT. Brief the customer's cloud-ops team — most don't know this is possible.
- **JIT, FIM, and agentless scanning are the drumbeat features.** When customers ask "why P2 over P1," lead with these three in this order: **(1) agentless vulnerability + malware + secrets scanning** (no agent footprint, no maintenance burden, scans even VMs that haven't been touched in months), **(2) just-in-time VM access** (closes inbound management ports by default, opens them on time-bound approval — material attack-surface reduction), **(3) file integrity monitoring** (compliance hard requirement for PCI-DSS, often misunderstood as "we'll just script it" — Microsoft's FIM is a real product, not a checkbox).
- **Premium Defender Vulnerability Management is in the Defender portal only.** The premium DVM features (security baselines assessment, browser extensions assessment, digital certificates assessment, network shares analysis, and the rest) live in the unified Defender portal at `security.microsoft.com`, not the Azure portal. Brief admins early — this is the most common "where did the feature go" support question for new P2 customers.
- **Don't double-license vs [[Microsoft Defender Vulnerability Management]] add-on.** That standalone DVM add-on (~$3/user/month) gives the same premium DVM features per-user. Customers on P2 already get the server-side equivalent for free — don't quote DVM separately for server coverage. DVM standalone still applies for workstation coverage if M365 E5 / E5 Security isn't already covering MDE Plan 2.
- **DNS alerts are rolled in for new subscriptions.** As of 2023-08-01, new Defender-for-DNS customers get DNS protection bundled in P2 instead of as a separate plan. Existing standalone Defender-for-DNS subscriptions can continue. This matters for renewal modeling — older customers may be carrying a separate Defender for DNS line that should be consolidated into P2.

## Step-down paths

- ⬇ [[Microsoft Defender for Servers Plan 1]] — for low-value VMs (sandbox, scratch dev/test) where agentless scanning and JIT aren't needed; downgrade per-resource via Azure Policy

## Compatible companions

- 🎫 [[Microsoft Defender XDR]] — destination for alerts/incidents
- 🎫 [[Microsoft Sentinel]] — SIEM for long-retention analytics; MDC alerts flow as Sentinel incidents
- 🎫 Other [[Microsoft Defender for Cloud]] sub-plans (Defender CSPM, Defender for Containers, Defender for SQL, Defender for Storage) — independently togglable

## Bundled in

- ❌ Not bundled in any M365 / O365 / E5 SKU. Always purchased on the Azure meter.
- ❌ Not a step-up from [[Microsoft 365 E5]] or [[Microsoft Defender Suite]] — those cover seat-licensed user [[Microsoft Defender for Endpoint]]; server protection is bought separately on Azure.

## Includes (products)

- [[Microsoft Defender for Endpoint]] (server scope)
- [[Microsoft Defender Vulnerability Management]] premium features (server scope; surfaced in the Defender portal)

## Includes (key features)

**Inherits everything in [[Microsoft Defender for Servers Plan 1|P1]] plus:**

- **Agentless vulnerability scanning** — snapshot-based scanning across Azure / AWS / GCP, no agent install
- **Agentless malware scanning** — no agent, no impact on running workloads
- **Agentless machine secrets scanning** — finds embedded secrets/credentials on VM disks
- **Just-in-time virtual machine access** — locked-down inbound ports with time-bound approvals (Azure + AWS)
- **File integrity monitoring** — registry/file change detection (Azure / AWS / GCP via Arc)
- **OS system updates assessment** — Azure Update Manager integration (Azure / AWS / GCP / on-prem with Arc)
- **Defender for DNS alerts** — rolled in for new subscriptions; suspicious DNS query detection
- **Threat detection (Azure network layer)** — Azure-only network-layer attack detection
- **Network map** — geographical view of network recommendations (Azure-only)
- **500 MB free daily Log Analytics ingestion** per machine for specific Defender data types
- **Premium Defender Vulnerability Management features** — security baselines, browser extensions assessment, digital certificates, network shares analysis (Defender portal only)

## Best for

- Customers running an active SOC with [[Microsoft Defender XDR]] as the SIEM/XDR pane-of-glass
- Compliance-driven estates (PCI-DSS, HIPAA, FedRAMP, ISO 27001) needing FIM and full vulnerability assessment
- Multicloud estates wanting one server-CWPP product across Azure / AWS / GCP / on-premises
- [[Microsoft Sentinel]] customers benefiting from the 500 MB free daily ingestion offset
- Mature security teams replacing third-party server-EDR (CrowdStrike Falcon, SentinelOne) with Microsoft-integrated tooling on Azure-majority infrastructure

## External links

- [Defender for Servers overview (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-servers-overview)
- [Select a Defender for Servers plan (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/defender-for-cloud/plan-defender-for-servers-select-plan)
- [Free data ingestion benefit (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/defender-for-cloud/data-ingestion-benefit)
- [Defender for Cloud pricing](https://azure.microsoft.com/pricing/details/defender-for-cloud/)
- [File integrity monitoring overview (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/defender-for-cloud/file-integrity-monitoring-overview)
- [Just-in-time VM access (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/defender-for-cloud/just-in-time-access-overview)
