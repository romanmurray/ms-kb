---
type: product
suite: Security
category: compliance
pillars: [Security]
deployment-model: [cloud]
status: ga
aliases: [Compliance Manager, Purview Compliance Manager, Microsoft Purview Compliance Manager, MCM]
related:
  - "[[Microsoft Purview]]"
  - "[[Microsoft Purview Audit]]"
  - "[[Microsoft Purview eDiscovery]]"
  - "[[Microsoft Purview Data Loss Prevention]]"
  - "[[Microsoft Purview Information Protection]]"
  - "[[Microsoft Defender XDR]]"
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft 365 E3]]"
  - "[[Office 365 E3]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft Purview Suite]]"
  - "[[Microsoft 365 E5 Compliance]]"
tags: [product, security, purview, compliance, grc]
url: https://learn.microsoft.com/en-us/purview/compliance-manager
---

# Microsoft Purview Compliance Manager

> **GRC platform for M365-tenant compliance posture.** Pre-built assessment templates against ~360 regulatory and industry frameworks (NIST 800-53 / 800-171, ISO 27001 / 27017 / 27018 / 27701, HIPAA, PCI-DSS, GDPR, CCPA, FedRAMP Moderate / High, CMMC L2, Australian PSPF, and many more), with a **Compliance Score** that weights Microsoft-managed + customer-managed + shared controls. Improvement actions describe what to do; evidence-upload + testing workflow tracks completion. Part of the **Risk and Compliance pillar of [[Microsoft Purview]]**. Universally bundled in M365 / O365 SKUs at base-template tier; Premium templates require [[Microsoft 365 E5]] / [[Microsoft 365 E5 Compliance]] / [[Microsoft Purview Suite]].

## What it is

Compliance Manager answers two related questions:

1. **What's our M365 tenant's compliance posture against [framework X]?** — pulls in pre-populated control evidence from Microsoft (the cloud-side controls Microsoft owns and tests) + customer-managed evidence the customer uploads, scores both against the framework, and produces a unified Compliance Score.
2. **What should we do to improve?** — surfaces improvement actions ranked by impact-on-score and feasibility; provides workflow for assignment, evidence upload, testing, and continuous monitoring.

The product is **scoped to M365 tenant compliance** — it's not a general-purpose GRC platform and isn't sized to replace ServiceNow GRC / RSA Archer / Workiva / OneTrust GRC for enterprise-wide compliance management. It's the GRC view for the M365 control surface, with Microsoft control evidence pre-populated. That scope shapes both the wedge (cheaper + faster than enterprise GRC for M365 controls) and the limitation (won't cover non-M365 controls, third-party SaaS, on-prem infrastructure governance).

## Assessment templates

Compliance Manager ships with ~360 templates across regulatory, industry, and regional frameworks. Major template families:

### Regulatory and government

- **US Federal** — FedRAMP Moderate, FedRAMP High, FISMA, NIST 800-53 (Rev 4 + Rev 5), NIST 800-171 (Rev 2 + Rev 3), NIST CSF (1.1 + 2.0), CJIS, ITAR, IRS 1075, CMS ARS
- **US Defense** — CMMC Level 2, CMMC Level 3, DFARS 252.204-7012, DoD CC SRG IL2 / IL4 / IL5
- **US State** — California CCPA / CPRA, NY SHIELD Act, Texas, Massachusetts 201 CMR 17, NY DFS Part 500
- **US Healthcare** — HIPAA + HITECH, HITRUST CSF, 21 CFR Part 11, FDA cGMP
- **US Financial Services** — SOX, FINRA Rules 4511 / 3110, GLBA, NY DFS Part 504, FFIEC, NAIC
- **EU / UK** — GDPR, NIS2 Directive, EU AI Act, UK GDPR / DPA, UK Cyber Essentials, ENISA Cloud Computing Certification Scheme, EBA / EIOPA / ESMA
- **APAC** — Australian PSPF + ISM, India DPDP Act, Singapore PDPA, Japan APPI, Korea PIPA, China PIPL (with carve-outs)
- **Canada / LATAM** — PIPEDA + provincial, Brazil LGPD, Mexico PFPDPPP

### Industry standards

- **Information security** — ISO 27001 (2022), ISO 27017 (cloud security), ISO 27018 (cloud privacy), ISO 27701 (privacy management), ISO 22301 (BCM), ISO 27036 (supplier security)
- **Payment + finance** — PCI-DSS v4.0, SOC 1 / SOC 2 (Type 1 + Type 2), SWIFT CSP
- **Healthcare** — HITRUST CSF v11
- **Cloud** — CSA STAR, CIS Critical Security Controls (v8 + v8.1), CIS Microsoft 365 Benchmark
- **AI governance** — NIST AI RMF, ISO 42001, EU AI Act (preview as of April 2026)
- **Supply chain** — CMMC L2, ISO 28000, NIST 800-161 (C-SCRM)

### Premium-template gating

The base-template set is broad and covers most baseline frameworks (NIST CSF, ISO 27001, GDPR, HIPAA, etc.). **Premium templates** — typically deeper / more recent / more specialized — gate on [[Microsoft 365 E5]] / [[Microsoft 365 E5 Compliance]] / [[Microsoft Purview Suite]]. Examples of Premium-tier-gated templates: detailed CMMC Level 3, specific state-level financial-services rules, the EU AI Act assessment (currently preview), HITRUST v11, and most industry-specific deep templates. Customers on E3 / Business Premium get the base set; Premium templates require an upgrade.

Microsoft refreshes the template catalog on a continuous cadence — new regulations (EU NIS2 in 2024-2025, EU AI Act in 2025-2026) appear within months of regulatory effective dates.

## Compliance Score methodology

The score is a weighted aggregate across three control categories:

- **Microsoft-managed controls** — controls Microsoft owns and tests (e.g., physical-data-center security, hypervisor isolation, SOC 2 audit attestations). Pre-populated; customers don't author or test these. Microsoft evidence is renewed automatically as new audits land.
- **Customer-managed controls** — controls the customer is responsible for implementing and evidencing (e.g., MFA enforcement, DLP policy configuration, retention-policy authorship). Customer assigns to a control owner, uploads evidence, runs testing, marks Implemented / Tested.
- **Shared controls** — controls where Microsoft does part of the work and the customer does the rest (e.g., encryption-at-rest where Microsoft provides the encryption + key management infrastructure but customer chooses key-handling policy). Evidence is partially pre-populated; customer fills the customer-side gap.

Each control has a **point value** weighted by:

- **Mandatory vs Discretionary** — mandatory controls weighted higher
- **Preventive vs Detective vs Corrective** — preventive controls weighted higher
- **Customer effort + cost-to-implement** — adjusts the relative score impact

The aggregate Compliance Score is a percentage against the framework's total possible points. Score reports are exportable as PDF (auditor-friendly) or via Graph API.

## Improvement-action workflow

The product's core day-to-day workflow:

1. **Discover** — Compliance Manager surfaces ranked improvement actions (filtered by framework, by score impact, by control category).
2. **Assign** — admin assigns the action to a control owner (the person responsible for implementing / documenting).
3. **Implement** — owner performs the action in the relevant Microsoft surface (e.g., enable MFA, configure DLP policy) or external system.
4. **Upload evidence** — owner attaches screenshots, configuration exports, third-party audit reports, policy documents.
5. **Test** — designated tester (separate from implementer for separation-of-duties) reviews the evidence and marks Pass / Fail / Not-Tested.
6. **Continuous monitoring** — for controls that automate (e.g., MFA-on-all-accounts), Compliance Manager periodically re-checks the configuration and flags drift.

Workflow surfaces include in-portal task views, email notifications, Microsoft Graph API for SOAR / GRC-tool integration, and Power Automate triggers for custom workflow.

## Cost model

- **Base templates** — bundled in **all M365 / O365 SKUs** including [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard]] / [[Microsoft 365 Business Premium]] / [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]] / [[Office 365 E1]] / [[Office 365 E3]] / [[Office 365 E5]]. No incremental license cost.
- **Premium templates** — require [[Microsoft 365 E5]] / [[Microsoft 365 E5 Compliance]] ($12/u/mo on E3 base) / [[Microsoft Purview Suite]].
- **Premium-template add-on** — historical SKU (Compliance Manager Premium Assessment Add-on) for customers on E3 who want specific Premium templates without full E5 Compliance. Verify availability at quote time — Microsoft has been consolidating this add-on into the broader Purview Suite licensing.
- **No consumption / per-assessment pricing** — Compliance Manager is bundled / licensed per user, not per assessment. Customers can run unlimited assessments against eligible templates within their licensing tier.

## Where it surfaces

- **Microsoft Purview portal** — `purview.microsoft.com` → Compliance Manager (primary admin + score + workflow UI; the "Assessments" + "Improvement actions" + "Solutions" navigation is the daily workspace).
- **Microsoft Graph compliance API** — programmatic assessment + score + improvement-action access for SOAR / GRC integration.
- **Email notifications** — improvement-action assignments + evidence-deadline reminders.
- **Power Automate triggers** — custom workflow on assessment events.
- **Reporting** — PDF export for auditor handoff; CSV for analyst pivoting; Power BI for dashboard-style executive reporting.

## Talking points

- **Compliance Manager is M365-tenant-scoped, not enterprise GRC.** Lead with this when scoping. For customers asking "do we still need ServiceNow GRC / RSA Archer / OneTrust" — the answer is usually yes if their compliance scope extends beyond M365 (third-party SaaS, on-prem, OT, supply-chain, vendor-risk management). Compliance Manager is the M365-side complement, not the replacement. Position as: "Compliance Manager handles M365 controls free / bundled; enterprise GRC handles the rest."
- **Microsoft pre-populated controls are the wedge vs third-party GRC.** Setting up an ISO 27001 assessment in ServiceNow GRC requires the customer to author every Microsoft control; Compliance Manager has them already. For M365-heavy organizations, this is dramatically cheaper time-to-first-score. Lead with: "you're already paying for Microsoft's audits — Compliance Manager makes them auditor-presentable in your tenant."
- **Premium-template upgrade math.** Customers on E3 with serious regulatory exposure (CMMC L2 / L3, FedRAMP, deep state-level FS, EU AI Act) hit the Premium-template wall. The upgrade conversation is to E5 Compliance ($12) for compliance-only scope or full E5 ($21 incremental) for security + compliance. Walk through the specific framework templates the customer needs vs E3-base availability.
- **The auditor-export is the regulator-meeting moment.** Compliance Manager's PDF score-report is designed to be auditor-presentable. For customers preparing for SOC 2 audit, ISO 27001 surveillance, FedRAMP Annual Assessment — the auditor walks in, the customer pulls up Compliance Manager, exports the score-report, and shows pre-populated Microsoft evidence + customer-managed evidence side-by-side. That's a meaningful efficiency vs spreadsheet-based GRC.
- **Continuous-monitoring is the differentiator vs spreadsheet GRC.** For customers running compliance via Excel + SharePoint + manual quarterly reviews, Compliance Manager's continuous-monitoring + drift-detection on automated controls (MFA, encryption, retention) is a significant uplift. The pitch: "you don't have to remember to re-test; the platform tells you when configuration drifts."
- **Customer-managed-control workflow is real services scope.** For partners — initial Compliance Manager deployment is typically T&M services: assessment selection, control-owner assignment, evidence-collection workflow, continuous-monitoring tuning. Recurring services revenue: framework-update assessments, regulator-audit prep, control-owner training. This is a real partner motion, not a self-service product.
- **AI governance is the 2026 wedge.** EU AI Act assessment + ISO 42001 + NIST AI RMF templates address the surge in AI-governance regulation. For customers asking "how do we govern our Copilot / AI deployments" — Compliance Manager has assessment templates that map AI-system controls to existing customer evidence + Microsoft-managed AI controls. Forward-leaning pitch.
- **Competitive landscape:**
  - **ServiceNow GRC + IRM + Vendor Risk Management** — enterprise GRC incumbent; richest workflow engine; broad scope across IT / security / vendor / operational risk. Compliance Manager wins on **M365 evidence pre-population** and **bundled price**; ServiceNow wins on **enterprise breadth** and **process orchestration depth**. Most enterprises run both: Compliance Manager for M365 + ServiceNow for the rest.
  - **RSA Archer** — incumbent GRC platform (now Archer Inc post-spinoff); deep configurability; common in financial services + government. Compliance Manager loses on configurability + breadth; wins on M365-evidence + price. Often replaced by ServiceNow in modernization deals.
  - **Workiva** — strong on regulated-financial-services SOX + ESG reporting; collaborative-spreadsheet approach; auditor-favorable. Compliance Manager doesn't compete on financial-reporting depth; complementary.
  - **OneTrust GRC** (formerly OneTrust Compliance Suite) — privacy-rooted GRC platform; strong on GDPR / CCPA / privacy-program management. Compliance Manager overlaps on privacy templates; OneTrust wins on privacy-program depth + DSAR workflow + cookie consent management.
  - **AuditBoard** — modern audit-management platform; growing in mid-market and large enterprises for SOX + internal audit + ESG. Different scope (audit management not direct GRC); often runs alongside Compliance Manager.
  - **Drata + Vanta + Secureframe + Hyperproof + Tugboat Logic** — startup-tier compliance-automation platforms targeting SOC 2 / ISO 27001 / HIPAA for SMB / midmarket. Closest competitive overlap with Compliance Manager. Drata / Vanta wins on **multi-cloud + non-Microsoft evidence-collection breadth** (AWS / GCP / GitHub / Slack / etc.); Compliance Manager wins on **M365 depth + bundled-with-license price**. For Microsoft-shop customers under 1,000 seats, Compliance Manager is the cheaper / good-enough answer; for AWS-heavy customers, Drata / Vanta is the natural fit.

## Not the same as

| Microsoft Purview Compliance Manager is... | Not... | Why it matters |
|---|---|---|
| **M365-tenant compliance posture** with Microsoft-evidence pre-populated | Enterprise-wide GRC platform | Scope is M365 + tenant-touching controls. Won't cover third-party SaaS, on-prem infrastructure, OT, vendor risk. Use enterprise GRC alongside, not instead. |
| Continuous-monitoring + Compliance Score | One-time assessment / spreadsheet-driven GRC | Score updates as configuration drifts; spreadsheet GRC requires manual quarterly re-test. The continuous monitoring is the platform's day-to-day value. |
| Pre-built assessment templates | Customer-authored from-scratch frameworks | ~360 templates ship with the product; custom-template authoring is supported but rare. Templates update on regulatory cadence. |
| Compliance Score across Microsoft / customer / shared controls | Risk Score (likelihood × impact) | Compliance Score = "% of framework controls demonstrated"; Risk Score = "where would harm come from." Compliance Manager handles compliance posture; risk register lives elsewhere (often in enterprise GRC). |
| Improvement-action workflow (assign / evidence / test) | Penetration-test or technical-control validation | Compliance Manager checks **what evidence shows the control is in place**, not **whether the control is technically effective against attack**. For technical validation, layer security testing (Defender XDR exposure management, third-party pen-test). |
| ServiceNow GRC / RSA Archer / OneTrust GRC / Workiva / AuditBoard / Drata / Vanta / Secureframe / Hyperproof | Compliance Manager's competitive lane | Different vendors, different scope. Microsoft's wedge: M365-evidence pre-population + bundled-with-license price + continuous monitoring. Where Microsoft loses: enterprise GRC breadth, multi-cloud evidence depth, audit-management workflow. |
| [[Microsoft Purview Audit]] (action log) + [[Microsoft Purview eDiscovery]] (legal hold) | Compliance Manager (compliance posture) | Audit + eDiscovery are evidence sources; Compliance Manager is the framework-against-evidence scoring layer. Compliance Manager pulls from Audit + eDiscovery + Defender + Entra + tenant configuration as evidence. |

**Rule of thumb:** Compliance Manager = *M365-tenant compliance posture against frameworks*. It's the GRC view of M365, not the GRC platform for the enterprise.

## Related

- [[Microsoft Purview]] — umbrella portfolio; Compliance Manager is in the Risk and Compliance pillar
- [[Microsoft Purview Audit]] — evidence source for control-implementation testing
- [[Microsoft Purview eDiscovery]] — evidence source for legal-hold and discovery controls
- [[Microsoft Purview Data Loss Prevention]] — evidence source for data-protection controls
- [[Microsoft Purview Information Protection]] — evidence source for encryption and labeling controls
- [[Microsoft Defender XDR]] — evidence source for security-control posture
- [[Microsoft Entra ID]] — evidence source for identity controls (MFA, CA, PIM)
- [[Microsoft 365 E3]] / [[Office 365 E3]] / [[Microsoft 365 Business Premium]] — base templates bundled here
- [[Microsoft 365 E5]] / [[Microsoft Purview Suite]] / [[Microsoft 365 E5 Compliance]] — Premium templates bundled here

## External links

- [Compliance Manager docs (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/compliance-manager)
- [Compliance Manager template library](https://learn.microsoft.com/en-us/purview/compliance-manager-templates)
- [Compliance Score methodology](https://learn.microsoft.com/en-us/purview/compliance-manager-improvement-actions)
- [Microsoft Purview product page](https://www.microsoft.com/en-us/security/business/microsoft-purview)
