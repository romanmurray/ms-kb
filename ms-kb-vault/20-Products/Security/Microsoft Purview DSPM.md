---
type: product
suite: Security
category: data-security
status: preview
pillars: [Security]
deployment-model: [cloud]
aliases: [DSPM, Purview DSPM, Microsoft Data Security Posture Management]
part-of:
  - "[[Microsoft Purview]]"
related:
  - "[[Microsoft Purview]]"
  - "[[Microsoft Purview DSPM for AI]]"
  - "[[Microsoft Purview Information Protection]]"
  - "[[Microsoft Purview Data Loss Prevention]]"
  - "[[Microsoft Purview Insider Risk Management]]"
  - "[[Microsoft Purview Compliance Manager]]"
  - "[[Microsoft Defender XDR]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft Purview Suite]]"
prerequisites:
  - "[[Microsoft 365 E5]]"
tags: [product, security, purview, dspm, data-security]
url: https://learn.microsoft.com/en-us/purview/data-security-posture-management
---

# Microsoft Purview DSPM

> **The unified Data Security Posture Management experience for the Purview data estate.** Merges the two prior Purview posture experiences — **DSPM (classic)** for data-estate posture and **[[Microsoft Purview DSPM for AI|DSPM for AI (classic)]]** for AI-interaction observability — into a single product. Data-posture is the trunk; AI observability joins as one surface among many (files, SharePoint, OneDrive, endpoints, SaaS, plus AI prompts / LLM responses). **Currently in preview, GA targeted early June 2026** per Microsoft message-center update MC1191257 (March 18, 2026 — slipped from the prior April/May target). Both classic experiences remain available alongside the new unified product during transition. Part of the **Data Security pillar of [[Microsoft Purview]]**. Licensed through [[Microsoft 365 E5]] or [[Microsoft Purview Suite]] — **same entitlement that already covers both classics**, no new SKU required.

## What it is

DSPM is Microsoft's data-security-posture product — it answers *where is sensitive data, who can access it, what risk does that create, what should I fix first*. The unified experience pulls signals from every Purview sub-product into one prioritized risk queue:

- **[[Microsoft Purview Information Protection]]** — where labeled sensitive content lives, label coverage gaps
- **[[Microsoft Purview Data Loss Prevention]]** — active DLP policies, policy-match volume, policy exceptions
- **[[Microsoft Purview Insider Risk Management]]** — user risk scores, anomalous data-movement events
- **Cloud storage posture** — SharePoint / OneDrive / Teams oversharing, overpermissioned sites, external-sharing exposure
- **AI-interaction surface** — [[Microsoft 365 Copilot]] prompts, Copilot Studio agents, [[Microsoft Agent 365]] fleet, third-party AI (ChatGPT, Gemini, Claude via browser), Azure-OpenAI-hosted enterprise AI (absorbed from DSPM for AI classic)

The output is a **prioritized risk queue** — not "here are 10,000 policy matches," but "these 12 sites have oversharing + sensitive labels + no DLP + high external access → fix these first."

### The two classics being merged

The unified DSPM collapses two separate pre-existing experiences into one console:

- **DSPM (classic)** — Purview's existing data-estate posture tool (files, SharePoint, OneDrive, endpoints, SaaS). Already shipping before the unified experience; continues to be accessible as "DSPM classic" during transition.
- **[[Microsoft Purview DSPM for AI|DSPM for AI (classic)]]** — the AI-interaction slice (formerly AI Hub). GA today as a distinct console; continues to be accessible as "DSPM for AI classic" during transition.

Microsoft's direction: one DSPM console, one posture story, one admin surface. During the transition customers can continue to use either classic experience or opt into the unified preview; licensing is unchanged across all three (both classics + unified) — all gated by E5 or E5 Compliance.

## Cost model

- **Bundled in [[Microsoft 365 E5]]** ($60 /user/month since July 1, 2026) and **[[Microsoft Purview Suite]]** ($12 /user/month add-on). The unified experience rides the same entitlement that already covers both classics — **no new SKU, no price delta**, customers with E5 / E5 Compliance today get the unified console at GA automatically.
- **No standalone SKU** — DSPM has never shipped as a separate add-on and won't at GA.
- **Preview-era access:** preview opt-in via the Purview portal is free for tenants with E5 or E5 Compliance. Customers evaluating during preview do not re-license at GA.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Purview DSPM** (this note) | The **unified** DSPM experience — data-estate posture + AI-interaction observability in one console. Preview; GA early June 2026 | The two classics | This IS the successor. During transition both classics remain accessible; at GA the unified console becomes the default entry point. |
| **DSPM (classic)** | The pre-existing data-estate posture tool inside Purview | The unified DSPM | Classic remains available during transition. Customers who want the old console can keep using it; the unified experience is opt-in in preview. |
| **[[Microsoft Purview DSPM for AI]]** (classic) | The pre-existing AI-interaction posture slice (formerly AI Hub) | The unified DSPM | Classic remains GA and supported; the unified DSPM absorbs its coverage when enabled. Not end-of-life, just being consolidated. |
| **[[Microsoft Purview Compliance Manager]]** | Regulatory assessments + scoring against compliance frameworks | DSPM | Compliance Manager scores against external regs (GDPR, HIPAA); DSPM scores internal data-security posture (oversharing, label coverage, DLP gaps). |
| **[[Microsoft Defender XDR]]** | Threat detection + incident response | DSPM | Defender = *what bad actors are doing now*; DSPM = *what the data exposure picture looks like at rest*. |
| **BigID / Varonis / Securiti posture modules** | Third-party DSPM tools | Microsoft DSPM | Third-party DSPM often covers non-Microsoft data estates better (Snowflake, Databricks, AWS-native); Microsoft DSPM wins for tenant-native M365 integration. |

**Rule of thumb:** the customer question is "which console do I log into today?" — the honest answer through early June 2026 is "either classic works; the unified preview is available if you want to pilot the single-pane experience before GA."

## Where it surfaces

- **Microsoft Purview portal** — `purview.microsoft.com` → Data Security Posture Management (preview experience; AI slice appears as DSPM for AI classic)
- **Microsoft 365 admin center** — license + feature enablement
- **Defender XDR portal** — cross-links from data-exposure-related incidents
- **End-user surfaces** — generally invisible to end users; outputs are admin / analyst dashboards, not prompts

## Prerequisites

- [[Microsoft 365 E5]] OR [[Microsoft Purview Suite]] (on top of [[Microsoft 365 E3]] or [[Office 365 E3]])
- Preview enrollment via the Purview portal for current preview access

## Recommended companions

Not licensing prerequisites — but DSPM lands empty without them:

- [[Microsoft Purview Information Protection]] labels deployed — DSPM's "sensitive data location" coverage depends on labeled content
- [[Microsoft Purview Data Loss Prevention]] active policies — DSPM scores DLP coverage gaps, needs DLP deployed first
- [[Microsoft Purview Insider Risk Management]] policies tuned — DSPM pulls user risk signals into posture scoring

## VAR positioning

- **Headline pitch: "one DSPM console, covers everything, included in your E5 or E5 Compliance entitlement."** The unified experience finally collapses the two-classic split into a single posture story. For customers running multiple Purview workloads already, the pitch is "stop context-switching between DSPM for AI and the data-estate DSPM — one queue, one priority list." No SKU change, no price delta, no re-licensing — just a better console arriving at GA.
- **Through early June 2026 GA, the careful framing is "preview is available, classics remain supported."** Don't tell customers they need to migrate or re-pilot — both classic experiences continue to work alongside the unified preview. The honest customer answer today: "if you're already using DSPM for AI or DSPM classic, keep running it; opt into the unified preview if you want a look at the GA experience early; everything is covered by the same entitlement."
- **GA date is early June 2026 per MC1191257 (updated March 18, 2026).** Microsoft slipped GA from the prior April/May target. Treat the date as firm-but-check: re-verify before committing to "available at GA" claims in customer-facing quotes. The existence of the unified console is no longer in question — only the exact GA date has moved once.
- **E5 Compliance ($12) is the unchanged attach path.** Customers on E3 who want DSPM should attach E5 Compliance for the full Purview compliance + security posture stack (DSPM + DSPM classic scope + DSPM for AI scope + IRM + eDiscovery Premium + Audit Premium + DLP + DLM). E5 step-up ($21 gap from E3) makes sense only if Defender XDR or Teams Phone is also wanted.
- **The "no new SKU" story is a VAR advantage over third-party DSPM.** Competitors require a separate platform, separate procurement, separate admin training. Microsoft DSPM's consolidation into E5 Compliance means a single line item on renewal — easier sell against BigID / Varonis / Normalyze when the customer's procurement team is cost-conscious.
- **Competitive landscape — the DSPM category is crowded and mature.** BigID, Varonis Data Security Platform, Securiti.ai, Rubrik Data Security Posture, Normalyze (Proofpoint). Most have been shipping DSPM for 2-3 years and have deeper multi-cloud coverage. Microsoft DSPM wins on **tenant-native integration** (reuses IP classifiers, DLP policies, IRM signals already deployed) and on **bundled-in-E5 economics**; loses on **multi-cloud data-estate coverage** (Snowflake, Databricks, AWS-native, GCP). Position appropriately: Microsoft DSPM is the right answer for Microsoft-shop customers; customers with heavy non-Microsoft data estates may need BigID or Normalyze alongside or instead.
- **Copilot-deployment conversations land differently once DSPM is unified.** The current two-console story confuses buyers ("wait, there are two DSPMs?"). The unified console simplifies the Copilot-governance pitch to a single product: "here's DSPM — covers your data estate AND your Copilot prompts, one console, one policy engine, in the E5 Compliance bundle." Plan post-GA Copilot pitches around this cleaner framing.

## Related

- [[Microsoft Purview]] — the umbrella portfolio; DSPM is Data Security pillar
- [[Microsoft Purview DSPM for AI]] — the AI-slice classic; remains available, coverage absorbed into the unified experience at GA
- [[Microsoft Purview Information Protection]] — label surface DSPM rolls up
- [[Microsoft Purview Data Loss Prevention]] — DLP policy coverage DSPM scores
- [[Microsoft Purview Insider Risk Management]] — risk signals DSPM pulls into posture
- [[Microsoft Purview Compliance Manager]] — sibling posture tool (regulatory, not data-security)
- [[Microsoft Defender XDR]] — complementary threat-detection platform
- [[Microsoft 365 E5]] / [[Microsoft Purview Suite]] — the two licensing paths

## External links

- [Learn about Data Security Posture Management (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/data-security-posture-management)
- [Microsoft Purview product page](https://www.microsoft.com/en-us/security/business/microsoft-purview)
- [Secure data as AI scales: Microsoft Purview innovations at RSA 2026 (Microsoft Security Blog)](https://techcommunity.microsoft.com/blog/microsoft-security-blog/secure-data-as-ai-scales-new-microsoft-purview-innovations-at-rsa-2026/4503665)
