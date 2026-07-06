---
type: product
suite: Security
category: risk-and-compliance
pillars: [Security]
deployment-model: [cloud]
in-skus: [M365-E5, O365-E3, O365-E5, Purview-Suite]
aliases: [eDiscovery, Advanced eDiscovery, Purview eDiscovery, eDiscovery Premium, eDiscovery Standard]
part-of:
  - "[[Microsoft Purview]]"
related:
  - "[[Microsoft Purview]]"
  - "[[Microsoft Purview Audit]]"
  - "[[Microsoft Purview Data Lifecycle Management]]"
  - "[[Microsoft Purview Insider Risk Management]]"
  - "[[Microsoft Purview Communication Compliance]]"
  - "[[Microsoft Purview DSPM for AI]]"
  - "[[Microsoft 365 E3]]"
  - "[[Office 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft Purview Suite]]"
prerequisites:
  - "[[Microsoft 365 E3]]"
  - "[[Office 365 E3]]"
  - "[[Microsoft 365 E5]]"
tags: [product, security, purview, risk-and-compliance, ediscovery]
url: https://learn.microsoft.com/en-us/purview/ediscovery
---

# Microsoft Purview eDiscovery

> **Legal hold, search, and export for M365 content.** The Microsoft-native answer to litigation, regulatory investigation, and internal-investigation discovery workflows. Two tiers: **Standard** (search + hold + export, in [[Microsoft 365 E3]]) and **Premium** (review sets, analytics, predictive coding, deposition support, in [[Microsoft 365 E5]] / [[Microsoft Purview Suite]]). Part of the **Risk and Compliance pillar of [[Microsoft Purview]]**.

## What it is

eDiscovery is the legal-process surface for M365 data. When a lawsuit, regulatory subpoena, or internal investigation hits, the organization's legal team (or outside counsel) needs to:

1. **Preserve** data from identified custodians (hold)
2. **Find** responsive data through keyword + metadata + concept search
3. **Cull** irrelevant data down to a review set
4. **Review** what's left for relevance / privilege / redaction
5. **Produce** the remaining responsive documents in a legally acceptable format

Purview eDiscovery covers all five phases for M365 content (Exchange, SharePoint, OneDrive, Teams chat, Teams meetings, Yammer/Viva Engage, Copilot prompts + responses via [[Microsoft Purview DSPM for AI]] integration). It does **not** cover non-M365 content — for that, most customers export from Purview to a dedicated review tool (Relativity, Exterro) where review happens alongside data from other sources.

### Standard vs Premium

| Capability | Standard | Premium |
|---|---|---|
| Legal hold (content locations) | ✅ | ✅ |
| Keyword + metadata search | ✅ | ✅ |
| Export (PST / EDRM XML) | ✅ | ✅ |
| Custodian management | — | ✅ |
| Case-centric workflow | — | ✅ |
| Review sets with coding / tagging | — | ✅ |
| Near-duplicate + email threading | — | ✅ |
| Predictive coding (TAR / CAL) | — | ✅ |
| Communications / chat reconstruction | — | ✅ |
| Copilot / AI content preservation | — | ✅ (via DSPM for AI integration) |
| Legal-hold notifications to custodians | — | ✅ |

**Practical read:** Standard is search + hold. Premium is a real eDiscovery platform. Any customer with more than ad-hoc litigation volume needs Premium.

## Cost model

- **eDiscovery Standard** — bundled in [[Microsoft 365 E3]] / [[Office 365 E3]] (no incremental license cost for customers on E3)
- **eDiscovery Premium** — bundled in [[Microsoft 365 E5]] ($60 /user/month since July 2026), [[Microsoft Purview Suite]] ($12 /user/month add-on on top of E3), or E5 eDiscovery standalone add-on (less common; check partner catalog for current pricing)
- **Custodian licensing** — Premium requires the **custodian** to be licensed with a qualifying SKU, not the reviewer. Put E5 Compliance on the people whose data might be searched, not the legal-ops team doing the searching.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Purview eDiscovery** (this note) | Legal-process search / hold / review for **M365 content** | Third-party eDiscovery platforms | M365-native; exports out to Relativity/Exterro when cross-platform review is needed |
| **[[Microsoft Purview Audit]]** | Tenant-wide admin + user activity logs | eDiscovery | Audit answers "who did what when" (action log); eDiscovery answers "what content exists" (data) |
| **Content Search** (legacy / Security portal) | Older cross-tenant search UI | eDiscovery Standard | Content Search is being merged into eDiscovery Standard workflow; same underlying service, different UI |
| **[[Microsoft Purview Data Lifecycle Management]]** | Retention + deletion policies | eDiscovery | DLM *retains* data to be discoverable; eDiscovery *queries* retained data. DLM is a prereq for defensible deletion. |
| **In-Place Hold / Litigation Hold** (legacy Exchange features) | Older Exchange-only preservation | eDiscovery Hold | Litigation Hold still works but is being deprecated in favor of eDiscovery-based holds |

**Rule of thumb:** Audit = *activity*. eDiscovery = *content*. DLM = *retention* (the substrate both ride on). A defensible eDiscovery program needs all three.

## Where it surfaces

- **Microsoft Purview portal** — `purview.microsoft.com` → eDiscovery (primary admin + case UI)
- **Microsoft 365 admin center** — license assignment
- **Legal hold notification surface** — email notifications to custodians (Premium only), tracked acknowledgment
- **Compliance API / Microsoft Graph** — programmatic case + hold management for customers integrating eDiscovery into external matter-management systems
- **End-user surfaces** — generally invisible; custodians receive hold notifications and have their mailbox / OneDrive silently placed on hold

## Prerequisites

- **Standard:** [[Microsoft 365 E3]] / [[Office 365 E3]] for all custodians whose data might be searched
- **Premium:** [[Microsoft 365 E5]] or [[Microsoft Purview Suite]] (on E3 base) for custodians

## Recommended companions

Not licensing prerequisites — but eDiscovery coverage has gaps without them:

- Reviewer / legal-ops accounts need eDiscovery role assignment in Purview (eDiscovery Manager, Reviewer, Custodian)
- For Teams content preservation: Teams chat / channel preservation is on by default; ephemeral meeting content (chat, transcripts, recordings) needs appropriate retention configured in DLM
- For Copilot / AI content preservation: DSPM for AI deployed via [[Microsoft Purview DSPM for AI]] — integrates Copilot prompt/response content into eDiscovery case scope

## VAR positioning

- **Regulated-industry deals are the bread and butter.** Financial services (17a-4 / SEC rule compliance), healthcare (HIPAA / 21 CFR Part 11), legal (practice-management compliance), government contractors (CMMC evidence handling) — all need defensible eDiscovery. Purview Premium is a direct answer. Attach with [[Microsoft Purview Audit|Audit Premium]] (long audit retention is part of the same story) and [[Microsoft Purview Data Lifecycle Management|DLM]] (retention substrate).
- **Premium vs Standard is the usual sales decision.** Many customers on E3 think "we have eDiscovery" and don't realize Standard is search + hold only — they hit the wall at first significant litigation when there's no review-set workflow. Sales motion: ask "how do your legal-ops people review search hits today?" If answer is "we export to Relativity" → Premium upgrades that workflow. If answer is "we've never had a serious matter" → Standard may be enough; flag the upgrade path.
- **E5 Compliance ($12) beats full E5 for legal-only buyers.** When the buying committee is legal + compliance + HR, not the broader security team, E5 Compliance is almost always the right SKU. $12/user/month covers eDiscovery Premium, Audit Premium, IRM, Communication Compliance, DLM, DSPM, DSPM for AI. No need for full E5 ($21 incremental gap) unless the customer also wants Defender XDR / Teams Phone / Power BI Pro.
- **Custodian licensing gotcha.** Customers sometimes try to buy Premium for the 20-person legal team only. Doesn't work — **custodians** need the license (the people whose data is being searched), not the reviewers. Model the quote against full-workforce custodian coverage, not legal-team headcount. This is a frequent quote-blow-up surprise; lead with it.
- **Retention is a Premium prerequisite in practice.** Customers who buy Premium without a mature [[Microsoft Purview Data Lifecycle Management|DLM]] retention story end up with gaps — deleted mail pre-hold, missing Teams chat beyond default retention, no Copilot prompt preservation without DSPM for AI. Position DLM + eDiscovery Premium as a pair; don't quote eDiscovery Premium solo.
- **Copilot / Agent 365 is a 2026 compliance vector.** Legal teams are starting to ask "can we discover Copilot prompts in litigation?" The answer is yes — via [[Microsoft Purview DSPM for AI]] integration into eDiscovery Premium. This is a forward-leaning pitch for regulated customers who are evaluating AI adoption — frame eDiscovery Premium as the "we can survive discovery on our AI usage" answer.
- **Competitive landscape:**
  - **Relativity** — the incumbent; dominant in law-firm and corporate-legal markets; richest review features; cross-platform data ingest (not just M365). Purview wins on **M365-native preservation** (no data export needed for M365 matters) and **price** (Premium is bundled into E5 Compliance, Relativity is per-GB). Loses on **cross-platform breadth** and **pure review-tool UX**.
  - **Exterro** — legal-ops platform (Fusion) combining eDiscovery with matter management, information governance, and privacy workflow. Purview overlaps on eDiscovery; Exterro wins on the broader legal-ops integration story. For customers standardizing on Exterro as the matter-management backbone, Purview still plays in preservation + initial search, then exports to Exterro for review.
  - **OpenText (eDiscovery / Axcelerate / Magellan)** — post-acquisition OpenText owns several former eDiscovery lines (Recommind, Axcelerate). Strong in regulated-enterprise deployments that standardize on OpenText. Purview wins on M365 integration + pricing; loses on the OpenText ecosystem lock-in (information management + records + discovery on one vendor).
  - **Everlaw** — newer cloud-native competitor gaining share in mid-market. Clean UX, strong analytics. Purview wins on M365 preservation + bundled pricing; Everlaw wins on cross-platform review UX.
- **Positioning vs competitors:** Microsoft's wedge is **"your M365 data stays in M365."** No data export for routine matters; preservation and initial search are native; review can either stay in Purview Premium (good enough for many matters) or export to Relativity/Exterro/Everlaw for matters that need them. For Microsoft-shop customers that's a real differentiator. **Where Microsoft loses:** serious litigation shops with high matter volume and complex review workflows still prefer Relativity's review environment. Purview Premium has closed much of the gap since 2023 but hasn't fully caught up on review-UX and cross-platform depth.

## Related

- [[Microsoft Purview]] — the umbrella portfolio; eDiscovery is Risk and Compliance pillar
- [[Microsoft Purview Audit]] — sibling product; activity-log side of the same legal-process story
- [[Microsoft Purview Data Lifecycle Management]] — retention substrate; required for defensible discovery
- [[Microsoft Purview Insider Risk Management]] — handoff surface for matters that originate as insider-risk cases
- [[Microsoft Purview Communication Compliance]] — handoff surface for matters that originate as message supervision
- [[Microsoft Purview DSPM for AI]] — Copilot / AI content preservation feeds eDiscovery case scope
- [[Microsoft 365 E3]] / [[Office 365 E3]] — Standard is bundled here
- [[Microsoft 365 E5]] / [[Microsoft Purview Suite]] — Premium is bundled here

## External links

- [eDiscovery docs (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/ediscovery)
- [eDiscovery Premium vs Standard comparison](https://learn.microsoft.com/en-us/purview/ediscovery-new-limits)
- [Microsoft Purview product page](https://www.microsoft.com/en-us/security/business/microsoft-purview)
