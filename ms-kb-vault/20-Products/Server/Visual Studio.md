---
type: product
suite: Server
category: developer-tools
status: ga
pillars: [Server]
deployment-model: [on-prem, cloud]
in-skus: [Visual-Studio-Enterprise, Visual-Studio-Professional, Visual-Studio-Test-Professional]
aliases: [VS, VS 2026, VS 2022, Visual Studio 2026, Visual Studio 2022, Visual Studio IDE, Visual Studio Subscription, Visual Studio Subscriptions, MSDN, MSDN subscription]
related:
  - "[[Visual Studio Professional]]"
  - "[[Visual Studio Enterprise]]"
  - "[[Visual Studio Test Professional]]"
  - "[[MSDN Platforms]]"
  - "[[Azure DevOps]]"
  - "[[GitHub Copilot]]"
  - "[[GitHub Enterprise]]"
  - "[[SQL Server]]"
  - "[[Windows Server]]"
  - "[[Azure App Service]]"
  - "[[Azure Functions]]"
  - "[[Azure Kubernetes Service]]"
  - "[[Azure SQL]]"
  - "[[Microsoft Entra ID]]"
  - "[[Developer]]"
tags: [product, server, developer-tools, ide, visual-studio]
url: https://visualstudio.microsoft.com/
---

# Visual Studio

> **Microsoft's flagship Windows IDE for .NET, C++, and cross-platform development** — sold as a tiered subscription bundle that combines the desktop IDE with **dev/test rights to virtually every Microsoft platform product** ([[Windows Server]], [[SQL Server]], [[Microsoft 365|Microsoft 365 Developer]], etc.), monthly Azure credits, and Azure DevOps entitlements. Four active subscription tiers — **Professional**, **Enterprise**, **Test Professional**, and **MSDN Platforms** — plus the free **Community** edition for individuals and small teams. **Visual Studio 2026** is the current annual release on the new Modern Lifecycle Policy (2 years of support: features Year 1, LTSC security-only Year 2); **Visual Studio 2022** remains supported through **January 13, 2032** under the older 10-year policy — mainstream support ends **January 12, 2027**, then extended support through Jan 2032. **Visual Studio Code is a separate product** — free, open-source, cross-platform — and is not part of the Visual Studio subscription. **Visual Studio for Mac was retired August 2024**; macOS developers use VS Code or third-party IDEs.

## What it is

Visual Studio is **a desktop IDE plus a benefit bundle**, not just an editor. The IDE itself runs on Windows and supports .NET, C++, Python, Node.js, ASP.NET, Azure development, Unity / Unreal game development, mobile (Xamarin / .NET MAUI), and SQL Server tooling. The **subscription** wraps the IDE with software-download rights, Azure credits, training, and support — historically branded "MSDN" (Microsoft Developer Network), now just "Visual Studio Subscription." A subscription is a per-developer entitlement, not a per-machine license; one developer can install Visual Studio on multiple machines under the same subscription.

This note lives under the **Server** suite because Visual Studio Subscriptions are sold through the same Volume Licensing channels as [[Windows Server]] and [[SQL Server]], and because their **dev/test software-download benefits** grant non-production access to the entire Microsoft platform stack — making them the canonical procurement path for non-developer infrastructure teams (sysadmins, IT pros, ops engineers) who need licensed Windows Server / SQL Server / SharePoint / Exchange installs for lab environments. Visual Studio is a **developer tool that doubles as a Server-product entitlement carrier**.

### Subscription tiers

| Tier | Annual MSRP (first year / renewal) | Cloud monthly | What's included | Best for |
|---|---|---|---|---|
| **[[Visual Studio Professional]]** | **$1,199 / $799** | **$45 / user / month** | IDE Professional features, **$50 / month Azure credit**, Azure DevOps Basic, dev/test software downloads (Windows / Windows Server / SQL Standard / Office), basic training, 2 Microsoft Pro Support incidents | Individual professional developers, small teams, .NET / C++ shops |
| **[[Visual Studio Enterprise]]** | **$5,999 / $2,569** | **$250 / user / month** | Pro features + advanced debugging (IntelliTrace, snapshot debugging) + advanced profiling + architecture/dependency tools + code clone analysis, **$150 / month Azure credit**, **Azure DevOps Basic + Test Plans**, premium dev/test software (SQL Enterprise, SharePoint Server, Project / Visio), Power BI Pro included, extended training, 4 Pro Support incidents | Large enterprises, mission-critical app developers, ALM-heavy shops, customers with regulated-industry testing requirements |
| **[[Visual Studio Test Professional]]** | ~$2,169 / ~$899 (VL channel; verify at quote time) | — | **Azure Test Plans** + IDE Pro features + dev/test software + basic Azure benefits + 1 Pro Support incident — **a Test-Plans-bundled SKU for QA / test roles who don't need full Enterprise** | Dedicated testers and QA engineers in shops that haven't standardized on Enterprise across the team |
| **MSDN Platforms** | ~$1,199 / ~$799 (VL channel; verify at quote time) | — | **All Microsoft platform software for dev/test use** (Windows Server, SQL Server, SharePoint, Exchange, Dynamics, etc.) + Azure credits — **but no Visual Studio IDE** | Non-developer infrastructure roles (sysadmins, IT pros, ops engineers) needing licensed lab environments without paying for an IDE they won't use |
| **Visual Studio Community** | **Free** | — | Full IDE, equivalent to Professional features, **for individual developers, OSS contributors, students, classroom learning, and organizations of ≤5 developers and ≤$1M annual revenue** | Solo developers, OSS, students, very small ISVs |

**Pricing reference:** Microsoft publishes the Pro and Enterprise prices on the [Visual Studio pricing page](https://visualstudio.microsoft.com/vs/pricing/); **Test Professional and MSDN Platforms are no longer in the headline table — both remain available through Volume Licensing only (EA, MCA-E, CSP, Open Value)**. The historical VL pricing in the table above is reference-only; verify current pricing via the licensing data sheet at quote time. Both SKUs receive less marketing attention than Pro / Enterprise but are still actively sold.

**Visual Studio Professional Standalone IDE** — a $499 one-time perpetual IDE license **without** subscription benefits (no dev/test software, no Azure credit, no Azure DevOps Basic, no support incidents). Available only via direct retail purchase. Niche fit for customers who need the IDE forever but won't use the subscription benefits — rare in practice.

### Visual Studio 2026 — the new Modern Lifecycle Policy

Starting with **Visual Studio 2026** (GA November 2025), Microsoft moved Visual Studio onto the **Modern Lifecycle Policy** with **2 years of support per annual release**: Year 1 receives feature updates, platform updates, and security/quality fixes; Year 2 enters the **Long-Term Servicing Channel (LTSC)** with security-only updates. Annual releases will follow each November. The legacy 10-year support model still applies to Visual Studio 2022 and earlier — **Visual Studio 2022 remains in mainstream support through January 2032** despite the policy change. New annual releases (2026, 2027, etc.) will all follow the 2-year cadence.

Three update channels for Enterprise / Professional / Build Tools editions:
- **Insiders Channel** — early-access feature builds, as-is, for feedback.
- **Stable Channel** — production-supported monthly cumulative updates with feature + servicing changes.
- **LTSC channels** — security-only updates on the prior year's release for orgs that need slower update cadence (typically large enterprises with strict change-control). Released at the end of Year 1 of each annual release; supported for 1 year.

### Lifecycle and supported versions

| Release | GA | Lifecycle stage | End of support | Notes |
|---|---|---|---|---|
| **Visual Studio 2026** | Nov 2025 | Mainstream | **Nov 2028** | Current annual release. New Modern Lifecycle Policy: 2-year support, Year 2 = LTSC. |
| **Visual Studio 2022** | Nov 8 2021 | Mainstream → Extended Jan 12 2027 | **Jan 13 2032** | Most-deployed current release. Baseline 17.14. Last release on the legacy 10-year policy. Mainstream support ends Jan 12 2027; extended support runs through Jan 13 2032. |
| **Visual Studio 2019** | Apr 2019 | Extended | Apr 2029 | Security-only. |
| **Visual Studio 2017** | Mar 2017 | Extended | Apr 2027 | Security-only. **Final year of extended support starting late 2026** — migrate before. |
| **Visual Studio 2015** | Jul 2015 | Out of support | Oct 2025 | Recently retired. Any deployment is unsupported. |
| **Visual Studio 2013** and earlier | various | Out of support | various | Past extended support. Unsupported. |

**No paid ESU offering** — once extended support ends, that's the cliff. Plan upgrades off 2017 before April 2027.

### What's installed and what isn't

- **Visual Studio IDE** — the desktop installer (Pro / Enterprise / Community editions) plus workloads (.NET, C++, Azure, Game, Mobile, Python, Data, Office/SharePoint, etc.).
- **Visual Studio Build Tools** — the standalone CLI build chain (compilers, linkers, MSBuild) for headless build agents and CI/CD; same SKU lifecycle as the IDE editions.
- **Tools and SDKs that ship alongside the IDE** — .NET SDK, MSVC C++ compiler, Windows SDK, NuGet, Git for Windows, MSBuild — but each follows its **own lifecycle and support policy** distinct from Visual Studio. Most production CVE-patching attention happens at this layer.
- **Visual Studio Tools for Office (VSTO)** — Office add-in development; requires Microsoft Office installed on the dev machine.
- **Subscriber benefits** — software downloads, Azure credits, training partner access (Pluralsight, CODE Magazine, etc.), support incidents — accessed via [my.visualstudio.com](https://my.visualstudio.com/) under the developer's identity.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Visual Studio** (this note) | Windows desktop IDE + subscription bundle | Visual Studio Code | **VS** is the heavyweight Windows IDE — full debugger, profilers, designers, ALM tooling; commercial subscription. **VS Code** is the free cross-platform editor — lighter, extension-driven. Different products, both actively developed; not a tier of the same SKU. |
| **Visual Studio Code** | Free, open-source, cross-platform code editor (Windows / macOS / Linux) | Visual Studio | **Free for any use** including commercial. Built on Electron. Extension-marketplace-driven (C++, Python, .NET, GitHub Copilot, etc.). The default editor for cross-platform / Mac / Linux developers. **Not part of Visual Studio Subscription** — it's its own product line and doesn't unlock dev/test software or Azure credits. |
| **Visual Studio for Mac** | macOS IDE (formerly) | Visual Studio | **Retired August 2024.** Was a Xamarin-Studio-derived macOS IDE branded as Visual Studio. Microsoft now points Mac developers at VS Code + extensions or Cursor / JetBrains Rider. **Don't quote VS for Mac in 2026** — it's gone. |
| **[[Azure DevOps]]** | SaaS ALM platform (Boards / Repos / Pipelines / Artifacts / Test Plans) | Visual Studio | Azure DevOps is a **separate cloud product** for source control + CI/CD + work tracking. Visual Studio Pro / Enterprise subscriptions **bundle Azure DevOps Basic** (and Enterprise also bundles Test Plans), so don't double-quote ADO licenses for VS-subscribed developers. ADO can be used standalone without VS, and VS can be used without ADO. |
| **[[GitHub Enterprise]] + [[GitHub Copilot]]** | GitHub's source + CI + AI suite | Visual Studio | Different vendor / surface (Microsoft acquired GitHub but the product lines remain distinct). Visual Studio integrates with GitHub (PR review, Copilot in IDE, Codespaces) but **GitHub is the source-of-truth for greenfield Microsoft DevOps in 2026**, not Azure DevOps. Visual Studio with GitHub Enterprise is the modern combination; VS-only or VS + ADO is the legacy combination. |
| **MSBuild** | The .NET / C++ build engine | Visual Studio | MSBuild is **a separate component** that ships with Visual Studio Build Tools, the .NET SDK, and standalone. CI/CD build agents typically install Build Tools, not the full IDE. |
| **.NET SDK / Runtime** | The .NET platform itself | Visual Studio | **Independent product** with its own lifecycle. .NET 8 (LTS), .NET 9 (STS), .NET 10 (LTS) etc. — distinct from VS releases. Visual Studio installs and supports current .NET SDK versions but doesn't bundle the runtime lifecycle. |
| **MSDN Platforms** (this batch) | Subscription tier — dev/test software, no IDE | Visual Studio Pro / Enterprise | MSDN Platforms is the **non-developer subscription** for sysadmins / IT pros / ops engineers. Same dev/test software downloads as Pro, **but no Visual Studio IDE included**. Quote MSDN Platforms when the customer wants licensed lab environments but won't write code. |
| **JetBrains Rider / IntelliJ / PyCharm** | JetBrains IDE family | Visual Studio | Direct competitor on Windows .NET (Rider) and broader ecosystem. Rider has gained significant share in .NET shops post-2022 — particularly cross-platform-focused teams. Different licensing (per-user subscription, no platform-product entitlement). |

**Rule of thumb:** Visual Studio is the **Windows-developer commercial bundle**; VS Code is the **free cross-platform editor**; Azure DevOps and GitHub are **separate ALM / source platforms** that integrate with both. Pick Visual Studio when the developer is .NET-focused, on Windows, and the customer is paying for an enterprise stack. Pick VS Code when the developer is cross-platform, OSS-leaning, or doesn't need the heavyweight Windows IDE. Pick GitHub-with-Copilot for the modern Microsoft-vendor DevOps stack.

## Licensing and prerequisites

Visual Studio Subscriptions are **per-user annual subscriptions** with first-year-then-renewal pricing. The **subscription is the asset**, not the IDE install — one subscriber can install on multiple personal devices. Subscriptions are purchased through Volume Licensing (EA, MCA-E, CSP, Open Value), Microsoft Store retail (individual developers), or Visual Studio Marketplace cloud monthly (no commitment, no dev/test software).

- **Subscription channels** — **Volume Licensing** is the dominant enterprise path (EA, MCA-E, CSP, Open Value). **Cloud monthly** (Marketplace / CSP) is a flexible OPEX option for individual developers or short-term projects, but **excludes dev/test software downloads and partner-provided benefits** — only the IDE + basic Azure credit. **Retail** (Microsoft Store) is for individuals.
- **Renewal pricing is the meaningful lever.** All annual subscriptions list a higher first-year price and a substantially lower renewal price (Pro: $1,199 → $799; Enterprise: $5,999 → $2,569). **Renewals must be continuous** to retain the lower price — letting a subscription lapse and re-purchasing brings the customer back to first-year pricing. This rewards multi-year stability and punishes churn.
- **Cloud monthly vs annual.** Cloud monthly (Pro $45 / Ent $250) is convenient and commitment-free, but a year of monthly Pro ($540) costs **less than** annual first-year ($1,199) and **less than** annual renewal ($799). The catch: cloud monthly **excludes dev/test software**, **excludes most subscriber benefits**, and Azure credits are reduced. Use cloud monthly only when the customer genuinely needs the IDE alone and won't use the broader subscription.
- **Dev/test software entitlement.** Pro, Enterprise, Test Professional, and MSDN Platforms all grant **non-production-use rights** to a long list of Microsoft platform products: Windows / Windows Server, SQL Server (Standard or Enterprise depending on tier), Office, SharePoint Server, Exchange Server, Dynamics 365 dev environments, Project, Visio, and more. **The licensed installs are personal to the developer — they don't transfer to other team members or to production hosts.** This entitlement is the largest hidden value of a Visual Studio Subscription for infrastructure-team customers.
- **Azure credits.** Pro grants **$50 / month** of Azure credit; Enterprise **$150 / month**. Credits are **monthly and do not roll over** — unused credit at month-end is lost. Credits cover any Azure service at PAYG rates and are most commonly used for personal Azure subscriptions tied to dev/test work. The Enterprise $150/month adds up to $1,800/year — a meaningful offset against the $2,569 renewal cost for any developer who would otherwise spend Azure on personal sandbox.
- **Azure DevOps entitlement.** Pro and Enterprise subscriptions **include Azure DevOps Basic** (Boards / Repos / Pipelines / Artifacts at the user-license level); Enterprise additionally includes **Test Plans**. **Don't double-quote Azure DevOps user licenses** for developers already on a Visual Studio Pro / Enterprise subscription — it's a common over-quote on Microsoft-shop ADO deals.
- **GitHub Copilot is sold separately** — Visual Studio Subscriptions do **not** bundle GitHub Copilot Business or Enterprise. Copilot is licensed per-user through GitHub directly. The **Visual Studio + GitHub Enterprise** subscription bundles do exist as combined SKUs (Visual Studio Enterprise with GitHub Enterprise), but the standalone Visual Studio subscriptions do not include any Copilot tier.
- **No Software Assurance** — Visual Studio Subscriptions are subscription-only; SA does not apply (it's a perpetual-license construct). Renewals replace the SA-attach motion for these SKUs.
- **License notes** — see [[Visual Studio Professional]], [[Visual Studio Enterprise]], [[Visual Studio Test Professional]], and [[MSDN Platforms]] for SKU-specific pricing, included software lists, and tier-selection logic.

## Where it surfaces

- **Visual Studio Installer** — the entry point for installs, workloads, and individual components. Stable / Insiders / LTSC channel selection lives here.
- **The IDE itself** — code editor, debugger, profiler, designers, Solution Explorer, Test Explorer, Server Explorer, Cloud Explorer, GitHub integration, Azure integration, Copilot Chat (with separate Copilot subscription).
- **Visual Studio Build Tools** — headless CLI for build agents; same lifecycle as the IDE; the standard CI/CD install on build servers.
- **[my.visualstudio.com](https://my.visualstudio.com/)** — subscriber portal; activate benefits, download dev/test software, redeem Azure credits, manage support incidents.
- **[manage.visualstudio.com](https://manage.visualstudio.com/)** — admin portal for VL administrators; assign and reassign subscriptions across the organization.
- **[Visual Studio Marketplace](https://marketplace.visualstudio.com/)** — extensions for the IDE and VS Code; cloud subscription purchase surface.
- **[Microsoft Catalog](https://www.catalog.update.microsoft.com/)** — IT-admin-grade source for offline / network-share installs and security updates.

## Recommended companions

- **[[Azure DevOps]]** — bundled Basic (and Enterprise: Test Plans) tier means VS subscribers don't pay for ADO user licenses separately. Use ADO for source + CI/CD + work tracking when not on GitHub.
- **[[GitHub Copilot]]** — the AI pair-programmer. Sold separately from Visual Studio Subscription; integrates natively into both Visual Studio and VS Code. **Quote alongside Visual Studio for any developer team adopting AI-assisted coding** — this is the modern stack.
- **[[GitHub Enterprise]]** — modern Microsoft-vendor source + CI/CD + advanced security platform. Visual Studio + GitHub Enterprise + Copilot is the canonical 2026 Microsoft developer stack; Visual Studio + Azure DevOps is the legacy pattern that remains valid for ADO-invested customers.
- **[[Microsoft 365 E3|Microsoft 365]]** — productivity base. The Microsoft 365 Developer Account benefit included in Visual Studio Subscriptions provides a personal M365 E5 instance for development testing — separate from the customer's production M365 tenant.
- **[[Azure App Service]] / [[Azure Functions]] / [[Azure Kubernetes Service]] / [[Azure SQL]]** — Azure deployment targets. Visual Studio's Azure publishing tooling (right-click publish, streaming logs, remote debug) integrates directly. Azure credits in the subscription cover small dev/test deployments.
- **[[SQL Server]]** — bundled in dev/test software. Pro / Test Professional / MSDN Platforms grant Standard; Enterprise grants Enterprise edition for dev/test use. **The single largest non-IDE value of a Visual Studio Subscription** for SQL-stack developers and DBAs.
- **[[Windows Server]]** — bundled in dev/test software. Same dev/test-only restriction as SQL Server.

## VAR positioning

- **Visual Studio Subscriptions are the canonical procurement path for Microsoft-stack developer teams** — not just for the IDE, but for the **dev/test software entitlement**. A 50-developer team buying [[Windows Server]] / [[SQL Server]] / [[SharePoint Server]] dev licenses separately would burn six figures in shelfware; **bundling those entitlements into Visual Studio Subscriptions** is dramatically cheaper and aligns the licensing model with how developers actually use the software. **Always model dev/test entitlements alongside the IDE cost** — the math changes substantially when you account for them.
- **Renewal pricing is the lock-in lever.** Pro renews at **$799** vs $1,199 first-year; Enterprise renews at **$2,569** vs $5,999 first-year. **A 3-year hold is dramatically cheaper than two stop-start single years.** Reflexively-quoting first-year pricing on a customer's third year is a meaningful overcharge; reflexively-letting a customer lapse and re-purchase wastes their renewal entitlement. Track renewal eligibility carefully.
- **Pro vs Enterprise — diagnose, don't reflexively quote.** Enterprise is **5× the first-year price** ($5,999 vs $1,199) and **3.2× the renewal price** ($2,569 vs $799). The discriminators that genuinely justify Enterprise: **IntelliTrace and snapshot debugging** (production-debug scenarios), **advanced profiling** (performance-optimization-heavy workloads), **architecture/dependency tools** (large-codebase legacy modernization), **Azure DevOps Test Plans** (regulated-industry QA shops), **SQL Server Enterprise dev/test rights**, **Power BI Pro included**, and **$150/month Azure credit** (vs $50 on Pro). For most line-of-business app developers without those needs, **Pro is the right answer** — Enterprise is over-quoted on Microsoft-shop deals more than any other Visual Studio decision.
- **Test Professional and MSDN Platforms are quietly de-prioritized but still sold.** Both SKUs were dropped from Microsoft's headline pricing page; both remain available through Volume Licensing. **Don't assume parity with Pro / Enterprise visibility** — customers asking for Test Professional or MSDN Platforms often get pushed toward Pro / Enterprise by Microsoft sellers because those are the SKUs being marketed. **The use cases are still valid**: Test Pro for QA-only roles in shops that haven't standardized on Enterprise; MSDN Platforms for IT-ops teams who need dev/test software but no IDE. **Don't let "Microsoft no longer markets it" mean "no longer fits the customer."**
- **MSDN Platforms is the IT-pro / sysadmin lifeline.** The single best procurement path for an infrastructure team that needs licensed [[Windows Server]] / [[SQL Server]] / [[SharePoint Server]] / [[Exchange Server]] installs for lab environments, staging hosts, or training rigs — without paying for IDEs they won't use. ~$1,199 first-year / ~$799 renewal per IT-pro is dramatically cheaper than buying the underlying dev/test entitlements separately. **Quote MSDN Platforms whenever the customer has more sysadmins than developers and a real lab-environment need.**
- **Visual Studio Code is not a substitute, and it's not a Visual Studio tier.** A common customer misconception: "We use VS Code, so we don't need Visual Studio Subscriptions." **Visual Studio Code is a free editor; it doesn't grant any dev/test software, Azure credit, or Azure DevOps entitlement.** Customers running .NET / C++ / Microsoft-stack workloads on VS Code are getting a free editor — not the entitlement bundle. **Diagnose what they actually need before letting them self-disqualify.**
- **Cloud monthly is convenient, but it strips most of the value.** Cloud monthly Visual Studio Professional ($45/month) and Enterprise ($250/month) **exclude dev/test software and most subscriber benefits** — only the IDE + reduced Azure credit. **Don't quote cloud monthly when the customer has any infrastructure / dev-environment need** — they'd be paying for the IDE alone and missing the platform-product entitlements that drive the real ROI. Cloud monthly is appropriate for **short-term contractors**, **proof-of-concept work**, or **OPEX-mandated single-developer use**.
- **Visual Studio Subscriptions don't include GitHub Copilot.** Quote Copilot separately for any developer team adopting AI-assisted coding — Business is the small-team pilot SKU, Enterprise adds private-knowledge lookups for codebase-aware suggestions. **The Visual Studio Enterprise with GitHub Enterprise bundle is a separate combined SKU** if the customer wants both in one purchase order; standalone Visual Studio subscriptions do not bundle any Copilot tier.
- **GitHub-vendor stack is the modern direction; Azure DevOps remains valid for invested customers.** For greenfield Microsoft DevOps in 2026, the recommended stack is **Visual Studio + GitHub Enterprise + Copilot**. For customers with substantial existing [[Azure DevOps]] investment (Boards customizations, TFVC repositories, hundreds of pipelines), **don't push migration without a specific reason** — Microsoft has not announced ADO end-of-life and continues to support it long-term. **Visual Studio + Azure DevOps is the legacy-but-valid combination**; Visual Studio + GitHub is the modern one.
- **Lifecycle pressure is muted but real.** Visual Studio 2017 extended support ends **April 2027**; Visual Studio 2019 ends **April 2029**. Visual Studio 2022 stays on the legacy 10-year policy through **January 2032**, which is unusually long; Visual Studio 2026 and later follow the 2-year Modern Lifecycle. Customers running 2017 should plan an upgrade conversation now; 2019 customers have a longer runway. **Don't conflate Visual Studio lifecycle with .NET / MSVC component lifecycles** — the components on top of the IDE often retire faster than the IDE itself.
- **Visual Studio for Mac is gone — don't quote it.** Retired August 2024. Mac developers should use **VS Code + extensions** (free, supported), **JetBrains Rider** (commercial competitor), or **Cursor** for AI-first workflows. Microsoft has no first-party macOS IDE in 2026.
- **Competitive landscape:**
  - **JetBrains Rider** — the direct .NET IDE competitor on Windows / macOS / Linux. Has gained meaningful share in cross-platform-focused .NET shops since 2022. Per-user subscription model; no Microsoft platform-product entitlement bundle. **The most credible alternative to Visual Studio for .NET developers** in 2026.
  - **Visual Studio Code + C# Dev Kit** — Microsoft's own free alternative for lighter .NET work. C# Dev Kit (free for personal/OSS, requires Visual Studio Subscription for commercial use) brings IDE-style features to VS Code. **Quietly a partial substitute for Visual Studio Pro** for developers who don't need the full IDE — except the commercial-use restriction routes paid customers back into a Visual Studio Subscription anyway.
  - **JetBrains IntelliJ / PyCharm / WebStorm** — language-specific IDEs. Don't compete on .NET / C++ but win on Java / Python / TypeScript-heavy stacks.
  - **Cursor / GitHub Copilot Workspace / AI-first IDEs** — emerging category. **Cursor is the most-discussed alternative for AI-native development** in 2026; competes with Visual Studio + Copilot on AI-assist quality but lacks the Microsoft platform-product entitlement bundle.
  - **Eclipse / NetBeans** — Java IDEs; no meaningful overlap with Visual Studio.
- **Position vs competitors:** for Microsoft-shop .NET / C++ teams with infrastructure-team dependencies and Azure-deployment workloads, **Visual Studio + GitHub Copilot remains the strongest combined offer** — the platform-product entitlement bundle and ADO-bundled benefit is hard for any competitor to match. For cross-platform .NET teams, OSS contributors, or shops where Macs are first-class, **VS Code or JetBrains Rider** are the credible alternatives. **Diagnose what the customer actually does** before pushing Visual Studio Enterprise reflexively.

## Related

- [[Visual Studio Professional]] — entry-tier subscription with IDE + dev/test software + ADO Basic + $50/mo Azure credit
- [[Visual Studio Enterprise]] — top-tier subscription with advanced debugging/profiling, Test Plans, $150/mo Azure credit, premium dev/test software
- [[Visual Studio Test Professional]] — Test-Plans-bundled SKU for QA / test roles
- [[MSDN Platforms]] — non-developer subscription for sysadmins / IT pros (dev/test software only, no IDE)
- [[Azure DevOps]] — bundled Basic (Pro / Enterprise) and Test Plans (Enterprise) entitlement; standalone ALM platform
- [[GitHub Copilot]] — AI pair-programmer; sold separately, integrates natively into Visual Studio and VS Code
- [[GitHub Enterprise]] — modern Microsoft-vendor source + CI/CD + Advanced Security platform; modern alternative to ADO
- [[SQL Server]] — bundled in dev/test software (Standard or Enterprise depending on tier); the largest non-IDE value of a VS Subscription
- [[Windows Server]] — bundled in dev/test software; same dev/test-only restriction
- [[Azure App Service]] / [[Azure Functions]] / [[Azure Kubernetes Service]] / [[Azure SQL]] — Azure deployment targets with native VS publishing tooling
- [[Microsoft Entra ID]] — identity provider for VS subscription assignment via the admin portal
- [[Developer]] — primary role; Visual Studio is the default IDE for Microsoft-stack developers

## External links

- [Visual Studio (product home)](https://visualstudio.microsoft.com/)
- [Visual Studio subscriptions and benefits](https://visualstudio.microsoft.com/subscriptions/)
- [Visual Studio pricing](https://visualstudio.microsoft.com/vs/pricing/)
- [Visual Studio Product Lifecycle and Servicing (Microsoft Learn)](https://learn.microsoft.com/en-us/visualstudio/productinfo/vs-servicing)
- [What's new in Visual Studio 2026 (Microsoft Learn)](https://learn.microsoft.com/en-us/visualstudio/releases/2026/release-notes)
- [Visual Studio 2022 lifecycle (Microsoft Learn)](https://learn.microsoft.com/en-us/lifecycle/products/visual-studio-2022)
- [Visual Studio Subscriptions documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/visualstudio/subscriptions/)
- [Compare Visual Studio editions and benefits](https://visualstudio.microsoft.com/vs/compare/)
- [Visual Studio Subscriptions admin portal](https://manage.visualstudio.com/)
- [Visual Studio subscriber portal](https://my.visualstudio.com/)
