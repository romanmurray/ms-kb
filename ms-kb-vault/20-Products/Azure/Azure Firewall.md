---
type: product
suite: Azure
category: networking
pillars: [Azure]
deployment-model: [cloud]
aliases: [AzFW, Azure Firewall Premium, Azure Firewall Standard, Azure Firewall Basic]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure Virtual Network]]"
  - "[[Azure Front Door]]"
  - "[[Azure DNS]]"
  - "[[Azure Monitor]]"
  - "[[Microsoft Defender for Cloud]]"
tags: [product, azure, networking, security]
url: https://learn.microsoft.com/en-us/azure/firewall/
---

# Azure Firewall

> **Azure-native managed stateful network firewall deployed inside a hub [[Azure Virtual Network|VNet]].** Three tiers — **Basic** (SMB / branch), **Standard** (enterprise baseline — FQDN filtering, threat intel), **Premium** (TLS inspection, IDPS, URL filtering, web categories). Paired with Firewall Policy for hierarchical rule management across subscriptions. The canonical north-south filtering appliance for hub-and-spoke topologies. Primary alternative: **third-party NVAs** (Palo Alto VM-Series, Fortinet FortiGate, Check Point CloudGuard) from Azure Marketplace — chosen when customers standardize on an existing on-prem firewall vendor. Competes with: AWS Network Firewall, GCP Cloud NGFW.

## What it is

Azure Firewall is a stateful, fully-managed, highly-available (3-zone by default) firewall appliance that Microsoft deploys and patches. The customer provisions a Firewall resource into a named `AzureFirewallSubnet`, writes rules via Firewall Policy, and routes traffic through it using UDRs. No VMs to size, no patching, no HA design — the customer sees a policy engine and a pair of IP addresses.

### Tiers

- **Basic** (GA 2023) — small-office / SMB tier. Throughput capped ~250 Mbps; rules limited; no IDPS, no TLS inspection. Priced to compete with basic firewall NVAs in branch scenarios.
- **Standard** — enterprise baseline. L3/L4 filtering, FQDN-based application rules, threat intelligence feed, SNAT, DNAT, ~30 Gbps autoscale.
- **Premium** — adds **IDPS (signature-based intrusion detection/prevention)**, **TLS inspection** (decrypt → inspect → re-encrypt with a customer-issued CA cert), **URL filtering** (L7 URL-path match), **web categories** (pre-built category taxonomy — social, gambling, adult, etc.). Required for regulated industries or any customer with "we must inspect egress TLS" as a control requirement.

### Firewall Policy

Rules live in **Firewall Policy** resources — not on the Firewall itself. A policy can attach to multiple firewalls, and policies can inherit (child policy adds to parent policy's rules). This is the mechanism for hierarchical rule management: parent policy at the tenant root, regional policies inheriting, workload-specific policies inheriting further. Alternative model is classic rule collections directly on the firewall (legacy — don't use for new deployments).

### Firewall Manager (the umbrella)

**Azure Firewall Manager** is a management plane for centralized firewall policy across many VNets, Virtual WAN hubs, and DDoS Protection Plans. For single-firewall deployments it adds little; for multi-hub or Virtual WAN topologies it's the correct management surface.

### Integration with Virtual WAN

Azure Firewall integrates natively with **Virtual WAN** as the secured-hub firewall. For customers using Virtual WAN, the secured-hub deployment is the simplest topology — Microsoft handles the routing plumbing, customer writes policy.

### What Azure Firewall does well

- **FQDN-based application rules** — allow traffic to `*.microsoft.com` without maintaining IP lists. Fundamental requirement for egress filtering to SaaS and PaaS.
- **Threat intelligence** — Microsoft-managed feed of known-malicious IPs and FQDNs, either alert-only or block mode.
- **Centralized logging** — all rule-match events go to [[Azure Monitor]] Log Analytics in a standard schema; integrates with Microsoft Sentinel.
- **Structured workbook views** — Microsoft publishes workbooks for firewall traffic analysis, top blocked categories, threat-intel hit rates.
- **Zero-ops HA** — three-zone deployment by default; no active/passive pair to configure; autoscale handles throughput.

### Integrations (status-tagged)

- **[[Azure Monitor]] Log Analytics** — rule match logs, application-rule logs, network-rule logs, threat intel logs, IDPS logs. *GA today.*
- **Microsoft Sentinel** — built-in data connector + analytic rules. *GA today.*
- **[[Microsoft Defender for Cloud]]** — posture signals (firewall presence, logging configuration). *GA today.*
- **[[Azure DNS]] custom DNS** — custom DNS settings on the firewall to resolve FQDN rules through private DNS. *GA today.*
- **Virtual WAN secured hub** — Firewall deployed as part of a Virtual WAN hub. *GA today.*

## Pricing model

**Per-deployment-hour + per-GB-processed**, with tier-dependent unit rates.

### What meters

- **Deployment hour** — the firewall bills 24×7 once deployed, regardless of traffic. Approximate rates: Basic ~$0.395/hr (~$290/month), Standard ~$1.25/hr (~$910/month), Premium ~$1.75/hr (~$1,280/month). **Verify current rates at quote time — these drift.**
- **Data processed** — per GB processed through the firewall (both directions). Approximately Basic $0.065/GB, Standard $0.016/GB, Premium $0.016/GB. Verify current rates.
- **Public IP addresses** — each attached public IP bills separately at standard-SKU IP rates.

### Commercial levers

- **Consolidate on one firewall per hub** — the deployment-hour meter is the dominant cost for most customers. Hub-and-spoke topology where all spokes route through one hub firewall is materially cheaper than per-spoke firewalls.
- **Basic tier for small branches** — if the customer has many branch sites each needing a firewall but none needing IDPS or TLS inspection, Basic tier can be ~3× cheaper than Standard. Check throughput and rule limits against actual requirements.
- **Premium only where IDPS or TLS inspection is required** — Premium tier runs ~40% more than Standard on deployment hour. Don't default every customer to Premium; tier by actual control requirement.
- **No Reservations, no Savings Plan** — Azure Firewall is neither reservable nor covered by [[Azure Savings Plan for Compute]]. PAYG hourly only; no discount levers on Firewall itself. The cost optimization lever is right-tiering and consolidation, not commitment.
- **NVA TCO comparison** — third-party NVAs require two VMs (active/passive or active/active), load balancer, VM licenses, VM Reservations, OS patching ops. Azure Firewall eliminates most of that ops cost; NVA wins on advanced features or standardization, loses on ops simplicity.

### Sizing estimates

A single Standard-tier Azure Firewall in a hub VNet with modest traffic (~100 GB/month processed) runs ~$920/month. Premium with the same traffic runs ~$1,290/month. Basic with moderate branch traffic runs ~$300/month. **Deployment hour dominates; data processing is usually <10% of total cost** at typical enterprise traffic volumes. TODO: reusable Azure Firewall sizing worksheet (NVA-vs-Firewall TCO model specifically).

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure Firewall** (this note) | Managed stateful network firewall for VNet egress / east-west filtering | Web Application Firewall | Azure Firewall is an L3/L4 + L7 FQDN/URL firewall for VNet traffic. It's NOT a WAF — it doesn't inspect HTTP request bodies for OWASP attacks. For web-app protection, use [[Azure Front Door]] WAF or Application Gateway WAF. |
| **Azure Web Application Firewall (WAF)** | L7 HTTP request inspection (OWASP Top 10, custom rules) | Azure Firewall | WAF is a *feature* of Front Door and Application Gateway, not a standalone product. WAF inspects HTTP payloads; Azure Firewall inspects L3/L4 + URL/FQDN but not HTTP body. **Use both**: Front Door WAF for ingress to web apps; Azure Firewall for egress and east-west. |
| **Network Security Group (NSG)** | Stateful L3/L4 distributed firewall rules | Azure Firewall | NSGs attach to subnets or NICs, are free, and enforce allow/deny rules close to the workload. Azure Firewall is a centralized appliance with FQDN rules, IDPS, TLS inspection, and central logging. **Use both**: NSGs for subnet-level allow/deny, Firewall for north-south and FQDN-based filtering. |
| **Third-party NVA** (Palo Alto VM-Series, FortiGate VM, Check Point CloudGuard) | Vendor-branded firewall VMs from Azure Marketplace | Azure Firewall | Functionally comparable for basic filtering; NVAs win on advanced features, vendor-specific threat feeds, consistency with on-prem firewall (same admin interface), and depth of application identification. Azure Firewall wins on zero-ops, three-zone HA without design effort, native Azure integration, and total cost on medium-size deployments. |
| **Azure DDoS Protection** | Volumetric DDoS mitigation | Azure Firewall | DDoS Protection is a network-scope protection against large-scale attacks; applied at VNet level, separate resource. Azure Firewall doesn't do DDoS mitigation; DDoS Protection doesn't do stateful filtering. Enterprise customers typically have both. |
| **Application Gateway** | Regional L7 HTTP load balancer with optional WAF | Azure Firewall / Front Door | App Gateway is for HTTP ingress to workloads in a specific region (path-based routing, SSL termination, WAF). Azure Firewall filters egress and east-west. Front Door is global ingress. Often deployed together: Front Door (global) → App Gateway (regional + WAF) → workload → Azure Firewall (egress). |
| **AWS Network Firewall / GCP Cloud NGFW** | Competitor managed firewalls | Azure Firewall | Direct analogs — similar design philosophy, similar tier structure. Customer choice usually follows cloud choice, not vice versa. |

**Rule of thumb:** Azure Firewall for VNet egress filtering and hub-spoke north-south traffic. WAF (Front Door / App Gateway) for HTTP ingress protection. NSGs for subnet-level allow/deny. NVAs only when the customer has a strong reason — vendor standardization, advanced features only the NVA provides, or existing on-prem expertise.

## Where it surfaces

- **Azure portal** → Firewalls / Firewall Policies / Firewall Manager. *GA.*
- **Azure CLI** — `az network firewall`, `az network firewall policy`. *GA.*
- **Bicep / ARM / Terraform** — declarative provisioning. *GA.*
- **[[Azure Monitor]] Log Analytics** — query log tables (`AZFWApplicationRule`, `AZFWNetworkRule`, `AZFWThreatIntel`, `AZFWIdpsSignature`). *GA today.*
- **Microsoft Sentinel** — data connector + pre-built analytic rules. *GA today.*
- **Firewall Workbook** — Microsoft-published Azure Monitor workbook for traffic analysis. *GA today.*

## Recommended companions

- **[[Azure Virtual Network]] hub-and-spoke topology** — the canonical deployment shape. Firewall sits in the hub; UDRs in spokes send egress through it.
- **[[Azure Monitor]] + Log Analytics** — rule match logs. Mandatory for any compliance story; optional only in pure dev environments.
- **Microsoft Sentinel** — SIEM for firewall logs; attack-pattern detection, IR workflows.
- **[[Microsoft Defender for Cloud]]** — surfaces posture issues (missing logging, overly permissive rules) as attack-path graphs.
- **[[Azure DNS]] Private Resolver** — custom DNS settings so FQDN rules can resolve through Private DNS zones.
- **Azure DDoS Protection Standard** — complement for volumetric protection on public-facing workloads.

## VAR positioning

- **Azure Firewall vs NVA is a religious war — pick based on customer context, not preference.** Customers with strong on-prem Palo Alto / Fortinet / Check Point investments often want the same vendor in cloud; the admin team knows the interface, has existing playbooks, and can correlate on-prem and cloud events on one pane of glass. **Azure Firewall wins when**: the customer has no strong on-prem NGFW vendor preference, the team lacks firewall-specialist headcount, zero-ops HA matters, or budget is tight on mid-size deployments. **NVA wins when**: vendor standardization matters, specific advanced features only the NVA has (deep app-ID, specific URL-filtering feed), team already trained on that vendor, or customer wants vendor redundancy for multi-cloud.
- **Premium tier is the regulated-industry / TLS-inspection play.** Healthcare, finance, government customers often need egress TLS inspection to detect data exfiltration over encrypted channels. Premium's TLS inspection + IDPS is the only tier that delivers this natively. Quote Premium when the customer's compliance regime demands egress decryption; Standard otherwise. Don't default every customer to Premium — the 40% unit-cost premium compounds over hours.
- **Don't quote Azure Firewall for outbound-only IP allocation.** If the customer's requirement is just "I need a deterministic outbound public IP for my subnet," NAT Gateway is simpler and ~5× cheaper. Azure Firewall when inspection, FQDN rules, or centralized logging matters. NAT Gateway when it's purely outbound plumbing.
- **Firewall Policy hierarchies are the enterprise governance win.** Tenant-level parent policy with regional children is how customers achieve "central security team sets baseline, regional teams add workload rules" without policy drift. Lead with this for customers with decentralized teams and strict change-management.
- **Logging ingestion cost can exceed the Firewall itself.** At high traffic volumes, [[Azure Monitor]] Log Analytics ingestion for firewall logs can run $500-$2,000/month on top of the Firewall's own cost. Size the log workspace, set sampling for network-rule logs if volume warrants, and model this cost alongside the Firewall quote.
- **Basic tier is under-quoted.** Customers with 20+ small branch sites that each need modest egress filtering often over-buy on Standard tier because the seller defaulted there. Basic tier was introduced explicitly for branch scenarios — flag it when branch-scale deployment is the shape.
- **Competitive landscape:**
  - **Palo Alto VM-Series** — the premium NVA; full PAN-OS feature set in Azure. Wins at customers already running PAN-OS on-prem; loses on Azure integration depth and ops simplicity.
  - **Fortinet FortiGate VM** — high-volume NVA; integrated FortiAnalyzer / FortiManager. Wins at existing Fortinet shops.
  - **Check Point CloudGuard Network** — premium enterprise NVA. Similar pattern to Palo Alto.
  - **Cisco Secure Firewall / Meraki vMX** — niche in Azure; typically customers with heavy Cisco on-prem.
  - **AWS Network Firewall** — AWS-native analog; similar design. Customer choice follows cloud choice.
  - **GCP Cloud NGFW (Palo Alto-powered)** — Google's native firewall, actually built on Palo Alto tech. Interesting hybrid positioning.
- **Positioning vs those competitors:** Azure Firewall's wins are **zero-ops HA** (no active/passive pair to manage; three-zone by default), **native Azure integration** (Firewall Policy as Azure resource, Log Analytics schema standardized, Sentinel connector built-in, attack-path surfacing via Defender for Cloud), **Premium IDPS/TLS inspection without separate licensing** (NVAs typically charge license tiers per feature), and **pricing predictability** (deployment hour + data processed, no per-feature licensing fog). **Where Azure loses:** advanced URL-filtering feeds, deep app-identification for thousands of applications, vendor-parity consistency with an existing on-prem NGFW, and ecosystem tools like FortiAnalyzer / Panorama.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure Virtual Network]] — the hub where Firewall is deployed
- [[Azure Front Door]] — WAF ingress protection; complementary, not substitute
- [[Azure DNS]] — Private Resolver for FQDN rule resolution
- [[Azure Monitor]] — log destination + workbooks
- [[Microsoft Defender for Cloud]] — posture + attack-path analysis

## External links

- [Azure Firewall documentation](https://learn.microsoft.com/en-us/azure/firewall/)
- [Azure Firewall tiers comparison](https://learn.microsoft.com/en-us/azure/firewall/choose-firewall-sku)
- [Firewall Policy overview](https://learn.microsoft.com/en-us/azure/firewall-manager/policy-overview)
- [Azure Firewall pricing](https://azure.microsoft.com/en-us/pricing/details/azure-firewall/)
- [Azure Firewall workbook](https://learn.microsoft.com/en-us/azure/firewall/firewall-workbook)
