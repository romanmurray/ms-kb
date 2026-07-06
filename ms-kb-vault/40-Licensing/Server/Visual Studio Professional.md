---
type: license
suite: Server
sku-family: Visual Studio
price-usd: 1199.00
billing: per-user-annual-subscription
seat-cap: per-named-user
aliases: [VS Pro, VS Professional, Visual Studio Pro, Visual Studio Professional Subscription, VS Pro Standard]
compatible-addons:
  - "[[GitHub Copilot]]"
  - "[[GitHub Enterprise]]"
step-up:
  - "[[Visual Studio Enterprise]]"
best-for-roles:
  - "[[Developer]]"
includes-products:
  - "[[Visual Studio]]"
  - "[[Azure DevOps]]"
tags: [license, server, developer-tools, visual-studio]
url: https://visualstudio.microsoft.com/vs/pricing/
---

# Visual Studio Professional

> Entry-tier [[Visual Studio]] subscription for individual professional developers, .NET / C++ shops, and small teams. **First-year MSRP $1,199 / user / year** ($99.99 / month equivalent), **$799 / user / year on renewal**; **$45 / user / month** as a cloud monthly subscription with reduced benefits. Includes the **Professional IDE** (full debugger, profiler, designers, Solution Explorer, Test Explorer, GitHub integration), **Azure DevOps Basic** entitlement, **$50 / month Azure credit**, **non-production-use rights to Microsoft platform software** (Windows, Windows Server, SQL Server Standard, Office, etc.), partner training (Pluralsight, CODE Magazine), and 2 Microsoft Pro Support incidents. Step up to [[Visual Studio Enterprise]] for advanced debugging / profiling / architecture tools, Azure DevOps Test Plans, SQL Server Enterprise dev/test rights, Power BI Pro, and a $150 / month Azure credit.

**Price:** $1,199 USD MSRP first year / **$799 USD renewal** per user / year — Volume Licensing Open NL ERP reference; pricing varies by program (EA, MCA-E, CSP, Open Value).
**Cloud monthly:** **$45 / user / month** via [Visual Studio Marketplace](https://marketplace.visualstudio.com/subscriptions) or CSP — **excludes dev/test software downloads, partner-provided benefits, and most subscriber Azure credit**. Cloud monthly is IDE-plus-minimal-benefits only.
**Per-user math:** Annual is per **named user**, not per device — one subscriber can install on multiple personal machines. Renewal pricing requires **continuous renewal**; lapsing and re-purchasing returns the customer to first-year pricing. **Track renewal eligibility carefully** — a single missed renewal cycle is a $400 / user / year overcharge.
**What's bundled:**
- **Visual Studio Professional IDE** — Windows desktop IDE; .NET / C++ / Python / Node.js / ASP.NET / Azure / Unity workloads.
- **Azure DevOps Basic** — Boards, Repos, Pipelines, Artifacts at the per-user-license level. **Don't double-quote ADO user licenses** for VS Pro subscribers.
- **$50 / month Azure credit** — monthly grant, **does not roll over**. Tied to the developer's personal Azure subscription. Best used for sandbox / dev/test deployments.
- **Dev/test software downloads** — non-production-use rights to: Windows / Windows Server, **SQL Server Standard**, Office / Microsoft 365 Apps for Enterprise (developer subscription), Microsoft 365 Developer Account (E5 dev tenant), SharePoint, Project / Visio, and other platform products. Personal to the subscriber; not transferable.
- **2 Microsoft Pro Support incidents** per year for technical issues with Microsoft products (separate from VS install support).
- **Partner-provided training** — Pluralsight (3 months), CODE Magazine, Cloud Academy, Dometrain, DevForge — durations vary by partner; not all renew with the subscription.
**Channels:** CSP/NCE, MPSA, EA (+EAS, SCE), OVOVS; Visual Studio Marketplace (cloud monthly); Microsoft Store / Web Direct (perpetual VS Pro 2026 IDE standalone $499 only — separate from the subscription SKU).
**Cross-agreement notes:** Visual Studio **Professional Subscription** is listed in EAEASSCE / MPSA / OVOVS Availability tables (Product Terms April 13, 2026) but is **NOT in MCA Product Terms** — VS Subscriptions remain a Volume-Licensing-anchored SKU even though CSP partners resell under the MCA framework. The **perpetual VS Professional 2026 IDE** ($499 one-time, listed at MCA T5R1 with start 11/25) is the only Visual Studio item directly in MCA — distinct from the annual Subscription. The bundled **Visual Studio Professional with GitHub Enterprise (User SL)** combined SKU is in EAEASSCE T297R3 alongside the Enterprise variant, available in EA / MPSA — verify channel coverage at quote time.
**Lifecycle alignment with [[Visual Studio]]:** VS 2022 (Fixed Lifecycle) **mainstream support ends Jan 12, 2027**, extended security-only through **Jan 13, 2032**. VS 2026 (Modern Lifecycle) **GA Nov 11, 2025**; retirement **Nov 9, 2027** (2-year support window). Pro qualifies for LTSC channel servicing on VS 2022 (versions 17.x LTSC builds with ~18-month support each).

## VAR positioning

- **Pro is the right answer for most line-of-business developers.** [[Visual Studio Enterprise|Enterprise]] is **5× the first-year price** ($5,999 vs $1,199) and **3.2× the renewal** ($2,569 vs $799). The discriminators that justify Enterprise are specific: IntelliTrace / snapshot debugging, advanced profiling, architecture / dependency tools, Azure DevOps Test Plans, SQL Server Enterprise dev/test rights, Power BI Pro inclusion, $150/month Azure credit. **For a typical .NET LOB app developer, Pro is the right answer** — Enterprise is the most-overquoted Visual Studio decision on Microsoft-shop deals.
- **Renewal pricing is the lock-in lever.** $1,199 first year / $799 renewal — **a 3-year hold ($1,199 + $799 + $799 = $2,797) is dramatically cheaper than two stop-start single-year purchases ($1,199 + $1,199 = $2,398 for 2 years vs $2,797 for 3 years).** Continuous renewal is rewarded; lapses are punished. **Track renewal eligibility carefully** — a single missed renewal returns the customer to first-year pricing.
- **The dev/test software entitlement is the hidden value.** A 50-developer team buying [[Windows Server]] / [[SQL Server]] / [[SharePoint Server]] dev licenses separately would burn six figures in shelfware. **Bundling those entitlements into Pro subscriptions** is dramatically cheaper and aligns the licensing model with how developers actually use the software. **Always model dev/test software value alongside the IDE cost** — for any developer using lab environments with Microsoft platform products, the SQL Server Standard dev/test entitlement alone is often worth more than the IDE itself.
- **Azure DevOps Basic is bundled — don't double-quote.** A common over-quote on Microsoft-shop ADO deals: separately licensing ADO user licenses for developers who already have Pro subscriptions. **Pro includes ADO Basic per-user automatically.** Verify VS subscription coverage before quoting standalone ADO user licenses; the actual net-new ADO cost on a 50-developer Pro-licensed team is typically zero (only parallel pipelines, Test Plans, or non-VS-subscribed users incur additional ADO charges).
- **Azure credit math.** $50 / month × 12 = $600 / year of Azure credit. **Does not roll over** — unused credit at month-end is lost. For a developer who regularly burns >$50/month on personal Azure sandbox, this offsets ~75% of the renewal price ($600 / $799). For a developer who doesn't use Azure at all, the credit is unused value. **Diagnose Azure usage** when comparing Pro renewal vs cloud monthly.
- **Cloud monthly strips most of the value.** $45/month × 12 = $540 / year — cheaper than annual on the surface, but **excludes dev/test software, most partner benefits, and reduces Azure credit**. **Don't quote cloud monthly when the customer has any infrastructure / dev-environment need** — they'd be paying for the IDE alone and missing the platform-product entitlements that drive the real ROI. Cloud monthly fits **short-term contractors**, **proof-of-concept work**, or **OPEX-mandated single-developer use** where the customer genuinely won't use dev/test software.
- **Visual Studio Code is not a substitute, and it doesn't unlock benefits.** Customers saying "we use VS Code, so we don't need Pro subscriptions" are getting a free editor — not the dev/test software, Azure credit, or ADO Basic entitlement. **Diagnose what they actually need** before letting them self-disqualify.
- **GitHub Copilot is sold separately.** Quote Copilot Business or Enterprise alongside Pro for any developer team adopting AI-assisted coding. **Visual Studio Professional with GitHub Enterprise** and **Visual Studio Enterprise with GitHub Enterprise** are separate combined SKUs (per Product Terms April 2026, both available in EA / MPSA) if the customer wants Visual Studio + GitHub Enterprise in one purchase order; neither bundle includes Copilot.
- **What [[Visual Studio Enterprise|Enterprise]] gets you (vs Pro).** Push to Enterprise when the customer needs **IntelliTrace** (production-debug capture-and-replay), **snapshot debugging** (live-cloud-app debugging without breakpoints), **advanced profiling** (CPU sampling, GPU usage, memory allocation analysis at scale), **architecture / dependency tools** (architectural validation, code clone analysis, code map), **Azure DevOps Test Plans** (manual + exploratory + load testing — regulated-industry QA shops), **SQL Server Enterprise dev/test rights** (vs Standard on Pro), **Power BI Pro** included, **$150 / month Azure credit** (vs $50 on Pro), or **4 Pro Support incidents** (vs 2 on Pro). If none of those apply, Pro is the right answer.
- **Competitive landscape:**
  - **JetBrains Rider** — direct .NET IDE competitor on Windows / macOS / Linux. Per-user subscription model; **no Microsoft platform-product dev/test entitlement bundle**. Rider has gained share in cross-platform .NET shops; Pro retains the entitlement-bundle advantage for Microsoft-shop infrastructure-team customers.
  - **VS Code + C# Dev Kit** — Microsoft's own free alternative for lighter .NET work. **C# Dev Kit requires a Visual Studio Subscription for commercial use**, routing paying customers back to Pro anyway. For OSS / personal use, free.
  - **Cursor / GitHub Copilot Workspace** — emerging AI-first IDEs. Lack the platform-product entitlement bundle; not a like-for-like substitute for Microsoft-shop developers.
  - **Eclipse / NetBeans** — Java IDEs; no meaningful overlap.

## Step-up paths

- ⬆ [[Visual Studio Enterprise]] — when the customer needs IntelliTrace, snapshot debugging, advanced profiling, architecture / dependency tools, Azure DevOps Test Plans, SQL Server Enterprise dev/test rights, Power BI Pro, the larger $150/month Azure credit, or 4 Pro Support incidents. **A direct annual upgrade**; the price difference is the discriminator (~$4,800 first year, ~$1,770 renewal).

## Compatible add-ons

- 🎫 [[GitHub Copilot]] — AI pair-programmer; sold separately through GitHub. Integrates natively into Visual Studio. **Quote alongside Pro for any team adopting AI-assisted coding** — Business is the small-team pilot SKU; Enterprise adds private-knowledge lookups for codebase-aware suggestions.
- 🎫 [[GitHub Enterprise]] — modern Microsoft-vendor source + CI/CD + Advanced Security platform. **Visual Studio Enterprise with GitHub Enterprise** exists as a combined SKU; the standalone Pro subscription does not bundle GitHub Enterprise.
- 🎫 Microsoft Pro Support / Premier Support — extends beyond the 2 included incidents per year. Per-incident or contract-based.

## Includes (products)

- [[Visual Studio]] — the Professional edition of the Windows IDE. Full debugger, profiler, designers, Solution Explorer, Test Explorer, Server Explorer, Cloud Explorer, GitHub integration, Azure publishing tooling. Stable / Insiders / LTSC channels available.
- [[Azure DevOps]] — **Basic tier per user**: Boards, Repos, Pipelines, Artifacts. **Test Plans is NOT included on Pro** (Enterprise-only). Parallel pipeline jobs and additional ADO services are billed separately on the Azure DevOps subscription, not via this SKU.

## Includes (key benefits)

- **Professional IDE** — current annual release on Stable, Insiders, or LTSC channel. Full Visual Studio Professional edition; access to all currently-supported VS major versions.
- **$50 / month Azure credit** — tied to the subscriber's personal Azure subscription. **Monthly, no rollover.** Best used for sandbox / dev/test work.
- **Microsoft 365 Developer Account** — personal M365 E5 instance for development testing; **separate from the customer's production tenant**.
- **Dev/test software downloads** — non-production-use rights to: Windows (current + prior versions), Windows Server (Standard or Datacenter, current + prior versions), **SQL Server Standard** (per Pro tier), SharePoint Server, Exchange Server, Project, Visio, Microsoft 365 Apps for Enterprise (developer subscription), Skype for Business Server, BizTalk Server, Dynamics 365 dev environments, and more. **Personal to the developer**; installs do not transfer to other team members or to production hosts.
- **Discounted Azure dev/test pricing** — reduced rates on select Azure services for non-production workloads when run on the developer's personal Azure subscription with dev/test designation.
- **2 Microsoft Pro Support incidents per year** — technical support for Microsoft products (separate from VS install support).
- **Partner-provided training and content** — Pluralsight (3 months), CODE Magazine, Cloud Academy, Dometrain, Time Corey's DevForge, Visual Studio Live! conferences. **Durations vary by partner**; not all benefits renew with the subscription.

### Pro-only ceilings (vs [[Visual Studio Enterprise|Enterprise]])

- **No IntelliTrace** — production-debug capture-and-replay is Enterprise-only.
- **No snapshot debugging** — live-cloud-app debugging without breakpoints is Enterprise-only.
- **No advanced profiling** — CPU sampling and detailed memory analysis tools are Enterprise-only.
- **No architecture / dependency tools** — architectural validation, code clone analysis, code map are Enterprise-only.
- **No Azure DevOps Test Plans** — Pro includes ADO Basic only; Test Plans is Enterprise-only.
- **SQL Server Standard dev/test only** (Enterprise grants SQL Server Enterprise dev/test rights).
- **No Power BI Pro included** (Enterprise bundles Power BI Pro).
- **$50 / month Azure credit** (vs $150 on Enterprise).
- **2 Pro Support incidents per year** (vs 4 on Enterprise).

## Best for

- Roles: [[Developer]]
- Workload patterns: .NET / C++ / web app development, [[Azure App Service|Azure-published web apps]], [[Azure Functions]], [[Azure SQL]] / [[SQL Server]] application development, mobile development, Unity / Unreal game development, ASP.NET / Web API back-ends, Microsoft-stack LOB apps with stored-procedure-heavy logic.
- Customer profiles: individual professional developers; .NET / C++ shops; Microsoft-stack ISVs; small / mid-market dev teams; greenfield Azure-deployed app teams; cost-conscious Microsoft-stack customers without the regulated-industry / advanced-profiling / Test-Plans needs that justify Enterprise.

## External links

- [Visual Studio pricing](https://visualstudio.microsoft.com/vs/pricing/)
- [Compare Visual Studio editions and benefits](https://visualstudio.microsoft.com/vs/compare/)
- [Visual Studio subscriptions and benefits](https://visualstudio.microsoft.com/subscriptions/)
- [Visual Studio Subscriptions documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/visualstudio/subscriptions/)
- [Visual Studio Marketplace (cloud monthly subscriptions)](https://marketplace.visualstudio.com/subscriptions)
- [Visual Studio subscriber portal](https://my.visualstudio.com/)
- [Visual Studio Subscriptions admin portal](https://manage.visualstudio.com/)
