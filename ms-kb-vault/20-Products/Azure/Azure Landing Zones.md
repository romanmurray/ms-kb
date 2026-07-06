---
type: architecture
suite: Azure
category: governance
pillars: [Azure]
deployment-model: [cloud]
aliases: [ALZ, Azure Landing Zones, Enterprise-Scale Landing Zone, ESLZ, CAF Landing Zone]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure Virtual Network]]"
  - "[[Azure Firewall]]"
  - "[[Azure Front Door]]"
  - "[[Azure Monitor]]"
  - "[[Azure Arc]]"
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Defender for Cloud]]"
uses-products:
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Azure Monitor]]"
  - "[[Azure Firewall]]"
  - "[[Azure Virtual Network]]"
  - "[[Azure Arc]]"
tags: [architecture, azure, governance, caf]
url: https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/
---

# Azure Landing Zones

> **Microsoft's prescriptive starting design for an Azure tenant — subscription topology, networking, identity, governance, security baseline, and operations baked into a deployable reference.** Part of the **Cloud Adoption Framework (CAF) "Ready" methodology**. Comes in two flavors — **platform landing zones** (the shared services every workload depends on: identity, connectivity, management) and **application landing zones** (the workload-specific subscriptions that consume those shared services). Microsoft ships the **Azure Landing Zones (ALZ) accelerator** as Bicep, Terraform, and ARM templates that deploy the management group hierarchy, default Azure Policy assignments, hub-spoke or Virtual WAN networking, and the core platform subscriptions in hours rather than months. The single most common Azure-architecture starting point for enterprise customers; "are you on a landing zone?" is a question Microsoft account teams ask on every enterprise Azure conversation.

## What it is

Azure Landing Zones are the **environment** Microsoft recommends every Azure tenant build before deploying production workloads. Rather than letting subscriptions, policies, and networking grow ad-hoc, the landing zone defines a **scalable, repeatable, governed foundation** so every subsequent workload lands somewhere consistent.

The reference is part of the **Cloud Adoption Framework (CAF) Ready methodology**, alongside CAF's Strategy / Plan / Adopt / Govern / Manage / Secure pillars. "Landing zone" specifically means the destination for workloads — the management groups, subscriptions, networking, and identity that workloads "land in."

### Two scopes

- **Platform landing zone** — the shared-services foundation: identity (Entra tenant + tenant-root management group), connectivity (hub VNet or Virtual WAN, ExpressRoute / VPN, [[Azure DNS]] Private Resolver, [[Azure Firewall]]), management (Log Analytics workspace, Automation account, [[Microsoft Defender for Cloud]] enablement), and the management-group hierarchy itself. **Built once per tenant.**
- **Application landing zone** — workload-specific subscriptions that consume the platform's shared services. Each major workload, business unit, or environment (prod/non-prod) lands in its own application landing-zone subscription with policy inheritance from the platform.

### Conceptual architecture (management group hierarchy)

The CAF reference hierarchy under Tenant Root:

- **Platform** management group → Identity / Management / Connectivity subscriptions (shared services)
- **Landing Zones** management group → Corp / Online application landing-zone subscriptions (Corp = internally-routed via hub; Online = direct internet ingress)
- **Sandbox** management group → time-boxed exploratory subscriptions
- **Decommissioned** management group → subscriptions queued for deletion

Each level has a default Azure Policy initiative assigned (security baseline, tagging, allowed regions, allowed SKUs, monitoring enablement) so workloads inherit guardrails by virtue of where they land.

### What the ALZ accelerator deploys

The **Azure Landing Zones accelerator** (Microsoft-published Bicep, Terraform, and portal-driven deployment) provisions:

- **Management-group hierarchy** matching the CAF reference (Platform / Landing Zones / Sandbox / Decommissioned).
- **Platform subscriptions** — Identity, Management, Connectivity (and optional Sandbox).
- **Default Azure Policy assignments** — ~150 built-in policies covering monitoring, networking, identity, security baselines, allowed locations, allowed VM SKUs, [[Microsoft Defender for Cloud]] enablement.
- **Hub-spoke networking OR Virtual WAN topology** — customer choice at deploy time. Hub VNet with [[Azure Firewall]], optional [[Azure Front Door]] for ingress, [[Azure ExpressRoute]] / VPN gateway. Virtual WAN as the alternative for global / multi-region tenants.
- **Centralized logging** — single Log Analytics workspace in the Management subscription; [[Azure Monitor]] Diagnostic Settings policies to route every resource's logs there.
- **Identity baseline** — Entra Connect / Cloud Sync if hybrid; baseline RBAC role assignments.
- **Defender for Cloud enablement** across all in-scope subscriptions with default plan choices configurable.

Deployment time: ~1-3 hours via portal accelerator or IaC; ~1-3 weeks of customization-and-handoff work for an enterprise rollout (policy tuning, custom RBAC, network address-space planning, ExpressRoute integration).

### Variants and accelerators

- **Enterprise-Scale Landing Zone (ESLZ)** — the original 2020 reference; "ALZ" effectively replaced this naming but the architecture is the same lineage.
- **ALZ Bicep / ALZ Terraform / ALZ Portal accelerator** — three deployment paths to the same architecture. Bicep is Microsoft-canonical; Terraform is community-maintained but officially supported.
- **Sovereign Landing Zone (SLZ)** — variant with sovereignty-specific policies for regulated / government customers; layered on top of standard ALZ.
- **Azure Local landing zones** — extension reference for [[Azure Local]] / Azure Stack HCI deployments connected through [[Azure Arc]].
- **AVD landing zone** — workload-specific reference for [[Azure Virtual Desktop]] deployments inside an ALZ tenant.

### Integrations (status-tagged)

- **[[Microsoft Entra ID]]** — tenant identity, baseline RBAC, Conditional Access scope. *GA today.*
- **Azure Policy + Initiatives** — the policy engine; ALZ ships ~150 default assignments. *GA today.*
- **[[Azure Monitor]] + Log Analytics** — centralized logging workspace deployed in Management subscription. *GA today.*
- **[[Microsoft Defender for Cloud]]** — auto-enabled on all platform + landing-zone subscriptions. *GA today.*
- **[[Azure Virtual Network]] / [[Azure Firewall]]** — hub VNet topology with Firewall as default egress filter. *GA today.*
- **Virtual WAN** — alternative networking topology for global tenants. *GA today.*
- **[[Azure Arc]]** — non-Azure resources project into the same management-group hierarchy and inherit ALZ policy. *GA today.*

## Where it surfaces

- **CAF Ready documentation hub** — `learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/`
- **Azure portal Landing Zone accelerator** — deployable via the Azure portal under "Deploy a landing zone."
- **GitHub `Azure/ALZ-Bicep`** — canonical Bicep modules.
- **GitHub `Azure/terraform-azurerm-caf-enterprise-scale`** — Terraform reference module (community-maintained, Microsoft-endorsed).
- **Azure Verified Modules (AVM)** — newer module library that ALZ is migrating toward for component reusability.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Microsoft Entra ID]] — identity foundation
- [[Azure Virtual Network]] — hub-spoke or Virtual WAN topology
- [[Azure Firewall]] — default egress filter in hub
- [[Azure Front Door]] — typical ingress pattern for "Online" application landing zones
- [[Azure Monitor]] — centralized logging workspace
- [[Azure Arc]] — extends ALZ governance to non-Azure resources
- [[Microsoft Defender for Cloud]] — security posture across the landing-zone hierarchy

## External links

- [Cloud Adoption Framework: Azure Landing Zones](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/)
- [Landing Zone conceptual architecture](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/enterprise-scale/architecture)
- [Azure Landing Zones accelerator (portal)](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/install-landing-zone)
- [ALZ Bicep on GitHub](https://github.com/Azure/ALZ-Bicep)
- [Terraform CAF Enterprise-Scale module](https://github.com/Azure/terraform-azurerm-caf-enterprise-scale)
- [Sovereign Landing Zone overview](https://learn.microsoft.com/en-us/industry/sovereignty/sovereign-landing-zone)
