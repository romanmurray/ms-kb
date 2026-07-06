---
type: product
suite: Azure
category: networking
pillars: [Azure]
deployment-model: [cloud]
aliases: [ExpressRoute, ER, ExpressRoute Direct, ExpressRoute Global Reach]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure Virtual Network]]"
  - "[[Azure DNS]]"
  - "[[Azure Firewall]]"
  - "[[Azure Local]]"
  - "[[Azure Monitor]]"
  - "[[Microsoft Defender for Cloud]]"
tags: [product, azure, networking, hybrid]
url: https://learn.microsoft.com/en-us/azure/expressroute/
---

# Azure ExpressRoute

> **Private dedicated fibre connectivity from on-prem into Microsoft's backbone — bypasses the public internet entirely.** The enterprise-grade hybrid connectivity story. Two delivery models — **Provider-based** (customer contracts with Equinix / Megaport / AT&T / Verizon / ~100 global providers; provider extends a circuit to Microsoft's edge) and **ExpressRoute Direct** (customer runs their own 100 Gbps or 10 Gbps physical ports directly at a Microsoft Enterprise Edge location; for largest customers). Circuit SKUs: **Local**, **Standard**, **Premium**. **Global Reach** interconnects circuits for on-prem-to-on-prem traffic over Microsoft's backbone. **ExpressRoute for M365** connects directly to M365 endpoints (narrower use case since network-performance improvements made internet routing usually adequate). Primary alternative: **Site-to-site VPN (VPN Gateway)** — cheaper, lower reliability, adequate for small hybrid estates. Competes with: AWS Direct Connect, GCP Dedicated/Partner Interconnect.

## What it is

ExpressRoute is a **Layer-3 private BGP peering between a customer's on-prem WAN and Microsoft's backbone**. Traffic between on-prem and Azure flows over dedicated fibre, never the public internet. Microsoft provides the Azure-side infrastructure; the customer or a connectivity provider provides the last-mile fibre.

### Delivery models

- **Provider-based (most common)** — customer contracts with a connectivity provider from Microsoft's partner list (Equinix, Megaport, AT&T, Verizon, BT, Colt, Orange, NTT, ~100 global providers). Provider extends an Ethernet circuit from the customer's WAN or co-location facility to Microsoft's peering edge. Customer orders the ExpressRoute circuit resource in Azure and exchanges service keys with the provider. Circuit lights up.
- **ExpressRoute Direct** — customer owns the physical infrastructure at a Microsoft Enterprise Edge (MSEE) location. 10 Gbps or 100 Gbps redundant port pairs at Microsoft-colocated facilities. The customer commits to dedicated port bandwidth that can be subdivided into multiple circuits. For very large customers (100+ circuits, multi-Tbps aggregate), regulatory requirements, or customers with their own network-edge presence. Much higher fixed cost; materially cheaper per-GB at scale.

### Peering types

ExpressRoute circuits support two BGP peering types:

- **Private peering** — connects to customer's VNets (via [[Azure Virtual Network|ExpressRoute Gateway]] in each VNet). Primary use case. Any IaaS or Private-Endpoint-exposed PaaS workload is reachable.
- **Microsoft peering** — connects to Microsoft's public services (Microsoft 365, Dynamics 365, Azure PaaS public endpoints). Less common today; M365 guidance is typically "route M365 traffic over the internet" as internet routing to Microsoft's global anycast is fast enough. Microsoft peering is still appropriate for customers with strict no-internet-egress policies, regulated industries, or specific M365 performance requirements.
- **Azure public peering** — deprecated; replaced by Microsoft peering years ago.

### SKUs

- **Local** — circuit peers ONLY to the two Azure regions in the same metro area as the peering location (e.g., a Local circuit at Ashburn peers to East US and East US 2 only). Lowest cost. No data egress charge. For single-metro customers.
- **Standard** — peers to any Azure region in the same geopolitical area (e.g., a Standard circuit at Ashburn peers to any US Azure region). Data egress billed. Default tier for most customers.
- **Premium** — adds **global reach** (circuit peers to Azure regions in ANY geopolitical area — a London circuit can peer to US regions), higher route limits, Microsoft peering support. Required for multi-geography customers or those who need >4,000 routes.

### Global Reach add-on

**ExpressRoute Global Reach** interconnects TWO ExpressRoute circuits over Microsoft's backbone — enabling on-prem-to-on-prem traffic (e.g., a customer's London office and New York office) to transit through Microsoft's fibre instead of MPLS. Per-circuit add-on cost; eliminates the need for a dedicated MPLS WAN for some customers. Growing in adoption as customers use Microsoft's backbone as a replacement for MPLS.

### FastPath

**FastPath** routes ExpressRoute traffic DIRECTLY to the VM (or PaaS instance) bypassing the ExpressRoute Gateway. Dramatically reduces latency and removes the gateway throughput ceiling. Requires Ultra Performance gateway + specific configuration; supported for VNet peering destinations on most new deployments.

### ExpressRoute for M365

A specific configuration where M365 endpoints are reached over Microsoft peering on an ExpressRoute circuit. Historically common for regulated customers; increasingly superseded by **direct internet connectivity to M365** (Microsoft's guidance since 2020). For new deployments, use ExpressRoute for M365 only when the customer has a specific compliance or performance justification, not as a default.

### Integrations (status-tagged)

- **[[Azure Virtual Network]] ExpressRoute Gateway** — VNet-side termination. One gateway per VNet. *GA today.*
- **Virtual WAN** — ExpressRoute circuits attach to Virtual WAN hubs for managed hub-and-spoke. *GA today.*
- **[[Azure DNS]] Private Resolver** — on-prem name resolution across ExpressRoute. *GA today.*
- **[[Microsoft Defender for Cloud]]** — network attack surface analysis covers ExpressRoute connectivity. *GA today.*
- **[[Azure Monitor]]** — circuit metrics, BGP metrics, ExpressRoute Traffic Collector (flow data). *GA today.*
- **Azure Network Insights** — topology and health visualization. *GA today.*

## Pricing model

Multi-component: circuit port + data plan + gateway + optional add-ons.

### What meters

- **Circuit port (fixed monthly)** — by port speed (50 Mbps / 100 Mbps / 200 Mbps / 500 Mbps / 1 Gbps / 2 Gbps / 5 Gbps / 10 Gbps / 100 Gbps on ExpressRoute Direct). Paid to Microsoft. Typical enterprise 1 Gbps circuit: ~$500-$700/month for the port on a Standard SKU. Verify current rates.
- **Data plan** — **Metered** (pay per GB of outbound traffic, inbound free) or **Unlimited** (flat monthly premium on port cost; inbound and outbound unlimited). Unlimited data plan often wins TCO on high-bandwidth circuits.
- **Premium SKU surcharge** — flat monthly addition on top of circuit port cost.
- **ExpressRoute Gateway** — per-hour by gateway SKU (Standard, HighPerformance, UltraPerformance, ErGw1AZ / ErGw2AZ / ErGw3AZ zone-redundant SKUs). Runs $0.15-$2.00+/hour depending on SKU.
- **Global Reach** — per-circuit add-on monthly cost + per-GB on traffic between circuits.
- **ExpressRoute Direct ports** — separate per-port monthly charge; amortized across multiple circuits riding the ports.
- **Provider cost (separate from Microsoft)** — the carrier / exchange fee to the connectivity provider. Varies widely by provider, geography, bandwidth. Equinix / Megaport virtual connections can be sub-$500/month; carrier MPLS extensions with SLAs can be $3,000+/month. **Quote both Microsoft and provider costs together** — customers routinely underestimate the provider side.

### Commercial levers

- **Metered vs Unlimited data plan** — calculate break-even at ~60-70% of the port's bandwidth at sustained throughput. Customers with high traffic volumes save materially on Unlimited; customers with bursty/low traffic save on Metered. Don't default either way without modeling.
- **Local SKU for single-metro customers** — Local is materially cheaper than Standard and has no egress charge, but only peers to regions in the same metro. For customers whose on-prem and Azure workloads are both in (e.g.) Ashburn, Local is a significant cost win.
- **Standard + Global Reach vs Premium** — for customers with circuits in multiple geographies who need on-prem-to-on-prem traffic, Standard + Global Reach can be cheaper than Premium; depends on circuit count. Model both.
- **Consolidate VNets behind one circuit via Virtual WAN or ExpressRoute Gateway sharing** — one circuit can serve many VNets (via ExpressRoute Gateway in each, or Virtual WAN hub). Don't buy one circuit per VNet.
- **FastPath eliminates gateway throughput bottleneck** — for high-throughput workloads, FastPath is the only way to exceed the ExpressRoute Gateway's per-SKU throughput ceiling. Saves on gateway sizing.
- **No Reservations or Savings Plan on ExpressRoute** — port and data are PAYG. Cost optimization lever is sizing, data-plan choice, and consolidation.

### Sizing estimates

A typical enterprise 1 Gbps Standard circuit with Metered billing + Standard gateway + ~500 GB/month egress: ~$750/month Microsoft-side (port + gateway + egress), plus $500-$2,000/month provider depending on carrier and region. ExpressRoute Direct 100 Gbps port: ~$3,600/month port alone; customers carve multiple circuits from it. **The provider cost is often as big or bigger than the Microsoft cost** — quote both. TODO: reusable ExpressRoute sizing worksheet.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure ExpressRoute** (this note) | Private fibre to Microsoft backbone | VPN Gateway | Fibre; dedicated; reliability + bandwidth; higher cost; higher ops complexity. VPN is IPsec over internet; cheaper; easier to provision; lower ceiling. |
| **VPN Gateway (Site-to-site VPN)** | IPsec VPN over internet | ExpressRoute | Over the public internet, encrypted. Adequate for small hybrid estates, dev/test, backup-connectivity-only, or when ExpressRoute isn't available at the customer's site. Lower bandwidth, lower SLA, variable latency. |
| **ExpressRoute Direct** | Customer-owned 10 Gbps / 100 Gbps ports at Microsoft Enterprise Edge | Provider-based ExpressRoute | ExpressRoute Direct skips the connectivity-provider layer — customer has physical infrastructure at the MSEE location. For largest customers; fixed cost high; marginal cost low; regulatory / sovereignty scenarios. |
| **ExpressRoute Global Reach** | Add-on connecting two circuits for on-prem-to-on-prem traffic | Standalone product | Not a circuit itself; an add-on to existing circuits that enables two on-prem sites to route through Microsoft's backbone. Substitute for MPLS backbone in some scenarios. |
| **ExpressRoute for M365** | Microsoft-peered circuit routing to M365 endpoints | General ExpressRoute | A specific Microsoft-peering configuration. Microsoft's current guidance prefers direct internet for M365 in most cases; ExpressRoute for M365 is for specific compliance or performance scenarios. |
| **Azure Virtual WAN** | Managed global hub-and-spoke network service | ExpressRoute | Virtual WAN is a networking service; ExpressRoute circuits can terminate in Virtual WAN hubs. Different abstractions. |
| **AWS Direct Connect** | AWS's private connectivity service | ExpressRoute | Direct analog on AWS. Similar provider-based + direct models. |
| **GCP Dedicated / Partner Interconnect** | GCP's private connectivity service | ExpressRoute | Direct analog on GCP. |
| **SD-WAN (Cisco Meraki, Velocloud, Aruba)** | Application-aware WAN overlay | ExpressRoute | Complementary, not substitute. Many customers run SD-WAN for branch-to-HQ and ExpressRoute for HQ-to-Azure. |

**Rule of thumb:** VPN for small hybrid, dev/test, or emergency. ExpressRoute Standard for production enterprise connectivity. ExpressRoute Premium for multi-geography. ExpressRoute Direct for 100+ circuits or >1 Tbps aggregate. Global Reach for on-prem-to-on-prem backbone replacement.

## Where it surfaces

- **Azure portal** → ExpressRoute circuits / ExpressRoute Gateways / Virtual WAN. *GA.*
- **Azure CLI** — `az network express-route`. *GA.*
- **Bicep / ARM / Terraform** — declarative provisioning. *GA.*
- **[[Azure Monitor]] metrics + Network Insights** — circuit health, BGP session state, bandwidth utilization. *GA today.*
- **ExpressRoute Traffic Collector** — flow-log-style visibility on ExpressRoute traffic. *GA today.*
- **Connectivity provider portals** (Equinix ECX, Megaport, etc.) — customer manages the provider-side circuit here.

## Recommended companions

- **[[Azure Virtual Network]] ExpressRoute Gateway** — VNet-side termination. One per VNet (or Virtual WAN hub).
- **[[Azure DNS]] Private Resolver** — on-prem name resolution across ExpressRoute.
- **[[Azure Firewall]]** — inspect on-prem-to-Azure traffic if the customer needs east-west filtering.
- **[[Azure Monitor]] + Network Insights** — the only way to see circuit health, BGP state, utilization.
- **[[Microsoft Defender for Cloud]]** — attack-path awareness across hybrid topologies.
- **Virtual WAN** — managed hub-and-spoke for customers with 10+ ExpressRoute circuits or complex multi-region topologies.
- **[[Azure Local]]** — ExpressRoute is the recommended connectivity back to Azure for hybrid-infrastructure deployments.

## VAR positioning

- **ExpressRoute is an enterprise-hybrid conversation, not a self-serve product.** Circuits take 2-6 weeks to provision (Microsoft + provider + BGP configuration + testing). Customers need to make provider choices, design BGP routing, plan address spaces, and often re-IP on-prem. This is 40-120 hours of services engagement, not a checkbox on an order form. VAR value is heaviest in the design phase.
- **The provider side is as important as the Microsoft side.** Customer decisions about Equinix vs Megaport vs AT&T (etc.) affect cost, lead time, SLA, and geographic reach. VARs with provider relationships can bundle connectivity-as-a-service (buying wholesale from Megaport, selling to customer with partner markup + design services). For customers in Megaport / Equinix facilities, virtual cross-connects are provisioned in hours, not weeks — a major differentiation vs traditional MPLS extensions.
- **Customers over-scope ExpressRoute for M365.** Historical best-practice (~2015-2018) was ExpressRoute for M365 to control latency and compliance. Microsoft's current guidance since 2020 is that direct internet routing to M365 via local breakout performs as well or better for most customers, and adds less operational complexity. **Don't default ExpressRoute for M365 on new deployments** — validate the customer has a compliance or performance requirement that direct internet doesn't meet.
- **Global Reach is the MPLS-replacement conversation.** Customers with expensive legacy MPLS backbones connecting international offices can often replace MPLS with two ExpressRoute circuits + Global Reach, routing inter-office traffic through Microsoft's backbone at lower cost and with higher reliability. Customers with global MPLS spend >$500k/year should model this — savings can be substantial. Requires customer willingness to trust Microsoft's backbone as their WAN fabric.
- **Unlimited data plan flips the math at high bandwidth.** Metered is cheaper at low sustained utilization; Unlimited wins when sustained throughput exceeds roughly 60-70% of port speed. For 10 Gbps + circuits carrying steady high traffic (data replication, backup, large-scale VDI), Unlimited usually saves materially. Model break-even before choosing.
- **ExpressRoute Direct is for biggest-of-big customers.** 100 Gbps ports at MSEE locations, dedicated for customer's infrastructure. Fixed cost high ($3,600+/month per port); amortized across dozens of circuits. Appropriate for financial services, largest enterprises, sovereign customers with data-residency requirements. Rare outside that profile.
- **FastPath is the throughput unlock — sell it when the customer has chatty VM workloads.** Without FastPath, traffic transits the ExpressRoute Gateway which has a per-SKU throughput ceiling (~10 Gbps on UltraPerformance). FastPath skips the gateway for VNet-peered destinations, removing the ceiling. For customers running bandwidth-heavy VM workloads (HPC, data replication), always configure FastPath.
- **VPN Gateway as a failover is a cheap hedge.** Many customers configure ExpressRoute as primary + VPN Gateway as failover over the internet. ~$150/month for a standard VPN Gateway is cheap insurance against an ExpressRoute circuit outage (rare but high-impact when it happens). Quote this on every production ExpressRoute design; it's a differentiator vs customers who just bought the ExpressRoute circuit without a fallback.
- **Competitive landscape:**
  - **AWS Direct Connect** — the direct AWS analog. Customers on AWS use Direct Connect; choice follows cloud. Similar provider model.
  - **GCP Dedicated / Partner Interconnect** — GCP's analog; Dedicated is direct-to-Google, Partner is via a provider.
  - **Equinix Network Edge** — Equinix's virtual NFV platform — sometimes competes by providing the network-edge functions as-a-service that customers would otherwise self-host. Complementary more than competitive.
  - **Megaport Cloud Router (MCR)** — Megaport's virtual routing service that can sit between the customer's MPLS and multiple cloud ExpressRoute circuits. Useful for multi-cloud customers.
  - **MPLS backbone (Verizon, AT&T, Colt, BT)** — traditional enterprise WAN. ExpressRoute doesn't replace the customer's entire WAN; it's the on-ramp to cloud. MPLS-to-Azure connectivity often IS the ExpressRoute layer on top of existing MPLS.
- **Positioning vs those competitors:** ExpressRoute's wins are **Microsoft-operated backbone** (consistent global performance; no peering-hop guesswork), **integration with Azure Virtual WAN and hub-and-spoke designs** (Microsoft-managed routing abstraction that AWS Transit Gateway does differently), **Global Reach as MPLS replacement** (AWS and GCP have similar features but Microsoft's pitch is polished and widely adopted), and **partner ecosystem** (100+ providers globally; lead times competitive with Direct Connect). **Where Azure loses:** AWS Direct Connect is more mature and has the deepest partner ecosystem in North America; GCP Interconnect is simpler for Google-native customers; for pure multi-cloud deployments, Megaport's virtual-cross-connect approach is agnostic and often cheaper than native cloud circuits.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure Virtual Network]] — terminates via ExpressRoute Gateway
- [[Azure DNS]] — Private Resolver bridges DNS across ExpressRoute
- [[Azure Firewall]] — inspects hybrid traffic if east-west filtering is required
- [[Azure Local]] — uses ExpressRoute for connectivity back to Azure
- [[Azure Monitor]] — circuit + gateway metrics; Traffic Collector for flow data
- [[Microsoft Defender for Cloud]] — attack-path awareness across hybrid topologies

## External links

- [Azure ExpressRoute documentation](https://learn.microsoft.com/en-us/azure/expressroute/)
- [ExpressRoute circuit SKUs and tiers](https://learn.microsoft.com/en-us/azure/expressroute/expressroute-faqs)
- [ExpressRoute Direct overview](https://learn.microsoft.com/en-us/azure/expressroute/expressroute-erdirect-about)
- [ExpressRoute Global Reach](https://learn.microsoft.com/en-us/azure/expressroute/expressroute-global-reach)
- [ExpressRoute pricing](https://azure.microsoft.com/en-us/pricing/details/expressroute/)
- [M365 connectivity guidance](https://learn.microsoft.com/en-us/microsoft-365/enterprise/microsoft-365-network-connectivity-principles)
