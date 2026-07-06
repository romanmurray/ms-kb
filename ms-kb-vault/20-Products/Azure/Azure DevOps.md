---
type: product
suite: Azure
category: devops
pillars: [Azure]
deployment-model: [cloud]
in-skus: [Visual-Studio-Enterprise, Visual-Studio-Professional, Visual-Studio-Test-Professional]
aliases: [ADO, Azure DevOps Services, Azure DevOps Server, VSTS, Visual Studio Team Services]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[GitHub Enterprise]]"
  - "[[Azure App Service]]"
  - "[[Azure Functions]]"
  - "[[Azure Kubernetes Service]]"
  - "[[Azure Container Apps]]"
  - "[[Azure Virtual Machines]]"
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Defender for Cloud]]"
tags: [product, azure, devops, ci-cd, alm]
url: https://learn.microsoft.com/en-us/azure/devops/
---

# Azure DevOps

> **Microsoft's pre-GitHub-acquisition end-to-end ALM / DevOps suite.** Five integrated services — **Azure Boards** (work items, Kanban, sprints), **Azure Repos** (Git + legacy TFVC), **Azure Pipelines** (CI/CD), **Azure Test Plans** (manual + exploratory test management), and **Azure Artifacts** (package feeds). Sold as Azure DevOps **Services** (SaaS, `dev.azure.com`) or Azure DevOps **Server** (on-prem, formerly Team Foundation Server / TFS). Licensed per-user at $6/user/month (Basic) after the first 5 free users, with Test Plans as a premium tier at $52/user/month; Visual Studio subscriptions and GitHub Enterprise licenses both bundle ADO Basic. **Strategically in low-investment mode** — Microsoft's net-new DevOps investment concentrates on [[GitHub Enterprise]] + GitHub Actions + GitHub Advanced Security + GitHub Copilot, but ADO continues to receive selective platform updates including the **Azure DevOps MCP Server** (early 2026) for Copilot integration with Boards / Pipelines / Repos. ADO is fully supported with no announced retirement timeline; most new feature work ships in GitHub first or only. Existing ADO customers can stay indefinitely.

## What it is

Azure DevOps is the consolidated successor to Team Foundation Server (TFS) and Visual Studio Team Services (VSTS) — a single product surface covering the full software-delivery lifecycle. Five services, independently adoptable but designed to integrate:

### Azure Boards

Work-item tracking: epics, features, user stories, tasks, bugs, with configurable workflows, Kanban boards, sprint planning, and backlog prioritization. Built on a flexible work-item type system (customize fields, states, transitions per project). Integrates with [[Azure Repos]] / GitHub repos for commit-to-work-item linking. Comparable to Jira in scope but tightly integrated with the rest of ADO.

### Azure Repos

Git hosting (and legacy TFVC / centralized version control for customers with TFS heritage). Pull requests, branch policies (require reviewers, linked work item, passing build), code search, protected branches, and integration with Pipelines. Functionally equivalent to GitHub / GitLab / Bitbucket for Git workflow; TFVC is unique to ADO and essentially frozen.

### Azure Pipelines

CI/CD engine — **YAML-based pipelines** (modern) or **classic UI pipelines** (legacy). Supports Windows, Linux, macOS build agents (Microsoft-hosted and customer self-hosted), 1000+ marketplace tasks, deployment to virtually any target (Azure, AWS, GCP, on-prem), multi-stage release pipelines with approvals. The most-used ADO service. Free tier: 1 parallel Microsoft-hosted job + 1,800 minutes/month for private projects (10 parallel + unlimited minutes for public projects); beyond that, purchase additional parallel jobs.

### Azure Test Plans

Manual test-case management, exploratory testing, test suites, test plans linked to work items and pipelines. Premium-tier — significantly more expensive per-user than Basic. Adopted mainly by QA-heavy organizations in regulated verticals.

### Azure Artifacts

Package feeds — NuGet, npm, Maven, Python (PyPI), and universal packages. Used for publishing internal packages across projects within an organization. Competes with JFrog Artifactory, GitHub Packages, Sonatype Nexus. Free up to 2GB per organization; billed per-GB beyond that.

### Integrations (status-tagged)

- **[[Microsoft Entra ID]]** — SSO, conditional access, group-based permissions. *GA today.*
- **Azure subscription service connections** — Managed Identity or Service Principal-based auth from Pipelines to Azure resources. *GA today.*
- **GitHub integration** — mirror repos from GitHub to ADO (or vice-versa); GitHub-triggered pipelines; GitHub connection for Boards work-item linking. *GA today.*
- **[[Microsoft Defender for Cloud]] DevOps security** — CSPM for code repositories, secret scanning, IaC scanning; supports both ADO and GitHub. *GA today.*
- **Service connections for AWS, GCP, Kubernetes, Docker** — pipeline deployment to non-Azure targets. *GA today.*
- **ADO Server Jobs API** — self-hosted agent protocol for running on customer infrastructure. *GA today.*

## Pricing model

Per-user licensing + per-capacity licensing for pipelines and artifacts.

### What meters

- **User licenses:**
  - **Basic** — $6/user/month. Includes Boards, Repos, Pipelines access, Artifacts.
  - **Basic + Test Plans** — $52/user/month. Adds Test Plans; massive premium over Basic.
  - **Stakeholder** — free. Limited access — create bugs + view work items, but not full Boards / Repos. For PMs, execs, non-developer viewers.
  - **First 5 users free** on Basic — small team / startup entry point.
  - **[[Visual Studio]] subscribers** — [[Visual Studio Professional|Professional]] and [[Visual Studio Enterprise|Enterprise]] subscriptions bundle ADO Basic; Enterprise also bundles Test Plans. Don't double-count licenses for VS-subscribed developers.
  - **GitHub Enterprise users get free ADO access** — when a GHE-licensed user signs into ADO, the Microsoft billing system auto-detects the entitlement and waives the ADO Basic charge. Customers running GHE alongside ADO during migration commonly forget this; check the user list before quoting net-new ADO seats.
  - **Test Plans 30-day free trial** available before paid conversion.
- **Parallel pipeline jobs:**
  - **Microsoft-hosted parallel job** — $40/month per concurrent job; each job allocates build-minutes time on Microsoft's hosted agents.
  - **Self-hosted parallel job** — $15/month per concurrent job; allows the customer to run agents on their own infrastructure (VMs, containers, on-prem) with unlimited minutes.
  - **Free tier** — 1 parallel Microsoft-hosted + 1,800 minutes/month for private projects; 10 parallel + unlimited minutes for public projects.
- **Azure Artifacts storage:**
  - **Free** — up to 2GB per organization.
  - **Beyond 2GB** — tiered per-GB pricing (verify current rates; cost grows for large binary artifacts).

### Commercial levers

- **Visual Studio subscriptions** — Enterprise-heavy shops typically already own VS Enterprise licenses; ADO Basic and Test Plans come bundled. Check VS entitlements before quoting standalone ADO licenses.
- **Self-hosted agents on cheaper VMs** — Microsoft-hosted agents are $40/month per parallel job; customers running high pipeline volumes can be dramatically cheaper hosting agents on [[Azure Virtual Machines|Spot VMs]] ($15/month + VM cost, which can be near-zero on Spot). The break-even is typically 4-6 concurrent jobs.
- **Free tier stretch** — small teams fit inside the 5-user + 1-parallel-job free grants indefinitely; consulting / partner-access users can use Stakeholder-free to participate without license cost.
- **No Hybrid Benefit** — ADO is a SaaS service; no BYOL equivalent applies.

### Sizing estimates

ADO cost for a typical 50-user development team: 50 × $6 = $300/month user licenses (minus Visual Studio-subscribed developers — often half the team) + 3-5 parallel Microsoft-hosted pipeline jobs ($120-200/month) + minimal Artifacts storage. Total typical: $400-700/month for a mid-sized team. Test Plans can double the cost if rolled out broadly. **Don't forget VS entitlements** — many Microsoft-shop customers overpay by not counting their VS Enterprise inclusions.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure DevOps** (this note) | Microsoft's pre-GitHub-acquisition ALM / DevOps suite | [[GitHub Enterprise]] | **The critical modern distinction.** Microsoft's strategic DevOps investment is in GitHub — Actions, Advanced Security, Copilot, Enterprise Cloud. Azure DevOps is stable, supported, receiving security updates, but in maintenance mode for net-new feature development. New customers usually start on GitHub; existing ADO customers stay on ADO until migration makes economic sense. Not an urgent migration; *is* a direction-of-travel signal. |
| **Azure DevOps Services** | SaaS at `dev.azure.com` | Azure DevOps Server | **Services** = SaaS (this note's primary focus). **Server** = on-prem / customer-hosted, formerly Team Foundation Server. Server still supported but legacy; no new-customer Server deployments typically make sense. Migrations path is Server → Services (cloud lift). |
| **Azure DevOps Server / TFS** | On-prem ALM server | Azure DevOps Services | Same product family, on-prem topology. TFS rebranded to Azure DevOps Server in 2019. Update cycles are slower than Services; strongly recommend migration to Services for active installs. |
| **Visual Studio subscriptions** | IDE + ADO bundle | Azure DevOps (standalone) | VS Professional / Enterprise subscriptions **include** ADO Basic and (Enterprise only) Test Plans entitlements. Customers on VS Enterprise often don't need separate ADO licenses for their developers. |
| **Azure Pipelines (standalone)** | The CI/CD component of ADO | Full Azure DevOps | Pipelines is **sold as part of ADO** — customers license Basic and use Pipelines + Boards + Repos as a bundle. There's no "just buy Pipelines" SKU; the free tier gives standalone-ish access, but production use pulls in ADO licensing. |
| **Azure Test Plans (standalone)** | Premium test-management component | Full ADO Basic | Test Plans is **an add-on tier** on top of Basic. Not a separate product, but its $52/user/month pricing is a large jump from Basic's $6 — worth calling out separately. |
| **Jira / Bitbucket / Bamboo (Atlassian)** | Competing ALM stack | ADO | Atlassian's toolchain: Jira for work tracking, Bitbucket for Git, Bamboo (Enterprise / Data Center only) or GitHub Actions-equivalent for CI. Common ADO competitor in non-Microsoft-shop accounts. See VAR positioning. |
| **GitLab** | Integrated DevOps platform (Git + CI/CD + issues + packages) | ADO or GitHub | GitLab is closer to ADO or GitHub-Enterprise in scope than to any single sub-service. Strong self-hosted story. Competitive with ADO in accounts looking at all-in-one. |
| **Jenkins + Git (GitHub / Bitbucket / self-hosted)** | Unbundled toolchain | ADO Pipelines | Jenkins is the legacy CI/CD workhorse for many enterprises; ADO replaces it with a modern integrated alternative. Not directly competitive anymore — teams running Jenkins-plus-Git today are consolidation candidates for ADO or GitHub. |

**Rule of thumb for new deals:** GitHub Enterprise is Microsoft's forward answer. Azure DevOps is Microsoft's stable answer. Choose GitHub for greenfield; choose ADO when there's an existing investment or a specific preference (Boards customizability, TFVC migration needs). Either is a supported choice — not an either-or that requires migration in a quoted deal.

## Where it surfaces

- **dev.azure.com** — primary web UI (SaaS). *GA.*
- **Azure DevOps CLI** — `az devops` command family in Azure CLI. *GA.*
- **Visual Studio / VS Code integrations** — work-item linking, pull requests, pipelines. *GA.*
- **ADO REST API + Webhooks** — full programmatic access. *GA.*
- **Azure DevOps Server admin UI** — on-prem installations. *GA.*
- **GitHub connections** — cross-SCM triggering + work-item linking. *GA.*
- **Microsoft Defender portal** — Defender for Cloud DevOps security surface for ADO connections. *GA.*

## Recommended companions

- [[Microsoft Entra ID]] — SSO for ADO organization access; group-sync for team membership automation.
- [[Microsoft Defender for Cloud]] DevOps security — secret scanning, code scanning, IaC misconfiguration detection on ADO repos.
- Self-hosted agents on [[Azure Virtual Machines]] Spot VMs — high-pipeline-volume customers.
- [[GitHub Enterprise]] cross-SCM — many teams maintain both; ADO for legacy repos, GitHub for new.
- Any Azure compute target — [[Azure App Service]], [[Azure Kubernetes Service]], [[Azure Container Apps]], [[Azure Functions]], [[Azure Virtual Machines]] are the typical Pipelines deployment destinations.

## VAR positioning

- **The honest direction-of-travel message: GitHub is the forward story.** Microsoft's DevOps investment has shifted to GitHub since the 2018 acquisition. GitHub Actions, GitHub Advanced Security, GitHub Copilot, GitHub Issues' continued evolution — these get net-new feature investment. Azure DevOps is fully supported, but in maintenance mode from a feature-development standpoint. For greenfield customer DevOps selections in 2026, GitHub Enterprise is usually the right recommendation; ADO is a valid choice but with the understanding that feature velocity will be slower.
- **Existing ADO customers: no forced migration.** Microsoft has not announced (and is not expected to announce) an end-of-life for Azure DevOps Services. Customers with substantial ADO investment — customized Boards workflows, TFVC repositories, thousands of pipelines, tight integrations — should not feel urgency to migrate. The migration cost exceeds the benefit for most mature deployments. Position ADO support as stable and long-term; migrations are optional, not mandated.
- **Parallel-jobs are the variable-cost lever.** Microsoft-hosted parallel jobs at $40/month per concurrent job are convenient but expensive at scale. Customers running high pipeline concurrency (>5 parallel jobs continuously) should evaluate self-hosted agents on [[Azure Virtual Machines]] — $15/month per parallel job license + VM cost (especially Spot VMs) typically saves 40-60% on hosted-agent bills. This is a services engagement with clear ROI.
- **Visual Studio Enterprise entitlements hide savings.** Many Microsoft-shop customers have VS Enterprise subscriptions for developers — these already include ADO Basic and Test Plans entitlements. Before quoting ADO user licenses, check VS subscription coverage. For a 50-developer team with VS Enterprise, actual net-new ADO license cost can be near zero.
- **Test Plans is the expensive tier — justify before quoting.** At $52/user/month, Test Plans is 8-9× Basic's cost. Only regulated-industry QA organizations (pharma validation, aerospace, medical devices) or organizations with heavy manual-testing-cycle needs justify it. For most customers, automated tests in Pipelines + bug-as-work-item tracking in Boards is sufficient; don't reflexively quote Test Plans.
- **Defender for DevOps unifies security across ADO + GitHub.** For customers on both SCMs (common during migration), Defender for Cloud's DevOps security surface provides unified secret scanning, code scanning, and IaC scanning. Quote Defender for Cloud alongside the DevOps conversation when security is in-scope.
- **Competitive landscape:**
  - **GitHub Enterprise** — Microsoft's preferred DevOps story for new customers; covered separately. GitHub + Actions + Advanced Security + Copilot is the Microsoft modern DevOps bundle.
  - **Atlassian (Jira + Bitbucket + Bamboo/Compass)** — the dominant ADO competitor in non-Microsoft-shop accounts; strong Jira presence in enterprise PM. Wins in accounts already heavily invested in Jira; loses on integrated CI/CD (Bamboo Server is EoL in 2024; Bitbucket Pipelines is less mature than ADO Pipelines or GitHub Actions).
  - **GitLab** — integrated DevOps-in-one-product platform; strong self-hosted story; popular in security-conscious and open-source-friendly organizations. Competitive with ADO and GitHub in accounts seeking consolidation.
  - **Jenkins + GitHub/Bitbucket** — the legacy unbundled stack still runs in many enterprises; maintenance burden is rising as Jenkins ages. Consolidation into ADO or GitHub is a common migration.
  - **CircleCI / Travis CI / Buildkite** — CI-focused alternatives; pair with GitHub or GitLab SCM. Wins in developer-experience-focused teams; loses on integrated ALM scope.
- **Positioning vs those competitors:** ADO's honest strength today is **stability and deep integration for existing Microsoft-shop customers** — Azure service connections, Entra SSO, Visual Studio entitlements, Defender for DevOps governance. For greenfield, GitHub's strength outweighs ADO's — Copilot, Advanced Security, Actions ecosystem, faster feature velocity. **Where ADO wins:** accounts with substantial TFVC or long-standing ADO investment, teams preferring ADO's Boards customization over GitHub Issues / Projects v2, .NET-heavy shops with deep VS Enterprise bundles. **Where GitHub wins:** essentially every greenfield DevOps conversation in 2026.
- **Don't recommend ADO over GitHub for greenfield without a specific reason.** A reflexive "Azure customer → Azure DevOps" recommendation is increasingly miscalibrated with Microsoft's direction of travel. Lead with GitHub Enterprise for new customer DevOps deals; fall back to ADO when the customer has specific existing ADO investments to preserve, or a genuine Boards / TFVC / VS-Enterprise-entitlement reason to stay.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[GitHub Enterprise]] — Microsoft's forward DevOps story; strategic successor to ADO for new customers
- [[Azure App Service]] / [[Azure Functions]] / [[Azure Kubernetes Service]] / [[Azure Container Apps]] / [[Azure Virtual Machines]] — typical deployment targets for ADO Pipelines
- [[Microsoft Entra ID]] — SSO and group-based permissions for ADO organizations
- [[Microsoft Defender for Cloud]] — DevOps security surface (secret + code + IaC scanning) across ADO and GitHub

## External links

- [Azure DevOps documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/devops/)
- [Azure DevOps pricing](https://azure.microsoft.com/en-us/pricing/details/devops/azure-devops-services/)
- [Azure Pipelines overview](https://learn.microsoft.com/en-us/azure/devops/pipelines/get-started/what-is-azure-pipelines)
- [Azure DevOps features timeline (release notes)](https://learn.microsoft.com/en-us/azure/devops/release-notes/)
- [GitHub vs Azure DevOps comparison](https://learn.microsoft.com/en-us/devops/what-is-devops)
