---
type: license
suite: Server
sku-family: Visual Studio
price-usd: 1199.00
billing: per-user-annual-subscription
seat-cap: per-named-user
aliases: [MSDN, MSDN Platform, MSDN Platforms Subscription, MSDN OS]
step-up:
  - "[[Visual Studio Professional]]"
best-for-roles:
  - "[[IT Administrator]]"
tags: [license, server, dev-test, msdn, no-ide]
url: https://visualstudio.microsoft.com/subscriptions/
---

# MSDN Platforms

> **The non-developer Visual Studio Subscription** — grants **non-production-use rights to virtually all Microsoft platform software** ([[Windows Server]], [[SQL Server]] Standard, [[SharePoint Server]], [[Exchange Server]], Project, Visio, Dynamics 365 dev environments, etc.) for sysadmins, IT pros, ops engineers, and infrastructure-team members who need licensed lab environments **but do not need a Visual Studio IDE**. **Approximate VL pricing ~$1,199 first year / ~$799 renewal** per user / year — Microsoft no longer publishes MSDN Platforms pricing on the headline page but the SKU remains available through Volume Licensing channels (EA, MCA-E, CSP). **No IDE included** — this is the discriminator vs [[Visual Studio Professional]]. The legacy "MSDN" branding is what most customers still call this entire category of subscriptions; in Microsoft's current taxonomy it's officially "Visual Studio Subscription — MSDN Platforms" but everyone says "MSDN."

**Price:** ~$1,199 USD MSRP first year / ~$799 USD renewal per user / year — **historical Volume Licensing reference**; **Microsoft removed MSDN Platforms from the headline pricing page**. Verify current VL pricing via the licensing data sheet at quote time. Pricing varies by program (EA, MCA-E, CSP, Open Value).
**No cloud monthly option** — MSDN Platforms is annual-subscription only.
**Per-user math:** Annual is per **named user**, not per device. One subscriber can install dev/test software on multiple personal lab machines. Renewal pricing requires **continuous renewal**.
**What's bundled:**
- **Dev/test software downloads** — non-production-use rights to: Windows / Windows Server (Standard or Datacenter, current + prior versions), **SQL Server Standard**, SharePoint Server, Exchange Server, Skype for Business Server, Project, Visio, Microsoft 365 Apps for Enterprise (developer subscription), Microsoft 365 Developer Account (E5 dev tenant), BizTalk Server, Dynamics 365 dev environments, and other Microsoft platform products. **Personal to the subscriber**; not transferable.
- **Reduced Azure credit** — smaller monthly Azure credit than Pro ($50/month) or Enterprise ($150/month); verify current allocation in subscriber portal.
- **Discounted Azure dev/test pricing** — reduced rates on select Azure services for non-production workloads.
- **Microsoft 365 Developer Account** — personal M365 E5 instance for development / lab testing; separate from production tenant.
- **Selected partner training** — reduced partner-provided training benefits relative to Pro / Enterprise.
- **1 Microsoft Pro Support incident** per year (verify; partner support varies).

**What is NOT included:**
- ❌ **No Visual Studio IDE.** This is the defining discriminator of MSDN Platforms. Customers who need to write code should be on [[Visual Studio Professional|Pro]] or [[Visual Studio Enterprise|Enterprise]] instead.
- ❌ **No Azure DevOps Basic entitlement** — MSDN Platforms does not bundle ADO user licenses (Pro and Enterprise do).
- ❌ **No Azure DevOps Test Plans.**
- ❌ **No Power BI Pro** included.
- ❌ **No SQL Server Enterprise dev/test rights** (Standard tier only).

**Channels:** CSP/NCE, MPSA, EA (+EAS, SCE), OVOVS. **NOT in MCA Product Terms — VL-only.** No Microsoft Store / Web Direct path, no cloud monthly. **Not actively marketed on the consumer pricing page** (https://visualstudio.microsoft.com/vs/pricing/) but **still listed as an available subscription on the subscriptions page** (https://visualstudio.microsoft.com/subscriptions/).
**Cross-agreement notes:** **MSDN Platforms** appears in EAEASSCE T125R2 ("Additional Product, Server and Tools Product"), MPSA T145R2, and OVOVS T138R3 ("Open Minimum, Non-Organization Wide in Open Value") Availability tables (Product Terms April 13, 2026). EAEASSCE classifies MSDN Platforms as a "Server and Tools Product" — SCE-eligible alongside Enterprise Subscription. **NOT in MCA Product Terms.** Note Product Terms includes a recurring "Internet-based Features (except MSDN Platforms)" carve-out across all four channels — MSDN Platforms is the lone subscription excluded from standard codec/internet-feature notices.

## VAR positioning

- **MSDN Platforms is the IT-pro / sysadmin lifeline.** The single best procurement path for an infrastructure team that needs licensed [[Windows Server]] / [[SQL Server]] / [[SharePoint Server]] / [[Exchange Server]] installs **for lab environments, staging hosts, training rigs, or proof-of-concept builds** — without paying for IDEs that sysadmins won't use. ~$1,199 first-year / ~$799 renewal per IT-pro is dramatically cheaper than buying the underlying dev/test entitlements separately. **Quote MSDN Platforms whenever the customer has more sysadmins than developers and a real lab-environment need.**
- **The defining trade-off: no IDE.** [[Visual Studio Professional|Pro]] grants the same dev/test software entitlements **plus** the Visual Studio IDE plus Azure DevOps Basic plus a $50/month Azure credit, at roughly the same price (~$1,199 first / ~$799 renewal). **Why not just always buy Pro?** Because for **infrastructure-team members who definitively will not write code**, the IDE entitlement is unused value, and Pro's marketing positioning (developer-focused) often makes IT-procurement teams uncomfortable assigning Pro seats to non-developers. **MSDN Platforms is the IT-procurement-friendly answer for non-developer dev/test needs**.
- **MSDN Platforms is quietly de-prioritized but still actively sold.** Microsoft removed MSDN Platforms from the [headline pricing page](https://visualstudio.microsoft.com/vs/pricing/) — the SKU is now Volume-Licensing-only with no consumer marketing. **This doesn't mean it's retired**; it means Microsoft sellers default to pushing Pro or Enterprise instead. **Don't let "Microsoft no longer markets it" mean "no longer fits the customer."**
- **The legacy "MSDN" branding still drives customer conversations.** Customers say **"we have MSDN subscriptions"** and may mean **MSDN Platforms** (sysadmins / IT pros), **legacy MSDN Subscription with Visual Studio** (rebranded to Visual Studio Pro / Enterprise / Test Pro long ago), or **just "developer subscriptions" generically**. **Diagnose what the customer actually has before quoting** — translate "MSDN" to the modern SKU (MSDN Platforms vs Visual Studio Pro / Enterprise / Test Pro) before pricing.
- **Use case: lab / training / staging environments.** A 50-person IT operations team building a [[Active Directory|domain-joined]] Windows Server / SQL Server lab to validate [[Microsoft Configuration Manager]] patching procedures, [[SharePoint Server]] migration paths, or [[Exchange Server]] hybrid configurations needs **licensed software** for the lab. Buying production [[Windows Server Standard|Windows Server]] / [[SQL Server Standard|SQL Server]] licenses for a non-production lab is wasteful; **MSDN Platforms grants the same dev/test rights as the developer subscriptions**, scoped to the named IT-pro subscriber. ~$1,199 / year per IT-pro covers their entire lab.
- **Use case: pre-production validation hosts.** Infrastructure teams responsible for validating Microsoft platform updates ([[Windows Server]] CU, [[SQL Server]] CU, [[Exchange Server]] cumulative updates) before production rollout need lab installs of every platform product they manage. **MSDN Platforms is purpose-built for this** — the dev/test entitlement covers all the platform products in one subscription per IT-pro.
- **The math: MSDN Platforms vs separately-licensed dev/test.** A single Windows Server Standard dev/test license + SQL Server Standard dev/test license + SharePoint Server dev/test would individually exceed $1,200 / year if licensed separately (when separate dev/test licensing is even available — most platform products only sell dev/test rights through subscription bundling). **MSDN Platforms is the only realistic path** for an IT-pro to legally run lab installs of the full Microsoft Server stack.
- **MSDN Platforms vs [[Visual Studio Professional|Pro]] for IT pros: Pro often wins on small price differential.** At approximately the same renewal price (~$799 / year for both), **Pro's additional bundling** (IDE, ADO Basic, $50/month Azure credit) often makes it the better deal **even for IT pros** — assuming the customer doesn't object to assigning developer-branded subscriptions to non-developer roles. **Quote both options and let the customer pick** based on their procurement / cultural preferences. Some shops insist on MSDN Platforms for non-developer roles for clean role-based licensing; others happily put everyone on Pro.
- **No cloud monthly option is a real constraint.** Pro and Enterprise have cloud monthly subscriptions for OPEX-mandate environments; **MSDN Platforms does not**. Customers wanting per-month OPEX billing for an IT-pro lab subscription have no MSDN-Platforms equivalent — they'd need to put the IT pro on Pro cloud monthly (which excludes most dev/test software, defeating the purpose).
- **No Azure DevOps Basic entitlement.** Customers running [[Azure DevOps]] for IT-ops automation (PowerShell DSC repos, Pipelines for infrastructure-as-code) need **separate ADO user licenses for IT-pros on MSDN Platforms** — Pro / Enterprise bundle ADO Basic, but MSDN Platforms does not. ADO user licenses are $6/user/month standalone — meaningful add-on cost if the IT-ops team is ADO-active.
- **What [[Visual Studio Professional|Pro]] gets you (vs MSDN Platforms).** **The Visual Studio IDE itself**, plus **Azure DevOps Basic** entitlement, plus a **$50/month Azure credit** (vs MSDN Platforms' reduced credit), plus 2 Pro Support incidents (vs 1 on MSDN Platforms). At roughly the same renewal price, **Pro is the better deal for any subscriber who might write a script or use ADO**. MSDN Platforms wins specifically for infrastructure-team members who definitively will not.
- **Competitive landscape:** there is **no direct competitor** to MSDN Platforms — the dev/test entitlement to the entire Microsoft platform stack is unique to Visual Studio Subscriptions. The realistic alternative is **separate per-product dev/test licensing** (where available) or **production licensing for non-production use** (wasteful). **The lock-in is the breadth of platform-product entitlements, not the IDE**.

## Step-up paths

- ⬆ [[Visual Studio Professional]] — when the IT-pro starts writing code or needs the Visual Studio IDE / Azure DevOps Basic / larger Azure credit. **Roughly the same price**, so the step-up is more about cultural / procurement fit than economics. Pro is the better deal for any subscriber who could plausibly use the IDE.

## Compatible add-ons

- (none typical for MSDN Platforms — the SKU is intentionally narrow; customers extending dev/test capabilities typically step up to [[Visual Studio Professional|Pro]] rather than attaching add-ons)

## Includes (products)

- (none in `includes-products:` frontmatter — MSDN Platforms grants **dev/test rights** to platform products, which are non-production entitlements rather than full product inclusions. The dev/test bundle is documented in the prose below.)

## Includes (key benefits)

- **Dev/test software downloads** — non-production-use rights to: Windows (current + prior versions), Windows Server (Standard or Datacenter, current + prior versions), **SQL Server Standard**, SharePoint Server, Exchange Server, Skype for Business Server, Project, Visio, Microsoft 365 Apps for Enterprise (developer subscription), BizTalk Server, Dynamics 365 dev environments, and additional platform products. **Personal to the subscriber**; not transferable.
- **Microsoft 365 Developer Account** — personal M365 E5 instance for development / lab testing.
- **Reduced Azure credit** — smaller monthly Azure credit than Pro ($50/month) or Enterprise ($150/month); verify current allocation in the subscriber portal.
- **Discounted Azure dev/test pricing** — reduced rates on select Azure services for non-production workloads.
- **Selected partner training** — reduced partner-provided training benefits.
- **1 Microsoft Pro Support incident per year** (verify current allocation).

### MSDN Platforms ceilings (vs [[Visual Studio Professional|Pro]])

- **No Visual Studio IDE included.** This is the defining discriminator.
- **No Azure DevOps Basic entitlement** — separately license ADO user licenses for IT-pros who need ADO access.
- **No Azure DevOps Test Plans.**
- **No Power BI Pro included.**
- **SQL Server Standard dev/test only** — no SQL Enterprise dev/test rights (Enterprise tier).
- **Reduced Azure credit** vs Pro's $50/month.
- **1 Pro Support incident per year** (vs 2 on Pro).
- **No cloud monthly subscription option.**

## Best for

- Roles: [[IT Administrator]], infrastructure / ops engineers, sysadmins, deployment engineers
- Workload patterns: lab / training / staging environment licensing, pre-production validation hosts, [[Microsoft Configuration Manager]] / [[Microsoft Intune]] migration testing, [[Active Directory]] forest design validation, [[SharePoint Server]] / [[Exchange Server]] hybrid configuration testing, [[SQL Server]] patching procedure validation.
- Customer profiles: Microsoft-shop enterprises with substantial dedicated infrastructure / IT-ops teams, regulated-industry shops needing fully-licensed lab environments, customers with role-based licensing standards that separate developer subscriptions from infrastructure subscriptions, organizations validating major platform releases ([[Windows Server]] / [[SQL Server]] / [[Exchange Server]] / [[SharePoint Server]] cumulative updates) before production rollout.

## External links

- [Visual Studio subscriptions and benefits](https://visualstudio.microsoft.com/subscriptions/)
- [Visual Studio pricing (no longer lists MSDN Platforms on headline)](https://visualstudio.microsoft.com/vs/pricing/)
- [Visual Studio Subscriptions documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/visualstudio/subscriptions/)
- [Available software downloads for subscribers (Microsoft Learn)](https://learn.microsoft.com/en-us/visualstudio/subscriptions/product-availability)
- [Visual Studio subscriber portal](https://my.visualstudio.com/)
- [Visual Studio Subscriptions admin portal](https://manage.visualstudio.com/)
