---
type: product
suite: Azure
category: networking
pillars: [Azure]
deployment-model: [cloud]
aliases: [Azure DNS Public, Azure Private DNS, Azure DNS Private Resolver]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure Virtual Network]]"
  - "[[Azure Firewall]]"
  - "[[Azure Front Door]]"
  - "[[Azure ExpressRoute]]"
tags: [product, azure, networking, dns]
url: https://learn.microsoft.com/en-us/azure/dns/
---

# Azure DNS

> **Managed authoritative DNS hosting from Microsoft's global anycast network.** Three flavors — **Public DNS zones** (host DNS for domains on the internet), **Private DNS zones** (resolve names inside [[Azure Virtual Network|VNets]] only; mandatory for [[Azure Virtual Network|Private Endpoints]] to work correctly), and **Azure DNS Private Resolver** (resolve DNS queries between on-prem and Azure VNets, enable split DNS and conditional forwarding from on-prem). Straightforward, cheap, rarely a standalone deal — but misconfigured Private DNS is one of the most common and painful Azure issues. Competes with: AWS Route 53, Cloudflare DNS, GCP Cloud DNS, legacy on-prem (BIND, Windows DNS).

## What it is

Azure DNS is three related services that share the "hosted DNS" label but serve different scenarios.

### Public DNS zones

Authoritative public DNS hosting on Microsoft's global anycast network. Customer delegates a domain (e.g. `contoso.com`) to Azure DNS nameservers; Azure answers DNS queries from anywhere on the internet. Record types: A, AAAA, CNAME, MX, NS, SOA, TXT, SRV, CAA, PTR. Alias records support Azure-resource-aware A/AAAA/CNAME that auto-update when the target resource's IP changes (useful with Traffic Manager, public IP addresses, [[Azure Front Door]]).

**No tier decision** — a single service, priced per zone per month + per million queries. Adequate for any scale Microsoft sees (the infrastructure handles M365 DNS).

### Private DNS zones

Authoritative DNS for private names inside linked VNets. A Private DNS zone (e.g. `privatelink.blob.core.windows.net`) exists as an Azure resource; it's *linked* to one or more VNets via virtual-network-link resources. Any VM or PaaS service in a linked VNet that queries a matching name gets the Private DNS answer, not the public DNS answer.

**Private Endpoints depend on Private DNS zones to work correctly.** When customer creates a Private Endpoint for Blob Storage in VNet A, the Private Endpoint gets a private IP. Without the `privatelink.blob.core.windows.net` Private DNS zone linked to VNet A, clients in VNet A resolve Blob Storage's public DNS name to its public IP and bypass the Private Endpoint entirely — defeating the purpose. **Missing Private DNS linkage is the single most common Private-Endpoint mistake.**

### Azure DNS Private Resolver

A managed DNS forwarder service that resolves queries crossing the Azure/on-prem boundary. Two use cases:

- **On-prem → Azure name resolution** — on-prem DNS conditionally forwards to Private Resolver's inbound endpoint; Private Resolver then resolves Azure Private DNS zones on behalf of on-prem clients. Enables on-prem workloads over [[Azure ExpressRoute]] to reach Private Endpoints by name.
- **Azure → on-prem name resolution** — Private Resolver's outbound endpoint forwards queries for on-prem domains (e.g. `corp.contoso.local`) to on-prem DNS servers. Enables Azure workloads to resolve on-prem hostnames without running custom DNS forwarders on VMs.

Before Private Resolver (GA 2022), customers had to run DNS-forwarder VMs in the VNet (Windows DNS, BIND on Linux, InfoBlox vNIOS). Private Resolver replaces that with a managed service — strongly preferred for new hybrid deployments.

### Integrations (status-tagged)

- **[[Azure Virtual Network]] Private Endpoints** — Private DNS zone per PaaS service (e.g. `privatelink.database.windows.net`, `privatelink.vaultcore.azure.net`). *GA today.*
- **[[Azure ExpressRoute]] + Private Resolver** — on-prem ↔ Azure name resolution across ExpressRoute. *GA today.*
- **[[Azure Front Door]] / Traffic Manager / public IPs** — alias record targets. *GA today.*
- **Microsoft Entra Domain Services** — managed domain controller with its own DNS; separate product. *GA today.*

## Pricing model

Cheap relative to the rest of the networking stack; easy to miscount only if you have a lot of zones or a lot of queries.

### What meters

- **Hosted public DNS zones** — ~$0.50/zone/month for the first 25 zones, ~$0.10/zone/month beyond. Flat per-zone rate.
- **Hosted private DNS zones** — ~$0.50/zone/month for the first 25, ~$0.10/zone/month beyond. Same structure.
- **DNS queries** — ~$0.40 per million queries for the first 1B/month, discounted beyond.
- **DNS Private Resolver** — per-endpoint-hour (~$0.10/endpoint/hour) + per million queries. A single Private Resolver with one inbound and one outbound endpoint runs ~$140/month before query volume.
- **Virtual network links** — 1 link per Private DNS zone per VNet is free; 2nd link and beyond priced per link per month.

### Commercial levers

- **Private DNS zones are cheap — link them broadly.** Private DNS linkage is a frequent miss in hub-and-spoke topologies. Link each relevant Private DNS zone to every spoke that needs to resolve the service; the per-link cost is small, the cost of missing the link is a security-posture hole.
- **Consolidate Private DNS zones in the hub VNet.** Create once in the hub; link to all spokes. Avoid per-spoke zone duplication.
- **Private Resolver replaces per-VNet DNS-forwarder VMs.** At 2+ DNS-forwarder VMs (per VNet) × 2 VMs (HA pair) × many VNets, the VM + OS-patching cost exceeds Private Resolver quickly. Default Private Resolver for new hybrid DNS deployments.
- **No Reservations, no Savings Plan.** PAYG only. Cost optimization is right-sizing Private Resolver endpoints and avoiding zone proliferation.

### Sizing estimates

Typical single-tenant customer with 5 public zones + 15 Private DNS zones + 1 Private Resolver with one inbound and one outbound endpoint: ~$155/month. Cost is almost always dominated by Private Resolver endpoint-hours, not zones or queries. TODO: DNS sizing worksheet (Private Endpoint zone proliferation math).

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure DNS Public zones** | Authoritative public DNS on Microsoft's anycast network | Registrar-provided DNS / GoDaddy etc. | Azure DNS Public does NOT register domain names — the customer buys the domain from a registrar, then delegates to Azure DNS. Some registrars (including Microsoft's App Service Domains) offer integrated delegation. |
| **Azure DNS Private zones** | VNet-scoped DNS for resources and Private Endpoints | Public DNS | Private zones resolve ONLY from VNets that are explicitly linked to the zone. Internet queries don't see them. |
| **Azure DNS Private Resolver** | Managed DNS forwarder bridging on-prem and Azure | DNS VMs / InfoBlox in-Azure | Managed service replacing custom DNS-forwarder VMs. Use for any hybrid DNS scenario. |
| **Entra Domain Services (Entra DS)** | Managed Active Directory Domain Services | Azure DNS | Separate product — runs managed AD DCs including AD DNS for domain-joined workloads. Not a replacement for Azure DNS; customers who need AD-integrated DNS for domain-joined Azure VMs need Entra DS or their own DCs. |
| **Microsoft DNS (Windows Server role)** | On-prem DNS | Azure DNS | Customer-managed DNS on Windows Server. Can forward to Azure DNS Private Resolver for Azure-side names. |
| **AWS Route 53 / GCP Cloud DNS / Cloudflare DNS** | Competitor DNS services | Azure DNS | Direct analogs. Choice follows cloud; customers multi-cloud or DNS-sophisticated may pick Cloudflare for anycast breadth + DNSSEC + developer experience. |

**Rule of thumb:** Azure DNS Public for domains hosted in Azure's ecosystem. Azure DNS Private for VNet-scoped name resolution — **mandatory for Private Endpoints**. Private Resolver for hybrid on-prem-to-Azure DNS. Entra DS when customer needs AD-integrated DNS for domain-joined workloads.

## Where it surfaces

- **Azure portal** → DNS zones / Private DNS zones / DNS Private Resolvers. *GA.*
- **Azure CLI** — `az network dns`, `az network private-dns`. *GA.*
- **Bicep / ARM / Terraform** — declarative provisioning. *GA.*
- **[[Azure Monitor]]** — query metrics, query logs (via resource-log setting). *GA today.*

## Recommended companions

- **[[Azure Virtual Network]] Private Endpoints** — Private DNS zones are their functional dependency.
- **[[Azure ExpressRoute]]** — Private Resolver enables on-prem → Private-Endpoint resolution over ExpressRoute.
- **[[Azure Front Door]]** — alias records target Front Door for apex-domain support.
- **Azure Private Link** — the broader fabric that Private Endpoints live in.

## VAR positioning

- **Private DNS is silently critical — and silently broken on roughly half of Private Endpoint deployments.** Customers deploy a Private Endpoint, test from a VM, see it work (because VM is in the same VNet as the PE), assume the job is done. When a client from a peered spoke VNet queries the service name, they get the public IP because the Private DNS zone isn't linked to the spoke. **Audit Private DNS zone linkages before declaring any Private-Endpoint rollout complete.** This is a services line item, not a sales item, but it's the thing customers will pay to fix after discovery.
- **Private Resolver is the "we need hybrid DNS" answer.** Before Private Resolver, hybrid DNS meant running at least two DNS-forwarder VMs per VNet, patching Windows DNS or BIND, handling HA, and configuring conditional forwarders on-prem. Private Resolver is the first managed service that cleanly solves this. For any customer with an ExpressRoute circuit and a hybrid estate, Private Resolver is the default path.
- **Consolidate Private DNS zones in the hub.** Don't duplicate `privatelink.blob.core.windows.net` per spoke — one zone in the hub, linked to all spokes, one update path. This is both a governance and cost win. A surprising number of enterprise customers don't apply this pattern.
- **Don't quote Azure DNS as a revenue center — quote it as a correctness enabler.** At $155/month for a typical deployment, Azure DNS isn't a margin product. But when customers have DNS misconfigurations, their Private Endpoint / Front Door / ExpressRoute deployments don't work right. Position DNS design work as part of the services engagement, not as a product line.
- **Public zones for App Service Domains = a setup convenience, not a commercial opportunity.** Microsoft's App Service Domains product auto-delegates to Azure DNS; cheap, convenient, rarely a decision point. Enterprise customers almost always already own their domains through a registrar (Network Solutions, MarkMonitor for brand defense, CSC, etc.) and manage registration externally. Azure DNS becomes authoritative DNS post-delegation.
- **Don't cross-sell Cloudflare DNS against Azure DNS lightly.** Cloudflare DNS has better pricing and global anycast breadth, but in an Azure-heavy environment the integration tax (Cloudflare as authoritative + Azure for Private Endpoints) adds configuration surface that often bites. Azure DNS Public is "good enough" for Azure-centric customers; Cloudflare DNS makes sense when the customer already has a Cloudflare relationship for edge services.
- **Competitive landscape:**
  - **AWS Route 53** — direct public-DNS analog on AWS. Customer choice follows cloud.
  - **Cloudflare DNS** — cross-cloud public DNS with strong DDoS/DNSSEC/developer tooling. Wins at customers with Cloudflare edge already.
  - **GCP Cloud DNS** — direct public-DNS analog on GCP.
  - **BIND / Microsoft DNS on-prem** — on-prem authoritative DNS. Continues to exist for AD-integrated scenarios; Private Resolver bridges to them for hybrid name resolution.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure Virtual Network]] — Private DNS zones link to VNets; PEs require them
- [[Azure Firewall]] — uses DNS for FQDN rule resolution
- [[Azure Front Door]] — alias record target for apex-domain support
- [[Azure ExpressRoute]] — Private Resolver bridges DNS across ExpressRoute circuits

## External links

- [Azure DNS documentation](https://learn.microsoft.com/en-us/azure/dns/)
- [Azure Private DNS zones](https://learn.microsoft.com/en-us/azure/dns/private-dns-overview)
- [Azure DNS Private Resolver](https://learn.microsoft.com/en-us/azure/dns/dns-private-resolver-overview)
- [Azure DNS pricing](https://azure.microsoft.com/en-us/pricing/details/dns/)
- [Private-endpoint DNS integration patterns](https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-dns)
