---
type: product
suite: Azure
category: devops
pillars: [Azure]
deployment-model: [cloud, on-prem]
aliases: [GHEC, GitHub Enterprise Cloud, GitHub Enterprise Server, GHES, GitHub]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure DevOps]]"
  - "[[GitHub Copilot]]"
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Defender for Cloud]]"
vendor: Microsoft
status: ga
tags: [product, devops, github, ci-cd, alm]
url: https://github.com/enterprise
---

# GitHub Enterprise

> **Microsoft's strategic DevOps platform** — acquired June 2018, run as a separate brand, and the destination Microsoft now points net-new DevOps work toward (over [[Azure DevOps]], which is in maintenance mode). Five product surfaces under one umbrella: **repositories** (Git hosting, pull requests, branch policies, code review), **Issues + Projects** (lightweight work tracking), **GitHub Actions** (CI/CD), **GitHub Packages** (artifact registry), **GitHub Codespaces** (cloud dev environments), plus the security and AI add-ons **GitHub Advanced Security** (now split into Secret Protection + Code Security) and **[[GitHub Copilot]]** (Business / Enterprise tiers). Sold as **Enterprise Cloud** (`github.com`, SaaS) or **Enterprise Server** (self-hosted, customer-managed VM/Kubernetes appliance). **Buyable through Microsoft volume agreements** (EA, MCA-E, CSP) for unified billing alongside Azure consumption — same product, different procurement path. Most enterprise GitHub deals route through Microsoft for the billing simplification.

## What it is

A consolidated developer platform centred on Git hosting, with adjacent capabilities for the full software-delivery lifecycle. The seven core surfaces:

### Repositories

Git hosting at unlimited scale per organization. Pull requests with required reviewers, branch protection rules (require passing checks, signed commits, linear history), code owners (auto-assign reviewers from CODEOWNERS file), and code search (now backed by a native semantic-search index). The durable foundation — every other surface assumes repos as the source of truth.

### Issues + Projects

Lightweight work tracking. **Issues** are a flat thread-style work-item primitive (label, assignee, milestone, linked PR). **Projects (V2)** layers Kanban / table / roadmap views on top of issues + PRs, with custom fields and saved views. Less feature-rich than Jira or Azure Boards but tightly coupled to the code surface — the dominant work tracker for cloud-native / OSS teams.

### GitHub Actions

CI/CD engine — YAML workflow files in `.github/workflows/`, triggered on push / PR / schedule / external event. Microsoft-hosted runners (Ubuntu, Windows, macOS, including ARM and GPU SKUs); customer-hosted runners for self-managed compute. **40,000+ marketplace actions** for common build/deploy steps. Free CI/CD minutes per plan tier; metered overage beyond.

### GitHub Packages

Package registry — npm, Maven, NuGet, RubyGems, Docker / OCI containers, and a generic Container registry. Used for publishing internal packages within an organization. Competes with [[Azure DevOps]] Artifacts, JFrog Artifactory, Sonatype Nexus.

### GitHub Codespaces

Cloud dev environments — a VS Code-in-the-browser (or VS Code desktop attached to a remote workspace) running on a containerized dev environment defined in `.devcontainer/`. Per-hour compute + per-GB storage metering. Use cases: zero-setup onboarding, consistent dev environments, ephemeral PR review environments.

### GitHub Advanced Security (Secret Protection + Code Security)

**Repackaged April 2025** — historically sold as a single "GitHub Advanced Security" add-on; now split into two independently-priced products:

- **Secret Protection** ($19 USD per active committer per month) — push protection (block commits containing secrets), secret scanning across history, secret-finding partner integrations
- **Code Security** ($30 USD per active committer per month) — CodeQL static analysis, dependency review on PRs, Dependabot security updates, security advisories

Customers can buy either independently or both together. The legacy "GitHub Advanced Security" SKU (combined, $49/active committer/month historical) is still honoured for existing contracts but new sales are on the split SKUs.

### [[GitHub Copilot]] (org-tier add-ons)

AI pair-programming, sold separately:

- **Copilot Business** — $19 USD per granted seat per month. Org policies, IP indemnification, content exclusion.
- **Copilot Enterprise** — $39 USD per granted seat per month. Adds Copilot in github.com (PR summaries, knowledge-base grounding), Copilot Coding Agent, fine-tuned models.

See `[[GitHub Copilot]]` for full tier breakdown.

## Pricing model

Per-user license tiers + metered add-ons + consumption-billed Codespaces and Actions overage.

### Plan tiers

- **Free** — $0/month. Unlimited public + private repos, 2,000 Actions minutes/month, 500 MB Packages storage, community support.
- **Team** — $4 USD per user per month (first-12-months promotional rate as of April 2026 — verify current standard rate before quoting renewals). Advanced collaboration (protected branches, code owners, draft PRs), 3,000 Actions minutes/month, 2 GB Packages storage, Codespaces access, web support.
- **Enterprise (Cloud)** — $21 USD per user per month (first-12-months promotional rate as of April 2026). SAML SSO via [[Microsoft Entra ID]], audit logs, IP allow lists, SOC 2 / ISO compliance posture, 50,000 Actions minutes/month, 50 GB Packages storage, premium support.
- **Enterprise (Server)** — same per-seat economics; pricing negotiated through Microsoft / GitHub sales for the self-hosted appliance. Customer runs GitHub on their own infrastructure (VM, Kubernetes, on-prem hardware).

Promotional pricing typically applies for the first 12 months; the post-promo rate is higher. Always quote against the current pricing page and confirm renewal-rate posture.

### Add-ons (metered separately)

- **GitHub Secret Protection** — $19 / active committer / month
- **GitHub Code Security** — $30 / active committer / month
- **GitHub Copilot Business** — $19 / granted seat / month
- **GitHub Copilot Enterprise** — $39 / granted seat / month
- **GitHub Codespaces** — starting at $0.18 / hour compute + $0.07 / GB-month storage; varies by machine type
- **Actions overage** — billed per-minute beyond plan tier allowance (Linux cheapest, macOS most expensive, Windows in between)
- **Packages overage** — beyond included storage / data transfer per tier

### "Active committer" is not the same as "user"

GHAS pricing is per **active committer** — a unique account that pushed at least one commit to a repo with the add-on enabled in the billing period. A 1,000-user GitHub Enterprise org with 200 actual committers pays GHAS on 200, not 1,000. This commonly surprises customers who assume per-seat parity with the base plan; it's a meaningful cost lever in their favour.

## Cloud vs Server

| | Cloud (GHEC) | Server (GHES) |
|---|---|---|
| **Hosting** | github.com (Microsoft-managed SaaS) | Customer infrastructure (VM, Kubernetes, AWS/Azure/GCP/on-prem) |
| **Setup** | Org provisioning + seat assignment | Appliance install, capacity planning, patching, backup ownership |
| **Update cadence** | Continuous (Microsoft pushes) | Quarterly major releases; customer schedules upgrades |
| **Latest features** | First | 1–2 quarters lag (some features Cloud-only — e.g., Copilot Workspace, Codespaces) |
| **Compliance posture** | SOC 2 / ISO / FedRAMP Moderate (GitHub Enterprise Cloud with managed users), commercial cloud only — *no GCC variant today* | Customer controls everything; suits classified / air-gapped / sovereign-cloud workloads |
| **Cost driver** | Per-user license only | License + customer-side ops (compute, storage, ops headcount) |

**Default answer is Cloud.** Move to Server only when there's a specific compliance, sovereignty, or air-gap requirement that Cloud can't meet. The ops burden of running GHES is real — customers routinely under-budget for upgrade windows, backup/restore testing, and HA storage.

## Microsoft volume licensing

GitHub is Microsoft-owned, but **GitHub Enterprise is not part of M365 / Azure consumption** — it's a distinct product purchased per-seat. What Microsoft does provide is procurement integration:

- **Enterprise Agreement (EA) + MCA-E** — GitHub Enterprise (and Copilot Business / Enterprise) purchasable as line items, billed alongside Azure consumption. Single invoice, single contract, customer's existing EA price level applies.
- **Cloud Solution Provider (CSP)** — partner-led; same products available through CSP partners.
- **Azure subscription federation** — GitHub Enterprise Cloud organizations can use Azure-billed Codespaces and Actions consumption against an Azure subscription, consolidating that compute spend into the customer's Azure invoice.

**Procurement path doesn't change the product** — GHEC purchased through Microsoft EA is the same SaaS service as GHEC purchased direct from github.com. The value is billing simplification + EA price-level alignment, not feature parity.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **GitHub Enterprise** (this note) | Microsoft's strategic DevOps platform — repos, Actions, Packages, Codespaces, Advanced Security, Copilot | [[Azure DevOps]] | Both are Microsoft DevOps products. **Strategic direction = GitHub Enterprise** for new builds. ADO is in maintenance mode — fully supported, but most net-new investment lands in GitHub first. ADO migrations to GitHub are common; reverse migrations are not. |
| **[[Azure DevOps]]** | Pre-acquisition Microsoft ALM suite (Boards / Repos / Pipelines / Test Plans / Artifacts) | GitHub Enterprise | See above. ADO Boards retains a feature edge over GitHub Projects for heavyweight ALM (custom fields, fixed sprints, mature reporting); ADO Test Plans has no GitHub-side equivalent. ADO is the right call when those features are load-bearing. |
| **GitHub Free / Team** | Consumer / SMB tiers on github.com | GitHub Enterprise | Same product surface, fewer admin / compliance / security features. Enterprise tier is the Entra-SSO-required gate for most regulated customers. |
| **[[GitHub Copilot]]** | AI pair-programming product | GitHub Enterprise | Copilot is sold separately as Business or Enterprise add-on; not bundled with GitHub Enterprise base seats. Customers regularly assume GHE Enterprise includes Copilot — it doesn't. |
| **GitHub Advanced Security** (legacy combined SKU) | Pre-April-2025 single-SKU GHAS | Secret Protection + Code Security | Same capabilities, repackaged. Existing GHAS contracts honoured; new sales on the split SKUs (Secret $19 + Code Security $30). Quote against the customer's renewal date. |
| **GitLab / Bitbucket** | Competing developer platforms | GitHub Enterprise | Feature peers. GitLab's edge: built-in GitOps, single-vendor full-stack DevOps. Bitbucket's edge: Atlassian-suite integration (Jira, Confluence). GitHub's edge: Microsoft procurement + dominant OSS gravity + Copilot. |

**Rule of thumb:** if the customer is starting net-new DevOps work, recommend GitHub Enterprise. If they have a heavy ADO investment with deep Boards / Test Plans dependencies, leave ADO in place and add GitHub for the new repos. Forced migration is rarely the right call — most customers run both for a multi-year transition.

## Where it surfaces

- **github.com** — the primary surface; org admin, repo management, billing, settings
- **GitHub Enterprise admin console** — for GHES (self-hosted appliance management UI)
- **gh CLI** — `gh` command-line tool for repo / PR / Actions / Issues operations from the terminal
- **VS Code, [[Visual Studio]], JetBrains IDEs** — native GitHub integration (PR review, Issues, Codespaces, Copilot)
- **GitHub Mobile** — iOS / Android apps for notifications, code review, Issues
- **GitHub REST + GraphQL APIs** — full programmatic surface for automation and integrations

## VAR positioning

- **GitHub Enterprise + GHAS + Copilot is the modern-DevOps bundle.** The cleanest 2026 conversation: replace fragmented tooling (separate Git host + separate CI/CD + separate SAST + separate AI tooling) with the GitHub stack. EA billing alignment is the closer — customers consolidate procurement onto their existing Microsoft contract. Bundle ACV is meaningfully higher than GHE seats alone.
- **Don't position GitHub against Azure DevOps as competitive.** Microsoft sells both; sales motion is "right tool for the workload." GitHub for cloud-native, OSS-heavy, modern-pattern teams; Azure DevOps for heavyweight ALM, regulated industries with deep Boards/Test Plans usage, or customers mid-stream on existing ADO investments. Both are supported indefinitely. **Forced migration conversations alienate the customer.**
- **GHAS pricing flip (April 2025) is a renewal conversation.** Customers on legacy combined GHAS often save money moving to the split SKUs — if they only need Secret Protection ($19), the split is materially cheaper than the legacy combined ($49). Conversely, customers needing both can end up paying more (Secret $19 + Code Security $30 = $49, same; but separate billing). Quote both options at renewal and let the customer choose.
- **Copilot Business vs Enterprise is a 2× spend decision.** Business at $19 covers most developer workflows. Enterprise at $39 adds in-github.com features (PR summaries, knowledge-base grounding) and the Coding Agent. The 2× premium is justified for orgs that want Copilot inside the github.com web UI; not justified for orgs primarily using Copilot in the IDE. Don't default-quote Enterprise — start with Business and upsell.
- **Codespaces is a sleeper deal.** Customers with strict dev-environment standards (regulated industries, large monorepos, "first commit takes 3 days to set up the laptop"-type pain) get outsized value from Codespaces. Per-hour billing makes the ROI legible: spec out monthly active dev-hours × $0.18+ vs. weeks of onboarding ramp. Often easier to attach to an existing GHE deal than to sell separately.
- **GHES (self-hosted) is a regulated / sovereign deal.** Don't lead with GHES — most customers want Cloud. GHES surfaces only when there's an explicit compliance, sovereignty, or air-gap blocker. When it does, the customer typically also needs services for ops (HA, upgrade windows, backup/restore) which is real VAR scope.
- **Microsoft EA bundling is the procurement value.** No technical lift; pure billing simplification. For customers already on EA, defaulting GitHub Enterprise to "buy through Microsoft" is the friction-free path. For customers without an EA who buy GitHub direct from github.com, no migration urgency — they can move procurement at renewal if/when an EA gets stood up.

## Related

- [[Microsoft Azure]] — parent cloud platform; Microsoft owns GitHub, sells through Azure billing channels
- [[Azure DevOps]] — sister DevOps product; coexists, no forced migration
- [[GitHub Copilot]] — AI add-on tiers (Free / Pro / Pro+ / Business / Enterprise)
- [[Microsoft Entra ID]] — SSO + SCIM provisioning for GitHub Enterprise
- [[Microsoft Defender for Cloud]] — DevOps security posture management covers GitHub repos (CSPM, secret scanning, IaC scanning) alongside ADO

## External links

- [GitHub Enterprise overview](https://github.com/enterprise)
- [GitHub pricing (plan tiers)](https://github.com/pricing)
- [GitHub Advanced Security pricing](https://github.com/enterprise/advanced-security)
- [GitHub Copilot plans](https://github.com/features/copilot/plans)
- [GitHub Codespaces pricing](https://docs.github.com/en/billing/managing-billing-for-your-products/managing-billing-for-github-codespaces/about-billing-for-github-codespaces)
- [Buying GitHub Enterprise through Microsoft](https://learn.microsoft.com/en-us/azure/developer/github/github-billing-microsoft)
