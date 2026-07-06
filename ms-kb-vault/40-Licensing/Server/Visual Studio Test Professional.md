---
type: license
suite: Server
sku-family: Visual Studio
price-usd: 2169.00
billing: per-user-annual-subscription
seat-cap: per-named-user
aliases: [VS Test Pro, VS Test Professional, Visual Studio Test Pro, Test Professional Subscription, VSTP]
compatible-addons:
  - "[[GitHub Copilot]]"
step-up:
  - "[[Visual Studio Enterprise]]"
best-for-roles:
  - "[[Developer]]"
includes-products:
  - "[[Visual Studio]]"
  - "[[Azure DevOps]]"
tags: [license, server, developer-tools, visual-studio, qa, testing]
url: https://visualstudio.microsoft.com/vs/test-professional/
---

# Visual Studio Test Professional

> **Niche [[Visual Studio]] subscription for QA / test roles** — bundles **[[Azure DevOps]] Test Plans** with the **Professional IDE features** for testers and test engineers who don't need the full development feature set of [[Visual Studio Enterprise|Enterprise]] but do need Test Plans (manual + exploratory + load testing). **Approximate VL pricing ~$2,169 first year / ~$899 renewal** per user / year — **Microsoft no longer publishes Test Professional pricing on the headline pricing page** but the SKU remains available through Volume Licensing channels (EA, MCA-E, CSP). Includes Pro IDE, **Azure Test Plans**, dev/test software downloads, basic Azure benefits, and 1 Microsoft Pro Support incident. Step up to [[Visual Studio Enterprise]] for full developer features (IntelliTrace / snapshot debugging / advanced profiling / architecture tools) plus Test Plans plus the larger Azure credit and Power BI Pro.

**Price:** ~$2,169 USD MSRP first year / ~$899 USD renewal per user / year — **historical Volume Licensing reference**; **Microsoft removed Test Professional from the headline pricing page**. Verify current VL pricing via the licensing data sheet at quote time. **Pricing varies by program** (EA, MCA-E, CSP, Open Value).
**No cloud monthly option** — Test Professional is annual-subscription only. Customers wanting monthly OPEX must look at Pro / Enterprise cloud monthly (which excludes Test Plans bundling).
**Per-user math:** Annual is per **named user**, not per device. Renewal pricing requires **continuous renewal**; lapsing returns the customer to first-year pricing.
**What's bundled:**
- **Visual Studio Professional IDE** (not Enterprise IDE) — full debugger, profiler, designers, Solution Explorer, Test Explorer; **does not include IntelliTrace, snapshot debugging, advanced profiling, or architecture / dependency tools** (those are Enterprise-only).
- **Azure Test Plans** — manual + exploratory + load testing surface in [[Azure DevOps]]. **The discriminator that justifies Test Professional over [[Visual Studio Professional|Pro]].** Standalone Test Plans is $52 / user / month — bundling alone often justifies Test Professional for QA-heavy roles.
- **Azure DevOps Basic** — Boards, Repos, Pipelines, Artifacts at the per-user-license level (alongside Test Plans).
- **Reduced Azure credit** — smaller monthly Azure credit than Pro / Enterprise; verify current allocation in subscriber portal.
- **Dev/test software downloads** — non-production-use rights to: Windows / Windows Server, **SQL Server Standard** (per Pro tier), Office, SharePoint Server, Project, Visio, Microsoft 365 Apps, Microsoft 365 Developer Account. **Personal to the subscriber**; not transferable.
- **1 Microsoft Pro Support incident per year** (vs 2 on Pro, 4 on Enterprise).
- **Partner-provided training** — selected partner offerings; reduced from Pro / Enterprise.
**Channels:** CSP/NCE, MPSA, EA (+EAS, SCE), OVOVS. **NOT in MCA Product Terms — VL-only.** No Microsoft Store / Web Direct path. **Not actively marketed on the consumer pricing page** (https://visualstudio.microsoft.com/vs/pricing/) but **still listed as an available subscription on the subscriptions page** (https://visualstudio.microsoft.com/subscriptions/).
**Cross-agreement notes:** Visual Studio **Test Professional Subscription** appears in EAEASSCE T125R1 ("Additional Product, Server and Tools Product"), MPSA T145R3, and OVOVS T138R2 ("Open Minimum, Non-Organization Wide in Open Value") Availability tables (Product Terms April 13, 2026). EAEASSCE classifies Test Pro as a "Server and Tools Product" — same SCE-eligibility footing as Enterprise Subscription. **NOT in MCA Product Terms.** Step-up to Enterprise Subscription is published in EAEASSCE T316R21 and MPSA T264R21 (Test Pro → Enterprise Subscription) — confirms the SKU's continued role in the modern catalog.

## VAR positioning

- **Test Professional is quietly de-prioritized but still actively sold.** Microsoft removed Test Professional from the [headline pricing page](https://visualstudio.microsoft.com/vs/pricing/) — the SKU is now Volume-Licensing-only with no consumer marketing. **This doesn't mean it's retired**; it means Microsoft sellers default to pushing Pro or Enterprise instead. **Don't let "Microsoft no longer markets it" mean "no longer fits the customer"** — for QA-focused roles in shops that haven't standardized on Enterprise across the team, Test Professional remains the right answer.
- **The use case: QA / test engineers who don't need full Enterprise.** **Visual Studio Pro** doesn't include Test Plans (Enterprise-only). **Visual Studio Enterprise** includes Test Plans but is **5× the first-year price of Pro and 3.2× the renewal**, with advanced developer features that QA roles don't use (IntelliTrace, snapshot debugging, advanced profiling, architecture tools). **Test Professional sits between them**: Pro IDE features + Test Plans, at roughly 2× Pro's price. **For shops with a small-but-real dedicated QA function** (4–8 testers on a 30-developer team), Test Professional is meaningfully cheaper than putting those QA team members on Enterprise.
- **The math: Test Professional vs Enterprise for QA-only roles.** Test Pro renewal ~$899 / user / year vs Enterprise renewal $2,569 / user / year = **$1,670 / year savings per QA role** for the QA-only feature set. For a team of 8 QA engineers, that's **~$13,360 / year saved** by quoting Test Professional instead of Enterprise on those seats. **The savings disappear if the QA roles also need IntelliTrace / advanced profiling / SQL Enterprise dev/test / Power BI Pro** — diagnose what each QA team member actually uses before quoting.
- **The math: Test Professional vs Pro + standalone Test Plans.** [[Visual Studio Professional|Pro]] renewal ~$799 / user / year + standalone [[Azure DevOps]] Test Plans at $52 / user / month ($624 / year) = ~$1,423 / year combined. Test Professional renewal ~$899 / year. **Test Professional wins for QA roles using Test Plans full-time** by ~$524 / year. For occasional Test Plans use (a developer who runs occasional manual tests), Pro + standalone Test Plans wins because Test Plans can be assigned per-user as needed. **The break-even is "does this person use Test Plans every day?"**
- **No cloud monthly option is a real constraint.** Pro and Enterprise have cloud monthly subscriptions for OPEX-mandate environments and short-term contractors; **Test Professional does not**. Customers wanting per-month OPEX billing for a QA contractor have to look at Pro / Enterprise cloud monthly (which excludes Test Plans bundling, defeating the purpose) or buy standalone Test Plans alongside Pro cloud monthly. **The annual-only structure pushes Test Professional toward stable, multi-year QA team headcount** rather than flexible / contractor staffing.
- **Lifecycle alignment with [[Visual Studio]]:** VS 2022 (Fixed Lifecycle) **mainstream support ends Jan 12, 2027**, extended security-only through **Jan 13, 2032**. VS 2026 (Modern Lifecycle) **GA Nov 11, 2025**; retirement **Nov 9, 2027** (2-year support window). Test Professional gets the same IDE channels as Pro (Stable, Insiders, LTSC) — Test Pro qualifies for the LTSC channel option on VS 2022.
- **What [[Visual Studio Enterprise|Enterprise]] gets you (vs Test Professional).** Push to Enterprise when the QA / test team also needs **IntelliTrace** for production-debug capture, **snapshot debugging** for live-cloud-app diagnosis, **advanced profiling** for performance testing depth, **architecture / dependency tools** for code-quality analysis, **SQL Server Enterprise dev/test rights** (vs Standard on Test Pro), **Power BI Pro** for test-data dashboards, **larger Azure credit** ($150/month vs Test Pro's reduced credit), or **4 Pro Support incidents** (vs 1 on Test Pro). For dedicated QA roles without those needs, Test Pro is the right answer.
- **Visual Studio Code is not a substitute, and it doesn't include Test Plans.** The Test Plans entitlement is the single largest discriminator for Test Professional. **VS Code + free testing tools doesn't replicate Test Plans** — manual / exploratory / load testing on regulated-industry workloads typically requires the structured Test Plans surface (test cases, suites, runs, charts, traceability).
- **Competitive landscape:**
  - **Standalone [[Azure DevOps]] Test Plans** ($52 / user / month) — for occasional Test Plans use without an IDE need; per-user licensable as needed. Typically the right answer when the QA function is small (1–3 testers) and Test Plans use is sporadic.
  - **TestRail / Xray / Zephyr** — third-party test-management platforms. Win in shops not invested in Microsoft DevOps; lose on integration with Visual Studio test runners and Azure Pipelines test reporting.
  - **JetBrains TeamCity / Test Studio** — JetBrains' QA-side stack. Smaller install base in Microsoft-shop QA; meaningful in cross-platform .NET shops on Rider.
  - **Tricentis Tosca / Selenium / Playwright** — automated-testing-focused tools; complement rather than replace manual / exploratory test management.
- **Position vs alternatives:** for **Microsoft-shop dedicated QA / test roles in regulated industries** (pharma, aerospace, medical, financial services compliance) where structured manual + exploratory + load testing in Azure DevOps Test Plans is non-negotiable, Test Professional is the most cost-effective bundling — assuming the QA team doesn't also need full Enterprise developer features. **Diagnose before reflexively quoting Enterprise.**

## Step-up paths

- ⬆ [[Visual Studio Enterprise]] — when the QA / test role also needs IntelliTrace, snapshot debugging, advanced profiling, architecture / dependency tools, SQL Server Enterprise dev/test rights, Power BI Pro, the larger $150/month Azure credit, or 4 Pro Support incidents. **A direct annual upgrade**; the price difference is meaningful (~$3,830 first year, ~$1,670 renewal).

## Compatible add-ons

- 🎫 [[GitHub Copilot]] — AI pair-programmer; sold separately through GitHub. Can integrate with Visual Studio for QA-team-adjacent code review and test automation. Less commonly attached to QA-only seats than to developer seats.

## Includes (products)

- [[Visual Studio]] — the **Professional edition** (not Enterprise) of the Windows IDE. Full debugger, profiler, designers, Solution Explorer, Test Explorer.
- [[Azure DevOps]] — **Basic + Test Plans tier per user**: Boards, Repos, Pipelines, Artifacts, **plus Test Plans** (manual + exploratory + load testing). **The Test Plans bundling is the SKU's reason for existing.**

## Includes (key benefits)

- **Visual Studio Professional IDE** — current annual release on Stable, Insiders, or LTSC channel. Pro feature set; **no Enterprise advanced features**.
- **Azure DevOps Test Plans** — full Test Plans entitlement per-user.
- **Reduced Azure credit** — smaller monthly Azure credit than Pro ($50/month) or Enterprise ($150/month); verify current allocation in the subscriber portal.
- **Microsoft 365 Developer Account** — personal M365 E5 instance for development testing.
- **Dev/test software downloads** — non-production-use rights to: Windows / Windows Server, **SQL Server Standard**, Office, SharePoint Server, Project, Visio, Microsoft 365 Apps for Enterprise (developer subscription). Same dev/test bundle as Pro tier; **does not include the Enterprise-tier premium software** (SQL Server Enterprise dev/test, BizTalk).
- **1 Microsoft Pro Support incident per year** — technical support for Microsoft products.
- **Partner-provided training** — selected partner benefits; reduced from Pro / Enterprise tiers.

### Test Professional ceilings (vs [[Visual Studio Enterprise|Enterprise]])

- **No IntelliTrace, snapshot debugging, advanced profiling, or architecture tools** — Test Pro IDE is Pro-tier, not Enterprise-tier.
- **SQL Server Standard dev/test only** (Enterprise grants SQL Server Enterprise dev/test rights).
- **No Power BI Pro included** (Enterprise bundles Power BI Pro).
- **Reduced Azure credit** vs Enterprise's $150/month.
- **1 Pro Support incident per year** (vs 4 on Enterprise).
- **No cloud monthly subscription option.**

## Best for

- Roles: [[Developer]] (specifically QA / test-focused team members)
- Workload patterns: regulated-industry manual + exploratory testing in [[Azure DevOps]] Test Plans, structured test-case management with traceability, load testing on Microsoft-stack apps, dedicated QA functions in shops that haven't standardized on [[Visual Studio Enterprise|Enterprise]], compliance-driven testing (pharma validation, aerospace, medical, financial services).
- Customer profiles: Microsoft-shop enterprises with small-to-medium dedicated QA teams (4–8 testers), regulated-industry compliance shops needing structured Test Plans, organizations that haven't fully standardized on Enterprise across all engineering roles, customers where the QA team's needs differ meaningfully from developer needs.

## External links

- [Visual Studio Test Professional (product page)](https://visualstudio.microsoft.com/vs/test-professional/)
- [Visual Studio pricing (no longer lists Test Pro on headline)](https://visualstudio.microsoft.com/vs/pricing/)
- [Compare Visual Studio editions and benefits](https://visualstudio.microsoft.com/vs/compare/)
- [Visual Studio subscriptions and benefits](https://visualstudio.microsoft.com/subscriptions/)
- [Azure DevOps Test Plans documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/devops/test/)
- [Visual Studio subscriber portal](https://my.visualstudio.com/)
- [Visual Studio Subscriptions admin portal](https://manage.visualstudio.com/)
