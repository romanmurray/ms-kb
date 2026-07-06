---
type: product
suite: Azure
category: networking
pillars: [Azure]
deployment-model: [cloud]
aliases: [AFD, Front Door, Azure Front Door Standard, Azure Front Door Premium]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure Virtual Network]]"
  - "[[Azure Firewall]]"
  - "[[Azure DNS]]"
  - "[[Azure App Service]]"
  - "[[Azure Monitor]]"
  - "[[Microsoft Defender for Cloud]]"
tags: [product, azure, networking, cdn, waf]
url: https://learn.microsoft.com/en-us/azure/frontdoor/
---

# Azure Front Door

> **Microsoft's global Layer-7 edge — CDN + WAF + L7 global load balancer + TLS termination in one service.** Runs on Microsoft's 185+-POP edge network. Two current tiers — **Standard** (CDN + basic WAF) and **Premium** (adds Private Link to origins, managed bot protection, advanced WAF rules, security reports). **Classic tier is legacy** (deprecated for new deployments; customers on Classic should plan migration). The canonical global-ingress front for internet-facing Azure workloads. Siblings that get confused with it: **Application Gateway** (regional, not global), **Traffic Manager** (DNS-based, not HTTP-proxy), **legacy Azure CDN** (static content only). Competitors: Cloudflare, Akamai, AWS CloudFront + WAF, Fastly.

## What it is

Azure Front Door is a **reverse-proxy service at Microsoft's global edge**. Customer requests land at the nearest Microsoft POP, get inspected by the WAF, terminate TLS, apply routing rules (path-based, header-based, device-type), then forward to the healthiest origin over Microsoft's private backbone. Caching happens at the POP; health probes select origins; the customer operates a single global DNS name pointing at Front Door.

### Tiers (current)

- **Standard** — CDN, global load balancing, TLS termination, DDoS protection (baseline), WAF with Microsoft-managed rulesets (OWASP, bot rules, common attacks). The default tier for most public workloads.
- **Premium** — adds **Private Link to origins** (customer's origin doesn't need a public IP — Front Door reaches it via Private Link across the Microsoft backbone), **managed bot protection**, **custom WAF rules** (rate-limit, geo-match, header-match combinations), **security report suite**, **bot-manager bot signatures**. The tier for high-value public workloads and customers who don't want origins on the public internet.
- **Classic** (retiring) — the pre-2022 Front Door and pre-2022 Azure CDN. **Hard retirement timeline**: cutoff for creating new Classic resources was **March 31, 2025**; **as of August 15, 2025**, Classic no longer accepts new domain onboarding or profile creation and **stopped issuing managed certificates** (existing certs auto-renewed before that date remained valid only until **April 14, 2026** — that grace window is now past). Front Door (classic) **service retirement: March 31, 2027**. Sibling product Azure CDN Standard from Microsoft (classic) retires **September 30, 2027**. Customers still on Classic must migrate to Standard or Premium via Microsoft's tier-migration tooling before retirement.

### What Front Door does

- **Global anycast routing** — single DNS name resolves to the nearest Microsoft POP via anycast; ~185+ POPs globally. Customer doesn't configure regions; Microsoft's backbone handles it.
- **Path-based + host-based routing** — route `/api/*` to one origin group, `/static/*` to Blob Storage, `api.contoso.com` to a different backend than `www.contoso.com`.
- **Health probes + automatic failover** — per-origin health checks; Front Door fails over within seconds when an origin becomes unhealthy.
- **TLS termination + managed certs** — Front Door-managed certs for custom domains (free, auto-renewed) or BYO certs from Key Vault.
- **Caching** — edge caching for static and cacheable dynamic content. Rule engine for cache-control overrides.
- **WAF (Web Application Firewall)** — OWASP Top 10 protection, Microsoft-managed bot rules, custom rules (Premium). Applied at the edge before requests leave the POP.
- **Rules engine** — rewrite URLs, add/modify headers, mobile-vs-desktop routing, A/B testing header injection, redirect rules — all at the edge.
- **DDoS protection** — baseline DDoS protection included (volumetric, network-level). Upgrade to DDoS Protection Standard for dedicated SLA and attack reporting.

### Integrations (status-tagged)

- **[[Azure App Service]]** — direct origin integration with managed health probes. *GA today.*
- **Azure Application Gateway** — common chain: Front Door (global, edge WAF) → Application Gateway (regional, detailed L7). Application Gateway as Front Door's origin. *GA today.*
- **Azure Load Balancer / VMSS** — Front Door → Load Balancer → backend pool. *GA today.*
- **[[Azure Virtual Network]] Private Link** — **Premium only.** Front Door Premium reaches VNet-hosted origins via Private Link without exposing the origin publicly. *GA today.*
- **Azure Blob Storage / Static Web Apps** — CDN origin for static assets. *GA today.*
- **[[Azure DNS]]** — custom domain attachment via CNAME; Front Door auto-manages TLS certs. *GA today.*
- **[[Azure Monitor]]** — access logs, WAF logs, metrics. *GA today.*
- **Microsoft Sentinel** — data connector for Front Door + WAF logs. *GA today.*
- **[[Microsoft Defender for Cloud]] Defender for APIs** — when Front Door fronts API-shaped workloads. *GA today.*

## Pricing model

Complex — the headline "routing rule hours" is rarely the biggest line; data transfer and request volume usually dominate.

### What meters

- **Routing rule hours** — ~$0.03-$0.22/hr depending on tier and base routing complexity. Standard ~$35/month baseline; Premium ~$330/month baseline.
- **Data transfer out** — per-GB tiered by region; typical $0.08-$0.17/GB across major regions. **The largest line item for most customers.**
- **Requests** — per 10,000 requests. Varies by tier.
- **WAF policy** — per policy + per request evaluated. Premium managed rulesets cost extra.
- **Private Link (Premium)** — per endpoint-hour + per GB processed.
- **Custom domain + managed TLS cert** — free for certs issued by Front Door's managed cert authority; BYO certs from Key Vault incur Key Vault costs only.

### Commercial levers

- **Caching reduces origin egress** — Front Door cache hits serve from the POP without billing origin-to-POP egress. For static and cacheable content, caching can cut data-transfer cost dramatically. Set appropriate cache TTLs and cache-control headers.
- **Premium's Private Link vs public origins** — Premium private-link endpoints cost extra but eliminate the need for public IPs on origins (which have their own security + governance benefits). The TCO math depends on how many origins exist; for small deployments Standard + public origin + IP allowlist is cheaper.
- **No Reservations, no Savings Plan** — not reservable or covered by compute Savings Plan. Cost optimization lever is tier-selection, cache-hit ratio, and traffic patterns.
- **Rule engine cost** — complex rule engines add per-request evaluation cost. For simple routing, keep the rule count low.
- **Consolidate WAF policies** — one WAF policy attached to multiple routes is cheaper than per-route WAF policies. Design WAF policies at the appropriate grouping level.

### Sizing estimates

A Standard-tier Front Door with moderate traffic (100 GB/month egress, 5M requests) runs ~$50-100/month before WAF. A Premium-tier Front Door with similar traffic + managed WAF ruleset runs ~$400-600/month. Very high-volume public workloads (TBs of egress) can exceed $5,000/month. **Data transfer volume is the dominant variable** — model egress by content type and cache-hit expectations before quoting. TODO: Front Door sizing worksheet separating cacheable vs non-cacheable traffic.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure Front Door** (this note) | Global L7 reverse proxy + CDN + WAF at Microsoft's edge | Application Gateway / Traffic Manager / legacy CDN | Global, edge-terminated, full-request proxy. Anycast DNS; single entry point for global traffic. |
| **Application Gateway** | Regional L7 HTTP load balancer with optional WAF | Front Door | **Regional**, not global. Deploys inside a specific VNet in a specific region. Path-based routing, SSL termination, WAF — similar feature set to Front Door but scoped to one region. Often used as a Front Door origin (chain pattern: Front Door → App Gateway → workload) for customers who need both global edge AND regional L7 policy. |
| **Traffic Manager** | DNS-based global load balancing | Front Door | **DNS-layer**, not HTTP-proxy. Returns different IPs to clients based on proximity, priority, or weighted routing; clients then connect directly. No content caching, no TLS termination, no WAF. Simpler and cheaper than Front Door but can't proxy traffic. Use Traffic Manager when customers need global DNS-based failover without HTTP inspection. |
| **Azure Load Balancer** | L4 regional TCP/UDP load balancer | Front Door / App Gateway | L4 only (no HTTP awareness). Regional. Used internally between Azure tiers or in front of VM-based workloads. |
| **Azure CDN (classic / Akamai / Verizon)** | Legacy CDN services | Front Door | **Retiring.** CDN Standard from Microsoft (classic) retires **September 30, 2027**; the Akamai and Verizon variants were retired earlier. Microsoft is consolidating into Front Door Standard / Premium; customers must migrate before the retirement date. |
| **Azure Front Door (Classic)** | The pre-2022 Front Door before the tier restructure | Front Door Standard / Premium | **Retires March 31, 2027.** Stopped accepting new resources / domains / managed certs as of August 15, 2025. New features only ship on Standard / Premium. |
| **Cloudflare / Akamai / Fastly / AWS CloudFront** | Third-party / competitor edge services | Front Door | Direct competitors. Choice often follows the broader cloud strategy (AWS customers on CloudFront, Microsoft-shop on Front Door); customers with multi-cloud or vendor-neutral edge preferences often pick Cloudflare for cross-cloud consistency. |

**Rule of thumb:** Front Door for global HTTP/S ingress and CDN. Application Gateway inside a region when regional L7 is needed (or chained behind Front Door). Traffic Manager only for DNS-based scenarios (no proxy needed). Load Balancer for L4 TCP/UDP. Don't deploy Azure CDN Classic for new workloads.

## Where it surfaces

- **Azure portal** → Front Door and CDN profiles / Endpoints / Routes / Security policies. *GA.*
- **Azure CLI** — `az afd` (AFD v2 / Standard/Premium). *GA.*
- **Bicep / ARM / Terraform** — declarative provisioning (`Microsoft.Cdn/profiles`). *GA.*
- **[[Azure Monitor]] Log Analytics** — access logs, WAF logs, rule-engine logs. *GA today.*
- **Microsoft Sentinel** — data connector + analytic rules. *GA today.*
- **[[Microsoft Defender for Cloud]] Defender for APIs** — integration when Front Door fronts API workloads. *GA today.*

## Recommended companions

- **[[Azure App Service]] / Application Gateway / VMSS** — origin services behind Front Door.
- **[[Azure DNS]]** — CNAME custom domain to Front Door; optional apex-domain alias records.
- **[[Azure Monitor]] + Log Analytics** — access + WAF + rule-engine logs. Required for any compliance or incident-response story.
- **Microsoft Sentinel** — WAF log correlation with other security telemetry.
- **Azure Key Vault** — BYO TLS certificates.
- **[[Microsoft Defender for Cloud]] Defender for APIs** — when Front Door fronts APIs, pair for API-specific threat detection.
- **[[Azure Firewall]]** — complementary, not substitute. Front Door protects ingress; Azure Firewall protects egress and east-west.

## VAR positioning

- **Front Door Premium + Private Link origins is the "we don't want public IPs on our workloads" answer.** Many customers' security teams ban public IPs on origin services. Front Door Standard requires public origins with IP allowlists (manageable but imperfect); Premium's Private Link lets origins stay fully private and only reachable via Front Door. Quote Premium when the customer's security posture explicitly requires no public origin IPs.
- **Front Door + Application Gateway is the standard enterprise chain for regulated workloads.** Front Door at the edge (global, WAF, CDN, anycast); Application Gateway inside the region (regional WAF, detailed L7 rules, internal routing to backends). Seems like duplication but serves different purposes — edge defense vs regional L7 policy + VNet-internal load balancing. Customers with strict ingress controls use both.
- **Don't sell Front Door to customers who only serve one region.** For a single-region workload, Application Gateway alone is simpler and cheaper. Front Door's value is global edge presence and global anycast — if traffic only originates from one region, that value is muted. Front Door also makes sense for single-region workloads when **CDN caching** is the primary need (static content, web app assets).
- **WAF tuning is a services engagement.** Out-of-box managed rulesets generate false positives on real applications. Customers deploying WAF for the first time frequently hit 100-500 false-positive rules that need excepting; this is 20-80 hours of tuning work. Quote WAF engineering hours on top of the WAF license cost when scoping the deal.
- **Classic migration is a services engagement.** Customers on Azure Front Door Classic or Azure CDN Classic need to migrate to Standard / Premium. Microsoft provides migration tooling but the WAF policy migration, rule engine translation, and origin reconfiguration are non-trivial. Budget 40-120 hours depending on complexity.
- **Front Door caching can offset origin egress cost — model both.** For static-heavy or cacheable-API workloads, Front Door cache hits serve from POP without billing origin egress. At high traffic volumes this is material. Don't quote Front Door egress cost in isolation — model cache-hit ratio and the offsetting origin-egress savings.
- **Bot management is Premium-only and a specific purchase driver.** Customers with bot-attack exposure (ticket-scalpers targeting e-commerce, credential-stuffing on login flows, inventory-scraping on competitive markets) need Premium's managed bot protection. Quote Premium specifically for this use case; Standard's managed bot rules are basic.
- **Competitive landscape:**
  - **Cloudflare** — the dominant multi-cloud edge service; excellent developer experience, aggressive pricing, broad POP footprint (310+). Wins at customers who value multi-cloud neutrality or Cloudflare's specific features (Workers, R2, Turnstile). Loses on Azure-native integration depth (Entra, Defender for Cloud attach path, Private Link to Azure origins).
  - **Akamai** — enterprise incumbent with the deepest POP footprint and the most mature advanced-bot / anti-fraud products. Wins at large enterprises with existing Akamai relationships; loses on ops complexity and pricing for mid-market.
  - **AWS CloudFront + WAF + Global Accelerator** — AWS-native stack. Wins in AWS-shop accounts; loses on Azure integration. Feature-complete and well-priced.
  - **Fastly** — developer-focused edge with programmable VCL / Compute@Edge. Wins at customers who treat the edge as application logic (personalization, A/B, edge computation). Niche vs Front Door.
  - **Google Cloud CDN + Load Balancing + Cloud Armor** — GCP-native stack. GCP's global anycast load balancer is excellent; lose on Microsoft integration.
  - **Application Gateway alone (regional-only pattern)** — for single-region workloads, App Gateway replaces Front Door at lower cost. Not a competitor but a design alternative.
- **Positioning vs those competitors:** Front Door's wins are **tenant-native Entra integration** (Conditional Access on admin; RBAC on policy management), **Premium Private Link to Azure origins** (no public-IP origin needed — Cloudflare / Akamai / CloudFront all require some form of public tunnel back to origins, which is a security posture gap), **Defender for APIs integration** (API-aware threat detection attach without extra wiring), and **pricing transparency** on most SKUs. **Where Front Door loses:** Cloudflare's developer experience + ecosystem (Workers, Pages, R2), Akamai's enterprise maturity + bot-fraud depth at the very high end, Fastly's edge programmability, and multi-cloud neutrality that all third-party edges provide.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure Virtual Network]] — origin networks; Premium's Private Link reaches VNet origins
- [[Azure Firewall]] — complementary egress filter; Front Door handles ingress
- [[Azure DNS]] — custom domain CNAME to Front Door
- [[Azure App Service]] — most common origin service
- [[Azure Monitor]] — log destination for access / WAF / rule-engine logs
- [[Microsoft Defender for Cloud]] — Defender for APIs integration when fronting APIs

## External links

- [Azure Front Door documentation](https://learn.microsoft.com/en-us/azure/frontdoor/)
- [Front Door tier comparison (Standard vs Premium vs Classic)](https://learn.microsoft.com/en-us/azure/frontdoor/standard-premium/tier-comparison)
- [Migrate from Azure Front Door (classic) to Standard/Premium](https://learn.microsoft.com/en-us/azure/frontdoor/tier-migration)
- [Azure Front Door pricing](https://azure.microsoft.com/en-us/pricing/details/frontdoor/)
- [Web Application Firewall (WAF) for Front Door](https://learn.microsoft.com/en-us/azure/web-application-firewall/afds/afds-overview)
