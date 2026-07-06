---
type: product
suite: Security
category: privacy
pillars: [Security]
deployment-model: [cloud]
aliases: [Priva Risk Management, Priva Privacy Risk Management, Privacy Risk Management, Priva PRM]
related:
  - "[[Microsoft Purview]]"
  - "[[Microsoft Priva Subject Rights Requests]]"
  - "[[Microsoft Purview Compliance Manager]]"
  - "[[Microsoft Purview Information Protection]]"
  - "[[Microsoft Purview Data Loss Prevention]]"
  - "[[Microsoft Purview Insider Risk Management]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Office 365 E3]]"
prerequisites:
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Office 365 E3]]"
tags: [product, security, priva, privacy, purview]
url: https://www.microsoft.com/en-us/security/business/privacy/microsoft-priva-risk-management
---

# Microsoft Priva Privacy Risk Management

> **Privacy-office tooling for proactive privacy risk detection.** Finds personal data in the M365 tenant (Exchange, SharePoint, OneDrive, Teams) and flags three classes of privacy risk: **data minimization** (personal data kept longer than needed), **data overexposure** (personal data accessible to too many users), and **data transfers** (personal data crossing organizational or geographic boundaries). Part of the **Microsoft Priva** family — a separately branded SKU family that surfaces in the Microsoft Purview portal but is sold independently of the Purview compliance products. **Different buyer from Purview**: the privacy office / DPO / legal team, not the security / compliance team. **Standalone SKU** at ~$6 /user/month commercial list; requires an M365 or O365 base license (A3/E3/G3/A5/E5/G5 or the Office-only equivalent). F1/F3 tenants cannot use Priva.

## What it is

Priva Privacy Risk Management is a **privacy-risk scanner for personal data**. Unlike Purview's security-focused sub-products (which ask "is this data leaking externally?"), Priva asks the privacy questions:

- *Are we keeping personal data longer than we need to?* (data minimization)
- *Is personal data accessible to people who don't need it?* (data overexposure)
- *Is personal data crossing boundaries we haven't sanctioned?* (data transfers across countries, subsidiaries, affiliates)

Scope is currently M365-resident content: **Exchange Online, SharePoint, OneDrive for Business, Teams**. Not SaaS, not endpoints, not third-party systems.

### Core capabilities

- **Default policy templates** — out-of-the-box policies for the three risk classes; customize thresholds or copy as a starting point for org-specific policies
- **Personal data insights** — dashboard of where personal data lives, which categories (names, emails, IDs, financials, health), who owns it, how it's classified
- **Data owner notification + remediation** — when a policy matches, Priva can notify the content owner directly (not just the admin) with a remediation prompt ("this file has been shared with 200 people for 6 months — please review") and guidance on the fix
- **Admin alerting + remediation** — traditional admin workflow when user-level notification isn't appropriate
- **Compliance Manager integration** — privacy-risk scores feed [[Microsoft Purview Compliance Manager]]'s regulatory assessments (GDPR, CCPA, LGPD)

## Cost model

- **Standalone SKU:** ~$6 /user/month commercial list. Prices vary by segment (EDU, nonprofit, GCC, GCC High) — verify against current Microsoft pricing at quote time.
- **Licensing prerequisite:** every user you want Priva to cover must have one of: Microsoft 365 A3/E3/G3/A5/E5/G5 or Office 365 A1/E1/G1/E3/A5/E5. **F1 / F3 frontline SKUs do not support Priva** — frontline-heavy tenants with mixed Firstline + Enterprise populations only get Priva coverage on the Enterprise-licensed users.
- **Not bundled in E5, not bundled in E5 Compliance.** Priva is add-on-only. Customers who buy the full Purview stack via E5 Compliance still need to attach Priva separately for privacy coverage.
- **Trials + preview features are not available for GCC / EDU segments.**

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Priva Privacy Risk Management** (this note) | Proactive privacy-risk detection for personal data in M365 content | Security-focused Purview products | Priva asks privacy questions (is it kept too long? too exposed? crossing boundaries?); Purview security products ask threat questions (is it leaving the tenant? being exfiltrated?). Different buyer (privacy office vs security team), different SKU, different framing. |
| **[[Microsoft Priva Subject Rights Requests]]** | DSAR / DSR workflow automation | Priva Risk Management | Both are Priva family + surface in Purview portal + same licensing prerequisites. But SRR is **per-request pricing** for responding to specific data-subject requests; Risk Management is **per-user subscription** for continuous risk scanning. Purchased independently; many customers buy one without the other. |
| **[[Microsoft Purview Information Protection]]** | Sensitivity labels + encryption for content classification | Priva Risk Management | IP **labels** content as sensitive (internal / confidential / restricted); Priva **detects privacy risk** on any content containing personal data regardless of label. Complementary — IP classifiers help Priva find personal data faster. |
| **[[Microsoft Purview Data Loss Prevention]]** | Block / warn on data-movement policy matches | Priva Risk Management | DLP is **enforcement** (block this transfer now); Priva is **visibility + remediation guidance** (this personal data has been exposed, here's how to fix). Priva doesn't block transfers; that's DLP's job. |
| **[[Microsoft Purview Insider Risk Management]]** | Anomaly detection on insider data-handling behavior | Priva Risk Management | IRM watches **user behavior** (did this employee exfiltrate?); Priva watches **data state** (is this personal data overexposed?). IRM asks *who*, Priva asks *what*. |
| **OneTrust / TrustArc / Osano** | Privacy-management platforms (privacy program governance) | Priva | OneTrust / TrustArc cover the **privacy program** (assessments, vendor privacy, cookie consent, privacy policy authoring); Priva covers **tenant-resident personal data scanning**. Almost always deployed together — Priva for M365 content, OneTrust for the rest of the program. |

**Rule of thumb:** Priva answers "what does our privacy posture look like inside M365?" OneTrust answers "what does our privacy program look like across the business?" Priva does not replace privacy-program-governance platforms — it fills the M365-content gap inside them.

## Where it surfaces

- **Microsoft Purview portal** — `purview.microsoft.com` → Priva (co-located with Purview products but distinct product surface)
- **Microsoft 365 admin center** — license assignment (Priva appears as a separate SKU in the assignment UI)
- **Data-owner notification surfaces** — direct email / Teams notifications to content owners when Priva policies match on their content
- **Compliance Manager** — Priva policy scores contribute to regulatory assessments

## Prerequisites

- One of: [[Microsoft 365 E3]], [[Microsoft 365 E5]], [[Office 365 E3]], or the A / G equivalents for EDU / GOV segments
- F1 / F3 frontline licenses **do not** qualify

## Recommended companions

Not licensing prerequisites — but Priva Risk Management lands incomplete without them:

- [[Microsoft Purview Information Protection]] classifiers deployed — IP's personal-data classifiers (names, emails, national IDs, health identifiers) accelerate Priva's discovery of personal data
- [[Microsoft Purview Compliance Manager]] — consumes Priva's privacy-risk scores into regulatory assessments; without Compliance Manager, Priva's output doesn't roll up into a regulatory score
- Defined data-owner assignment in SharePoint / Teams — data-owner notification is Priva's highlight feature, but it requires consistent ownership metadata to know who to notify

## VAR positioning

- **Priva lands with a different buyer than Purview.** The privacy office (DPO, privacy counsel, GDPR / CCPA program owner) is the buyer for Priva; the CISO / security director is the buyer for Purview's DLP / IRM / DSPM. When a deal is being driven by the security team, Priva rarely lands in-scope. When a deal is being driven by privacy / legal, Priva is the lead product and Purview security is complementary. **Identify the buyer on intake** — trying to sell Priva to a CISO-led security-refresh deal is a non-starter; they have no budget line for it.
- **The "tenant-resident personal data scan" pitch is the crisp one.** Enterprise privacy programs (OneTrust / TrustArc / Osano) have a structural gap: they cover the privacy program (assessments, vendor reviews, cookie consent) but don't scan the M365 content itself. Priva fills that gap. The pitch: "your privacy platform doesn't look inside mailboxes / SharePoint / Teams — Priva does." For customers with a privacy-program tool deployed, Priva is the natural adjacency.
- **Data-owner notification is the deployment differentiator.** Most privacy tools notify admins; Priva can notify **the actual content owner** with remediation guidance. For large tenants where central privacy teams can't possibly review every finding, pushing remediation to the data owner is what makes the volume manageable. Lean on this feature in demos.
- **Not bundled in E5 or E5 Compliance — this surprises customers.** When customers ask "I bought E5 Compliance for the full Purview stack; do I have Priva?" — the answer is no. E5 Compliance covers Purview security + compliance sub-products (DLP, IRM, eDiscovery Premium, Audit Premium, DLM, DSPM, DSPM for AI) but **not** Priva. Set this expectation early; disappointed customers become objection-handling sessions later.
- **F1 / F3 frontline exclusion matters for field-heavy tenants.** Manufacturing, retail, healthcare floor staff, field services — if a meaningful fraction of the tenant is F1/F3, Priva doesn't cover those users. For a tenant with 5,000 Enterprise users and 20,000 F3 frontline users, Priva at scale for the full workforce requires either (a) upgrading frontline to E3/E5 (rarely economical) or (b) accepting that privacy risk scanning covers only the Enterprise-licensed population. Call this out in quotes; don't let it surface during pilot.
- **Per-user economics compared to scope.** At ~$6/user, Priva's cost-per-finding is low compared to the cost of a single GDPR Art 83 fine (up to 4% of global turnover). ROI pitch is easy; the hard part is getting a privacy-office budget line at all, because privacy is often under-resourced vs security. Help customers build the budget justification: regulatory exposure × probability × breach response cost, vs. $6/user × headcount.
- **Regulated industries are the quickest wins.** Financial services (GLBA, state privacy laws), healthcare (HIPAA, state health privacy), insurance (state insurance department data-handling rules), any multinational with GDPR exposure. For these customers, Priva is an obvious line item in the next renewal once they see the data-owner-notification demo.
- **Competitive landscape:**
  - **OneTrust** — dominant privacy-program management platform; covers assessments, vendor privacy, cookie consent, policy authoring, SRR workflows. Priva does NOT compete with OneTrust's program layer; the two are usually deployed together.
  - **TrustArc** — similar program-management heritage, stronger on EU-specific compliance (GDPR, UK DPA). Same Priva-complementary positioning.
  - **BigID** — data-discovery platform with privacy-risk modules; directly competitive with Priva's M365 content scanning, plus adds non-M365 sources (SaaS, databases, file shares, cloud storage). BigID wins for customers with heavy non-M365 data estates; Priva wins on M365-native + E3/E5-tenant economics.
  - **Securiti.ai** — newer privacy-plus-AI platform; directly competitive on privacy risk + SRR automation. Often pitched against Priva for "one tool for privacy risk AND AI governance"; Priva's counter is "you already have Purview DSPM for AI under E5 Compliance — add Priva for privacy and you've got both under Microsoft."
  - **Osano** — mid-market privacy-program tool, cookie-consent-heavy. Not directly competitive; often complementary.
- **Positioning vs those competitors:** Microsoft wins on **M365-native integration + Compliance Manager rollup** (Priva's risk scores feed the same regulatory scoring used by DLP / IRM / DLM). Loses on **non-M365 scope** — customers with substantial privacy risk outside M365 need BigID or OneTrust-plus-OneTrust-Discovery for broader coverage. Acceptable framing: "Priva for M365, OneTrust for everything else" — customers with both already know they need both.

## Related

- [[Microsoft Purview]] — surfaces in the Purview portal despite being a separate SKU family
- [[Microsoft Priva Subject Rights Requests]] — sibling Priva product for DSR workflow automation
- [[Microsoft Purview Compliance Manager]] — consumes Priva risk scores into regulatory assessments
- [[Microsoft Purview Information Protection]] — classifier surface that accelerates Priva discovery
- [[Microsoft Purview Data Loss Prevention]] — enforcement surface (Priva detects; DLP enforces)
- [[Microsoft Purview Insider Risk Management]] — complementary lens (IRM on user behavior; Priva on data state)
- [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Office 365 E3]] — base-license prerequisites

## External links

- [Microsoft Priva Privacy Risk Management product page](https://www.microsoft.com/en-us/security/business/privacy/microsoft-priva-risk-management)
- [Learn about Priva Privacy Risk Management (Microsoft Learn)](https://learn.microsoft.com/en-us/privacy/priva/risk-management)
- [Microsoft Priva service description (Microsoft Learn)](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-priva-service-description)
