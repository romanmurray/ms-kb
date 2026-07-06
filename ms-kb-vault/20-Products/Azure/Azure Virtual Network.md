---
type: product
suite: Azure
category: networking
pillars: [Azure]
deployment-model: [cloud]
aliases: [VNet, Azure VNet, Virtual Network]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure Firewall]]"
  - "[[Azure Front Door]]"
  - "[[Azure DNS]]"
  - "[[Azure ExpressRoute]]"
  - "[[Azure Virtual Machines]]"
  - "[[Azure Kubernetes Service]]"
  - "[[Azure Monitor]]"
  - "[[Microsoft Defender for Cloud]]"
tags: [product, azure, networking]
url: https://learn.microsoft.com/en-us/azure/virtual-network/
---

# Azure Virtual Network

> **The fundamental networking primitive in Azure — an isolated Layer 3 network the customer controls.** Every Azure workload that touches the network lives in, fronts, or peers to a VNet. Provides subnets, stateful firewall rules (NSGs), route tables, peering (regional and global), service endpoints, **Private Endpoints** (the modern private-access pattern for PaaS), and delegated subnets for PaaS ingestion. **The VNet resource itself is free**; charges come from peering traffic, VPN/ExpressRoute gateways, Private Endpoints, and egress. Hub-and-spoke with [[Azure Firewall]] in the hub is the canonical enterprise reference architecture. Direct analogs: AWS VPC, GCP VPC.

## What it is

An Azure Virtual Network is the Layer 3 isolation boundary for workloads in a region. The customer allocates a private IP address space (one or more CIDR blocks, typically RFC 1918), carves it into subnets, and attaches resources to those subnets. Azure enforces network isolation at the hypervisor — traffic between VNets, or between VNets and the internet, only flows where the customer configures a path.

### Core concepts

- **Address space** — one or more CIDR blocks (e.g., `10.0.0.0/16`). Plan for peering + hybrid connectivity up front: overlapping CIDRs across on-prem and multiple VNets block peering and VPN. Typical enterprise pattern: allocate a non-overlapping `/16` or `/15` per region per business unit.
- **Subnets** — partitions of the VNet address space. Each subnet can hold VMs, PaaS services with VNet integration, Private Endpoints, or gateways. Minimum subnet size is `/29` (8 addresses, 3 reserved by Azure).
- **Network Security Groups (NSGs)** — stateful allow/deny firewall rules attached at the subnet and/or NIC level. The default workhorse for east-west and basic north-south filtering. Not a replacement for [[Azure Firewall]] when centralized logging, FQDN filtering, or IDPS is required.
- **Route tables / user-defined routes (UDRs)** — override Azure's default routing to force traffic through a firewall NVA, [[Azure Firewall]], or an on-prem appliance via ExpressRoute. Required for hub-and-spoke topologies.
- **VNet peering (regional + global)** — direct high-bandwidth, low-latency connectivity between two VNets. Non-transitive: peering A↔B and B↔C does not give A↔C. Billed per GB of traffic in both directions.
- **Service Endpoints** — legacy VNet-to-PaaS connectivity; grants a subnet direct Microsoft-backbone access to a PaaS service (SQL, Storage, etc.) via the service's public endpoint. Free. **Being displaced by Private Endpoints** for new architectures.
- **Private Endpoints / Private Link** — the modern pattern. Deploys a **private NIC inside the customer VNet** that maps to a PaaS service, giving it a private IP in the VNet. PaaS traffic stays on the Microsoft backbone AND the PaaS service can be firewalled off from the public internet entirely. Billed per endpoint-hour + per GB processed. **Default recommendation for all new PaaS-to-VNet connectivity.**
- **Delegated subnets** — reserve a subnet for a specific PaaS service to inject its infrastructure (App Service Environment, SQL Managed Instance, Databricks, Container Apps environments, etc.). One subnet, one service.
- **Network interface (NIC)** — the VM-side of the VNet connection. NSGs can attach here; Accelerated Networking (SR-IOV) enables near-line-rate throughput on supported SKUs.

### Connectivity patterns

- **Public ingress** — load balancer / [[Azure Front Door]] / Application Gateway / public IP on a NIC.
- **Site-to-site VPN (VPN Gateway)** — IPsec tunnel from on-prem to VNet. Cheap and adequate for small-to-medium hybrid workloads; lower reliability and bandwidth than ExpressRoute.
- **[[Azure ExpressRoute]]** — private fibre connectivity from on-prem to Microsoft's backbone. Higher cost, higher reliability, higher bandwidth; required for enterprise-grade hybrid.
- **VNet peering** — between VNets in same or different region. Global peering (cross-region) was bandwidth-limited historically; current limits are high enough for most topologies.
- **Virtual WAN** — Microsoft's managed hub-and-spoke service; if the customer is building a large multi-region hybrid network, evaluate Virtual WAN vs hand-rolled hub-and-spoke VNets.

### Hub-and-spoke topology (reference architecture)

The canonical enterprise pattern: one **hub VNet** containing shared services ([[Azure Firewall]], VPN/ExpressRoute gateways, DNS resolver, shared Private Endpoints) peered to many **spoke VNets** holding workloads. UDRs in spokes route all egress through the hub firewall. Cross-spoke traffic transits the hub. Reduces cost and governance complexity vs full-mesh peering.

### Integrations (status-tagged)

- **VNet-integrated PaaS** — [[Azure Virtual Machines]], [[Azure Kubernetes Service]], App Service (VNet integration), Functions, SQL Managed Instance, Databricks, Container Apps, API Management, HDInsight, Logic Apps Standard, many others. *GA today — list grows continuously.*
- **Private Endpoint-supported PaaS** — Storage, SQL DB, Cosmos DB, Key Vault, App Service, Event Grid, Service Bus, AKS API server, Container Registry, many others. *GA today for the major services.*
- **[[Microsoft Defender for Cloud]] Defender for Resource Manager / Network** — NSG flow log analysis, attack path analysis. *GA today.*
- **[[Azure Monitor]] Network Watcher** — connection monitor, NSG flow logs, topology visualization. *GA today.*
- **Azure Bastion** — in-VNet jumpbox-as-a-service for SSH/RDP without exposing public IPs. *GA today.*

## Pricing model

**The VNet resource itself has no charge.** What meters:

### What meters

- **VNet peering** — per GB in BOTH directions (inbound and outbound are charged separately). Regional peering and global peering priced differently; regional is cheaper.
- **Private Endpoints** — per endpoint-hour (~$0.01/hr, ~$7.30/month) + per GB processed.
- **VPN Gateway** — per-hour based on gateway SKU + egress.
- **ExpressRoute Gateway** — per-hour based on SKU; see [[Azure ExpressRoute]].
- **Azure Bastion** — per-hour + egress; deploys in a named `AzureBastionSubnet`.
- **Network Watcher** — per-feature (flow logs, connection monitor tests, packet capture).
- **Public IPs** — per-hour standard-SKU IP allocation.
- **Outbound data transfer (egress)** — per-GB, tiered; cross-region and cross-zone egress priced differently from internet egress.

### Commercial levers

- **Hub-and-spoke topology** — consolidates firewall and Private Endpoint spend in the hub rather than duplicating per spoke. Governance win and cost win.
- **Private Endpoint vs Service Endpoint** — Service Endpoints are free; Private Endpoints cost per endpoint-hour. For high-PE-count architectures, the meter adds up (100 endpoints ≈ $730/month just for endpoint-hours, before traffic). Consolidate Private Endpoints on the hub when a single service is consumed from many spokes.
- **Right-size NAT gateway vs Azure Firewall** — outbound-only scenarios often use NAT Gateway (cheaper, simpler) instead of Azure Firewall. Only add Firewall when inspection, FQDN filtering, or IDPS is needed.
- **Global peering vs cross-region egress** — global VNet peering is cheaper per GB than internet egress between regions; use peering instead of going out-and-back via public endpoints.
- **Accelerated Networking** — free on supported VM SKUs; dramatic throughput improvement. Always enable when supported.

### Sizing estimates

A single hub-and-spoke topology with one hub VNet, 3 spokes, [[Azure Firewall]] Standard, Site-to-site VPN, and ~10 Private Endpoints in the hub meters roughly $2,000-3,000/month before traffic. **Most VNet cost is peering traffic and Private Endpoint volume**, not the static resources — model actual cross-VNet and PE traffic patterns. TODO: reusable VNet-topology sizing worksheet.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure Virtual Network** (this note) | Layer-3 isolated network in a region | VPN / ExpressRoute / Firewall | The network itself, not a connectivity or security product. VPN Gateway, ExpressRoute Gateway, and Firewall are all resources that live IN a VNet. |
| **Virtual WAN** | Managed global hub-and-spoke network service | Hand-rolled hub-and-spoke VNets | Virtual WAN provides managed hubs with built-in connectivity logic; useful for large multi-region networks. Hand-rolled VNet hub-and-spoke is cheaper and adequate for single-region or modest multi-region estates. Decide based on scale + ops preference. |
| **VPN Gateway** | IPsec VPN endpoint inside a VNet | Site-to-site VPN generally | A resource that runs inside a VNet and terminates IPsec tunnels. Not its own networking concept. |
| **[[Azure ExpressRoute]]** | Private fibre connectivity from on-prem to Microsoft backbone | VNet / VPN | ExpressRoute terminates at an ExpressRoute Gateway inside a VNet, but the circuit itself lives outside VNet scope. |
| **Service Endpoint** | Subnet-scoped direct access to a PaaS service's PUBLIC endpoint | Private Endpoint | Service Endpoint uses the PaaS service's public IP but routes over the Microsoft backbone; the PaaS service remains publicly reachable. Private Endpoint gives the PaaS service a private IP INSIDE the VNet and allows disabling the public endpoint entirely. **Private Endpoint is the modern default.** |
| **Private Endpoint / Private Link** | Private NIC in a VNet that maps to a PaaS service | Service Endpoint | See above. For new architectures, prefer Private Endpoint. |
| **Network Security Group (NSG)** | Stateful L3/L4 firewall rules at subnet or NIC | [[Azure Firewall]] | NSG is a distributed stateful rule engine, free to use, adequate for allow/deny between subnets. Azure Firewall is a centralized managed appliance with FQDN filtering, IDPS (Premium), URL filtering, and centralized logging. Use both. |
| **AWS VPC / GCP VPC** | Competitor's virtual network primitives | VNet | Direct analogs — same conceptual model, different control-plane vocabulary. AWS adds some VNet-adjacent constructs (Transit Gateway, PrivateLink) at slightly different layers. |

**Rule of thumb:** plan VNet address space and topology BEFORE deploying workloads. Retrofitting CIDR allocations after workloads exist is painful. For anything more than a single-workload demo, sketch hub-and-spoke (or Virtual WAN) on day 1.

## Where it surfaces

- **Azure portal** → Virtual networks / Subnets / Private Endpoints / Peerings. *GA.*
- **Azure CLI** — `az network vnet`, `az network private-endpoint`, `az network nsg`. *GA.*
- **Bicep / ARM / Terraform** — declarative provisioning (`Microsoft.Network/virtualNetworks`). *GA.*
- **Network Watcher** — topology, flow logs, connection monitor. *GA.*
- **Azure Monitor** — NSG flow logs → Log Analytics + Traffic Analytics. *GA.*
- **[[Microsoft Defender for Cloud]]** — attack path analysis surfaces risky VNet configurations. *GA today.*

## Recommended companions

- **[[Azure Firewall]]** — centralized north-south filtering in the hub VNet; FQDN filtering and IDPS (Premium).
- **[[Azure DNS]]** — public and private DNS zones; Private DNS zones are mandatory for Private Endpoints to resolve correctly.
- **[[Azure Monitor]] Network Watcher** — flow logs, topology, connection monitor; the standard network observability attach.
- **[[Microsoft Defender for Cloud]] + Defender for Resource Manager** — network attack path analysis.
- **Azure Bastion** — secure RDP/SSH into VNet VMs without exposing public IPs.
- **[[Azure ExpressRoute]] / VPN Gateway** — hybrid connectivity.
- **NAT Gateway** — deterministic outbound IP for subnets that only need egress to the internet.

## VAR positioning

- **Network design is the first blocker on every enterprise Azure deal.** Customers with no existing cloud footprint routinely under-plan VNet addressing and topology, then hit peering conflicts six months later. Lead with a landing-zone conversation — non-overlapping CIDR plan, hub-and-spoke (or Virtual WAN), Private DNS strategy — BEFORE quoting workload products. The [[Azure Landing Zones]] framework exists because Microsoft sees this pain constantly.
- **Private Endpoint migration is a services line.** Customers on Service Endpoints for PaaS connectivity should plan migration to Private Endpoints over 6-12 months. New PaaS deployments should default to Private Endpoints. The migration is mechanical but touches DNS, firewall rules, and app config; a partner can attach meaningful services revenue to this work.
- **Hub-and-spoke with centralized Private Endpoints is the cost-optimized enterprise pattern.** Deploy one Private Endpoint per service per hub region, then consume it from many spokes via VNet peering and Private DNS zone linking. Spokes don't need their own PEs for hub-centralized services. For 100+-VNet estates, this is a material cost difference.
- **Don't over-sell [[Azure Firewall]] for outbound-only egress.** NAT Gateway is cheaper, simpler, and adequate for many outbound scenarios (predictable outbound IP, connection pooling, no inspection requirement). Azure Firewall when the customer needs FQDN filtering, IDPS, TLS inspection, or centralized logging. NAT Gateway when they just need clean outbound IP allocation.
- **Private DNS is silently critical.** Private Endpoints resolve via Private DNS zones linked to VNets — miss the linking, and workloads resolve PE-backed services to their public IPs and bypass the PE entirely. In a hub-and-spoke topology, deploy Private DNS zones once in the hub and link them to every spoke. Customers frequently discover misconfigured Private DNS *after* data starts flowing out the public endpoint.
- **CIDR exhaustion is a forever conversation.** Customers who allocate `10.0.0.0/16` to their first workload and never plan beyond it hit a wall at ~30 workloads. Budget `/14` or larger for enterprise landing zones; reserve address space by business unit, region, and environment (prod vs non-prod). The VAR's role is to push this conversation BEFORE it's a crisis.
- **Competitive landscape:**
  - **AWS VPC** — functionally equivalent to VNet. Peering is similar; PrivateLink is AWS's Private Endpoint analog. AWS Transit Gateway is the closer analog to Virtual WAN. Decisions between AWS and Azure rarely hinge on VNet-vs-VPC mechanics; they hinge on the PaaS, licensing, and tenant-integration layers above.
  - **Google Cloud VPC** — global by default (a single GCP VPC spans all regions), which differs architecturally from the regional VNet model. Customers moving from GCP to Azure must unlearn global-VPC assumptions.
  - **On-prem networking (Cisco / Arista / VMware NSX)** — often the hybrid counterparty. Integration lives at ExpressRoute + on-prem BGP + route-table discipline.
- **Positioning vs those competitors:** Azure's wins are **hybrid-first design** (ExpressRoute + Azure Arc + Azure Local all presume the customer has an on-prem footprint), **tenant-integrated RBAC on network resources** (Entra groups on network-contributor role, Conditional Access on Azure portal), and **deep Private Endpoint coverage** across PaaS (broader than AWS PrivateLink on many services). **Where Azure loses:** Google's global-VPC simplicity wins for customers who want "one network" globally without peering plumbing; AWS wins in AWS-shop accounts on ecosystem depth and Transit Gateway's scale at very large topologies.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure Firewall]] — centralized north-south filtering in hub VNets
- [[Azure Front Door]] — global edge + WAF, typically in front of VNet-hosted workloads
- [[Azure DNS]] — Private DNS zones are mandatory for Private Endpoints
- [[Azure ExpressRoute]] — private on-prem connectivity into the VNet
- [[Azure Virtual Machines]] — the original VNet consumer
- [[Azure Kubernetes Service]] — CNI networking options all land in a VNet
- [[Azure Monitor]] — Network Watcher + flow logs
- [[Microsoft Defender for Cloud]] — attack path analysis on VNet configurations

## External links

- [Azure Virtual Network documentation](https://learn.microsoft.com/en-us/azure/virtual-network/)
- [Private Endpoints overview](https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview)
- [Hub-spoke network topology reference](https://learn.microsoft.com/en-us/azure/architecture/networking/architecture/hub-spoke)
- [Virtual Network pricing](https://azure.microsoft.com/en-us/pricing/details/virtual-network/)
- [Private Link pricing](https://azure.microsoft.com/en-us/pricing/details/private-link/)
