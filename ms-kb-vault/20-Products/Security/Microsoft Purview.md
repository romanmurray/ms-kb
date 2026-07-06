---
type: product
suite: Security
category: data-security-compliance-governance
pillars: [Security]
deployment-model: [cloud]
aliases: [Purview, Microsoft Purview portfolio]
part-of:
  - "[[Microsoft 365]]"
related:
  - "[[Microsoft Purview Information Protection]]"
  - "[[Microsoft Purview Data Loss Prevention]]"
  - "[[Microsoft Purview Insider Risk Management]]"
  - "[[Microsoft Purview Communication Compliance]]"
  - "[[Microsoft Purview DSPM]]"
  - "[[Microsoft Purview DSPM for AI]]"
  - "[[Microsoft Purview Data Governance]]"
  - "[[Microsoft Purview eDiscovery]]"
  - "[[Microsoft Purview Audit]]"
  - "[[Microsoft Purview Compliance Manager]]"
  - "[[Microsoft Purview Data Lifecycle Management]]"
  - "[[Microsoft Priva Risk Management]]"
  - "[[Microsoft Priva Subject Rights Requests]]"
  - "[[Microsoft Purview Suite]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft Defender XDR]]"
prerequisites:
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft 365 E3]]"
  - "[[Office 365 E3]]"
tags: [product, security, purview, umbrella, data-security, compliance, governance]
url: https://www.microsoft.com/en-us/security/business/microsoft-purview
---

# Microsoft Purview

> **Microsoft's unified data security, governance, and risk-and-compliance portfolio.** Not a single product — an umbrella brand covering ~15 sub-products across three pillars (in Microsoft's current marketing order): **Data Security** (labeling, DLP, insider risk, communication compliance, DSPM, DSPM for AI), **Data Governance** (Unified Catalog, Data Map, Data Estate Insights), and **Risk and Compliance** (eDiscovery, audit, compliance scoring, data lifecycle management with records management, plus Priva-branded privacy tooling). Most Purview products are licensed through [[Microsoft 365 E5]] or the [[Microsoft Purview Suite]] add-on; a few have standalone SKUs or consumption pricing. Administered from the **Microsoft Purview portal** (`purview.microsoft.com`).

## What it is

Microsoft Purview is the re-branded + expanded descendant of two older product lines merged in 2022:
- **Microsoft 365 compliance** (Information Protection, DLP, eDiscovery, Audit, Insider Risk, Communication Compliance, Compliance Manager) — the M365-workload side
- **Azure Purview** (Data Catalog, Data Map, Data Estate Insights) — the data-governance side

Today "Purview" means **the whole portfolio**. When a customer says "we need Purview," the first job is to figure out which pillar and which sub-product they mean — the pricing, the admin experience, and the deployment path differ dramatically across the portfolio.

### The three pillars

Microsoft's current Purview marketing (April 2026) orders the pillars as:

**1. Data Security** — protect sensitive data across M365, endpoints, SaaS, and AI interactions. Includes DSPM (posture) and DSPM for AI (AI-interaction governance) as the newer posture-management capabilities alongside the classic labeling / DLP / IRM / Communication Compliance stack.

**2. Data Governance** — know what data you have, where it lives, who owns it, how it's used. Delivered through the Unified Catalog (formerly the Azure Purview catalog) with Data Map and Data Estate Insights as sub-capabilities.

**3. Risk and Compliance** — demonstrate regulatory compliance, preserve evidence, respond to legal/regulatory requests, manage retention and privacy. Covers eDiscovery, Audit, Compliance Manager, Data Lifecycle Management (with Records Management), and the Priva-branded privacy tooling accessible through the Purview portal.

> **Vocabulary note:** Microsoft updated the third pillar name from "Compliance Management" to **"Risk and Compliance"** — when talking to a Microsoft seller or reading a Microsoft deck, expect the newer phrasing. Sub-product notes in this vault use the same pillar vocabulary to keep language aligned.

## Portfolio

### Purview-branded sub-products

| Pillar | Sub-product | Primary capability | Licensing anchor |
|---|---|---|---|
| **Data Security** | [[Microsoft Purview Information Protection]] | Sensitivity labels, encryption, auto-labeling | [[Microsoft 365 E3]] (P1 features) / [[Microsoft 365 E5]] (P2 features) |
| | [[Microsoft Purview Data Loss Prevention]] | Endpoint DLP, Exchange/SP/OD DLP, Teams DLP. *Adaptive Protection* feeds IRM risk signals into DLP policy actions. | [[Microsoft 365 E5]] / [[Microsoft Purview Suite]] |
| | [[Microsoft Purview Insider Risk Management]] | Anomaly detection (data exfil, departing employees, IP theft). Source of *Adaptive Protection* risk signals. | [[Microsoft 365 E5]] / [[Microsoft Purview Suite]] |
| | [[Microsoft Purview Communication Compliance]] | Message supervision (Teams, email) | [[Microsoft 365 E5]] / [[Microsoft Purview Suite]] |
| | [[Microsoft Purview DSPM]] | Data Security Posture Management — discovery + risk scoring across the estate (the non-AI parent; unifies signals from IP, DLP, IRM) | [[Microsoft 365 E5]] / [[Microsoft Purview Suite]] |
| | [[Microsoft Purview DSPM for AI]] *(formerly AI Hub, rebranded Nov 2024, GA April 2026)* | Visibility + DLP for generative-AI prompts (Copilot, ChatGPT, other LLMs) | [[Microsoft 365 E5]] / [[Microsoft Purview Suite]] |
| **Data Governance** | [[Microsoft Purview Data Governance]] *(Unified Catalog; formerly Azure Purview)* | Unified Catalog is the umbrella; includes **Data Map** (metadata scanning) and **Data Estate Insights** (data-health dashboards) as sub-capabilities | Consumption / capacity-unit pricing (Azure) |
| **Risk and Compliance** | [[Microsoft Purview eDiscovery]] | Legal hold, search, export (Standard + Premium tiers) | [[Microsoft 365 E3]] (Standard) / [[Microsoft 365 E5]] (Premium) |
| | [[Microsoft Purview Audit]] | Tenant-level audit logs (Standard + Premium tiers) | [[Microsoft 365 E3]] (Standard) / [[Microsoft 365 E5]] (Premium) |
| | [[Microsoft Purview Compliance Manager]] | Regulatory assessments, scoring, remediation workflows | [[Microsoft 365 E5]] / [[Microsoft Purview Suite]] |
| | [[Microsoft Purview Data Lifecycle Management]] | Retention policies, retention labels. **Records Management** is a premium sub-capability (formal declaration, disposition review). | [[Microsoft 365 E3]] (DLM basic) / [[Microsoft 365 E5]] or [[Microsoft Purview Suite]] (Records Management + advanced retention) |

### Priva (related — Purview-portal-accessible, separately branded)

| Product | Primary capability | Licensing anchor |
|---|---|---|
| [[Microsoft Priva Risk Management]] | Privacy risk detection (overexposed personal data, data transfers across boundaries, data minimization) | Priva Privacy Risk Management standalone |
| [[Microsoft Priva Subject Rights Requests]] | DSAR / DSR workflow automation (GDPR Article 15, CCPA access requests, etc.) | Priva Subject Rights Requests standalone (per-request pricing) |

> **Priva is scoped separately from Purview** despite surfacing in the Purview portal — different buyer (privacy office / legal, not security / compliance), different SKU family, different conversation. Treat as a sibling portfolio the customer can add, not a Purview sub-product.

> **Adaptive Protection** is a capability, not a standalone product — it bridges IRM risk signals into DLP policy actions, so it appears in the IRM and DLP rows above rather than its own row.

## Cost model

Purview is not one SKU — **pricing depends entirely on which sub-product(s) the customer needs**. Three main licensing paths:

- **Bundled in M365 E5** ($60 /user/month since July 1, 2026) — the most efficient path if the customer wants multiple Purview sub-products + all the other E5 security/compliance/analytics value. Covers Purview Information Protection P2, DLP, IRM, Communication Compliance, Compliance Manager premium, eDiscovery Premium, Audit Premium, DSPM, DSPM for AI, and advanced Data Lifecycle Management (including Records Management).
- **Bundled in M365 E5 Compliance add-on** ($12 /user/month, requires [[Microsoft 365 E3]] or [[Office 365 E3]] base) — the "I want Purview without full E5" path. Same Purview coverage as E5 but no Defender XDR / no Power BI Pro / no Teams Phone.
- **Standalone** — varies per sub-product. [[Microsoft Purview Data Governance]] (the former Azure Purview) uses Azure consumption / capacity-unit pricing, not per-user. Most compliance-pillar sub-products don't have attractive standalone pricing — the E5 Compliance bundle is nearly always cheaper.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Purview** (this note) | Umbrella brand for 10+ data-security / compliance / governance sub-products | "Azure Purview" (old name of just the data-governance pillar) | "Purview" today means the whole portfolio, not just the catalog/data-map piece |
| **[[Microsoft Defender XDR\|Defender XDR]]** | Threat-detection / incident-response platform | Purview Data Security | Defender = *threats* (malware, phishing, account compromise); Purview = *data* (labels, DLP, insider risk, eDiscovery) |
| **[[Microsoft Entra ID Governance]]** | Identity lifecycle, access reviews, entitlement management | Purview Risk and Compliance | Entra IDG = *who has access*; Purview = *what happens to the data* |
| **Microsoft Purview Data Governance** (pillar + product) | Unified Catalog + Data Map + Data Estate Insights | Purview as a whole | The Data Governance **pillar** is ONE of three pillars; the Data Governance **product** (Unified Catalog) is the single sub-product that populates it |
| **[[Microsoft Purview DSPM]]** vs **[[Microsoft Purview DSPM for AI]]** | DSPM = posture across the data estate (files, SharePoint, endpoints); DSPM for AI = posture for AI-interaction surfaces (prompts, LLM responses, Copilot) | Each other | DSPM is the parent / broader scope; DSPM for AI narrows to the AI-workload surface. Both are Data Security pillar. |
| **Microsoft Priva** | Privacy-office tooling (DSAR automation, privacy risk) | Purview Risk and Compliance | Priva is accessible through the Purview portal but is a **separately branded SKU family** with its own buyer (privacy / legal, not security) |

**Rule of thumb:** Defender = threats & identities. Purview = data. Entra = identities & access. When a customer mixes up "Purview" and "Defender" on a quote, always slow down and clarify the concrete sub-product before pricing.

## Where it surfaces

- **Microsoft Purview portal** — `purview.microsoft.com` (the unified admin UI for all pillars; replaces the older Microsoft 365 compliance portal + Azure Purview portal)
- **Microsoft 365 admin center** — license assignment, service health for Purview sub-products
- **Azure portal** — Data Governance pillar shares configuration in Azure for catalog/data-map resources
- **Defender XDR portal** — cross-links for incidents involving sensitive data (DLP policy matches, IRM alerts)
- **End-user surfaces** — sensitivity-label UI in Office apps, "Protect" buttons in Outlook, Copilot prompt checks

## Prerequisites

- [[Microsoft Entra ID]] tenant (any M365 tenant qualifies)
- [[Microsoft 365 E3]] / [[Office 365 E3]] minimum for most Purview sub-products (either to consume E3-tier features or as the base for the E5 Compliance add-on)
- For the Data Governance pillar: an Azure subscription (for consumption / capacity billing)
- Role assignments: Purview Admin, Compliance Admin, or sub-product-specific roles via Entra

## VAR positioning

- **First question on every Purview deal: "which sub-product?"** Customers say "we need Purview" but mean wildly different things — a legal team wants eDiscovery + legal hold; a compliance officer wants IRM + Communication Compliance; a data officer wants DSPM + DLP; a data engineer wants Data Governance / Unified Catalog. The umbrella name masks these — always clarify the concrete job to be done before quoting.
- **E5 Compliance ($12) vs M365 E5 step-up ($21 gap from E3):** if the customer is on E3 and wants Purview, **E5 Compliance is the cheaper path unless they also need Defender XDR or Teams Phone**. Model carefully — the $12 add-on covers the full Purview compliance + security posture story without forcing a $60 E5 upgrade.
- **July 2026 packaging effect is Purview-tangential.** The Dec 2025 packaging announcement that bundles MDO P1 + Intune Suite subset into E3/E5 does **not** affect Purview licensing — E5 Compliance still carries the full Purview stack. Don't confuse customers by implying July 2026 changes Purview pricing; it doesn't.
- **Regulated-industry deals are the bread and butter.** Financial services (17a-4 retention, WORM archive), healthcare (HIPAA audit trails), legal (privilege tags, legal hold), government (CMMC / FedRAMP controls) — Purview is the direct answer for compliance-driven buying committees. Pair with [[Microsoft Purview Suite]] quote ready.
- **AI-governance deals are the 2026 growth vector.** With [[Microsoft 365 Copilot]] and [[Microsoft Agent 365]] adoption, [[Microsoft Purview DSPM for AI]] (rebranded from AI Hub, GA April 2026) is the governance answer — what prompts have users submitted, what sensitive data has flowed into LLMs, what DLP applies to Copilot interactions. Position as the "you can't deploy Copilot without Purview" story for security-skeptical customers.
- **Competitive landscape:**
  - **Data security posture:** BigID, Varonis, Securiti, Rubrik Data Security Posture, Normalyze. Purview DSPM is newer than these but integrated natively with M365 workloads — wins for Microsoft-shop customers on integration; loses for customers with heavy non-Microsoft data estates (AWS, GCP, Snowflake, Databricks).
  - **Risk and Compliance / eDiscovery:** Relativity (incumbent), Exterro, OpenText. Purview eDiscovery Premium has closed a lot of the feature gap; wins on price + M365-native preservation; loses on cross-platform review workflows.
  - **Insider risk:** DTEX, Code42 Incydr, Forcepoint Insider Threat. Purview IRM has stronger analytics + tighter M365 integration; weaker on endpoint visibility vs DTEX.
  - **Data governance / catalog:** Collibra, Alation, Atlan, Informatica. Purview Data Governance (the former Azure Purview) is Microsoft's weakest Purview pillar competitively — Collibra and Alation have more mature catalog experiences. Wins when the customer is already Azure-data-platform-heavy; harder sell against pure-play catalog vendors.
- **"Which Purview product to lead with" heuristic:**
  - IT-led: lead with DLP + Information Protection (visible, measurable)
  - Legal-led: lead with eDiscovery Premium + Audit Premium
  - Compliance-led: lead with Compliance Manager + IRM
  - AI/data-science-led: lead with DSPM for AI
  - Data-engineering-led: lead with Data Governance / Unified Catalog

## Related

**Data Security pillar**
- [[Microsoft Purview Information Protection]] — labels + encryption + auto-labeling
- [[Microsoft Purview Data Loss Prevention]] — endpoint + M365 + Teams DLP
- [[Microsoft Purview Insider Risk Management]] — anomaly detection (Adaptive Protection source)
- [[Microsoft Purview Communication Compliance]] — message supervision
- [[Microsoft Purview DSPM]] — data security posture management (non-AI parent)
- [[Microsoft Purview DSPM for AI]] — AI-interaction posture (formerly AI Hub)

**Data Governance pillar**
- [[Microsoft Purview Data Governance]] — Unified Catalog, Data Map, Data Estate Insights

**Risk and Compliance pillar**
- [[Microsoft Purview eDiscovery]] — legal hold, search, export
- [[Microsoft Purview Audit]] — tenant audit logs
- [[Microsoft Purview Compliance Manager]] — regulatory assessments
- [[Microsoft Purview Data Lifecycle Management]] — retention + Records Management

**Priva (related, separate SKU family)**
- [[Microsoft Priva Risk Management]] — privacy risk detection
- [[Microsoft Priva Subject Rights Requests]] — DSAR / DSR automation

**Licensing & neighboring products**
- [[Microsoft Purview Suite]] — the add-on SKU that unlocks most Purview sub-products
- [[Microsoft 365 E5]] — the base SKU that bundles the full Purview stack
- [[Microsoft Defender XDR]] — complementary threat-detection platform (different problem domain)

## External links

- [Microsoft Purview product page](https://www.microsoft.com/en-us/security/business/microsoft-purview)
- [Microsoft Purview documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/)
- [Microsoft Purview portal](https://purview.microsoft.com/)
- [Microsoft Purview pricing](https://www.microsoft.com/en-us/security/business/compliance-management)
