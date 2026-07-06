---
type: product
suite: Security
category: privacy
pillars: [Security]
deployment-model: [cloud]
aliases: [Priva SRR, Priva Subject Rights Requests, Subject Rights Requests, DSR Automation, DSAR Automation]
related:
  - "[[Microsoft Purview]]"
  - "[[Microsoft Priva Risk Management]]"
  - "[[Microsoft Purview eDiscovery]]"
  - "[[Microsoft Purview Information Protection]]"
  - "[[Microsoft Purview Audit]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Office 365 E3]]"
prerequisites:
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Office 365 E3]]"
tags: [product, security, priva, privacy, purview, dsar]
url: https://www.microsoft.com/en-us/security/business/privacy/microsoft-priva-subject-rights-requests
---

# Microsoft Priva Subject Rights Requests

> **DSR / DSAR workflow automation for tenant-resident M365 content.** Automates the response to **data-subject rights requests** — GDPR Article 15 access, Article 16 correction, Article 17 erasure, CCPA right-to-know / right-to-delete, and the equivalent rights under LGPD, UK DPA, state privacy laws, and ~150 other privacy regimes. Searches across Exchange, SharePoint, OneDrive, and Teams for content referencing the subject, filters out collisions (other peoples' personal data, privileged content), and packages output for review / delivery. Part of the **Microsoft Priva** family — separately branded from Purview, surfaces in the Purview portal. **Different licensing model from every other Priva / Purview product**: per-request pricing in blocks of 1, 10, or 100 — not per-user subscription.

## What it is

A DSR workflow tool. When a customer, employee, or other data subject exercises a privacy right (common trigger: "please show me / delete all personal data you hold about me"), Priva SRR orchestrates the M365-content portion of the response:

1. **Intake** — a privacy analyst opens a request in the Purview portal, or an upstream system (OneTrust, ServiceNow, a custom Power Automate flow) creates it via the Graph API
2. **Scope definition** — identify the data subject (email, name, employee ID), the workloads in scope, the request type (access / delete / correct / restrict)
3. **Content search** — Priva searches Exchange, SharePoint, OneDrive, Teams for content referencing the subject; returns matching items with context
4. **Collision filtering** — flags content that mentions multiple people (you can't release an email to subject A that also exposes subject B's personal data) + privileged content (attorney-client, HR-protected)
5. **Review + redaction** — analyst reviews, redacts where needed, approves or denies items
6. **Package + deliver** — export the reviewed content into a package for delivery to the requestor; in deletion requests, Priva initiates the delete action with audit trail
7. **Audit + close** — full audit log of the request lifecycle feeds [[Microsoft Purview Audit]] for defensibility

### Core capabilities

- **Request Templates** — pre-built templates for common request types (GDPR access, CCPA right-to-know, deletion) that encode scope + policy defaults; customize for org-specific workflows
- **Priority item detection** — ML-assisted flagging of items likely to contain privileged, sensitive, or high-risk content that needs human review before release
- **Teams Collaboration** — cross-team coordination inside Teams (privacy analyst + legal + records + security) with request context embedded, rather than copying items to email
- **Power Automate templates** — wire SRR into external intake systems (OneTrust intake forms, customer-portal requests, ServiceNow tickets) so SRR runs automatically when an intake is logged
- **Graph API** — programmatic access to create / monitor / close requests; the integration surface for custom privacy tooling

## Cost model

- **Per-request licensing** in blocks of **1, 10, or 100 requests**. Not a per-user subscription — you pay only for the requests you need to run.
- **List pricing is not uniformly published.** UK Microsoft list for a 1-request block starts at ~£153.60 (approximately $185-200 USD-equivalent). Blocks of 10 / 100 carry lower per-request rates. **Verify current pricing via Microsoft / authorized reseller at quote time** — Priva SRR prices are not on the public price sheet and vary by segment + region.
- **Licensing prerequisite:** every user whose content you want SRR to search must have one of: Microsoft 365 A3/E3/G3/A5/E5/G5 or Office 365 A1/E1/G1/E3/A5/E5. **F1 / F3 frontline SKUs do not support Priva** — frontline-heavy tenants get SRR coverage only on Enterprise-licensed users.
- **Not bundled in E5, not bundled in E5 Compliance.** SRR is add-on-only.
- **Purchased independently from [[Microsoft Priva Risk Management]].** Customers often buy SRR without PRM (they want DSR automation but not continuous privacy scanning) or PRM without SRR (they handle SRR via OneTrust and just want the M365 privacy-risk signal). Either combination is supported.
- **Trials + preview features are not available for GCC / EDU segments.**

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Priva Subject Rights Requests** (this note) | Per-request workflow automation for DSR / DSAR responses over M365 content | Privacy program tools | SRR is the **M365-content search-and-package layer**; privacy program tools cover intake, case management, regulatory reporting. Usually deployed together. |
| **[[Microsoft Priva Risk Management]]** | Continuous privacy-risk scanning for personal data in M365 | SRR | Same Priva family + same base-license prerequisites, but PRM is **per-user subscription** for continuous scanning; SRR is **per-request** for responding to specific requests. Purchased independently. |
| **[[Microsoft Purview eDiscovery]]** | Legal-hold + search + export for litigation / investigation | SRR | eDiscovery is for **legal matters** (hold content, search for evidence, package for review + production); SRR is for **privacy rights requests** (find all content about a subject, filter for collisions, package for delivery to the subject). Both search M365 content, both produce review-packages — different legal frameworks, different review workflows, different audit requirements. Many customers run both. |
| **OneTrust DSR Automation** | Dominant third-party DSR tool; covers intake forms, case management, multi-system search, regulatory reporting | Priva SRR | OneTrust DSR is the **privacy-program layer** (intake, case tracking, reg reporting, vendor coordination); Priva SRR is the **M365-content layer**. Deployed together: OneTrust for intake + case management, Priva SRR for the M365 content search via Graph API. |
| **Manual DSR process (eDiscovery + spreadsheet)** | What most customers do before buying SRR | SRR | Many customers handle DSRs today by running an eDiscovery search, exporting results, manually reviewing in spreadsheets, redacting in Word. Works at low volume; breaks at scale. SRR automates the same workflow with collision filtering + case management + audit. |

**Rule of thumb:** SRR is for the **M365 content portion** of DSR automation. For the privacy-program layer (intake forms, case tracking, vendor DSRs, regulatory reporting), customers need OneTrust / TrustArc / BigID / Securiti / similar. Priva SRR + OneTrust is the most common enterprise deployment.

## Where it surfaces

- **Microsoft Purview portal** — `purview.microsoft.com` → Priva → Subject Rights Requests
- **Teams** — case collaboration via the Teams integration (request context embedded in channel)
- **Power Automate** — upstream intake triggers via connector templates
- **Microsoft Graph API** — programmatic create / monitor / close
- **Microsoft Purview Audit** — audit trail of every request action (create, search, review, export, delete, close)

## Prerequisites

- One of: [[Microsoft 365 E3]], [[Microsoft 365 E5]], [[Office 365 E3]], or the A / G equivalents for EDU / GOV segments, for every user whose content SRR needs to search
- F1 / F3 frontline licenses **do not** qualify
- SRR request blocks purchased separately (1 / 10 / 100)

## Recommended companions

Not licensing prerequisites — but Priva SRR lands incomplete without them:

- [[Microsoft Purview Audit]] Premium — the audit trail that makes SRR responses defensible under regulatory audit (GDPR supervisory-authority review, CCPA enforcement)
- [[Microsoft Purview Information Protection]] — IP's personal-data classifiers accelerate SRR search quality (finds personal data that wouldn't match on simple email-address searches)
- For privacy-program customers: an intake / case management platform (OneTrust, TrustArc, BigID, Securiti, or custom Power Automate flow) to feed SRR via Graph API

## VAR positioning

- **Priva SRR is a "privacy team already knows they need this" sell, not a cold sell.** When the privacy office has been drowning in manual DSRs (spreadsheets, eDiscovery exports, ad-hoc review), SRR is an obvious value-add. Cold customers who haven't run into DSR volume yet struggle to justify the spend. **Qualify on DSR volume** — customers with <10 requests/year may not need SRR; customers with 100+ requests/year have a clear ROI story.
- **The 10-request and 100-request blocks unlock the economics.** At the 1-request tier (~$185), Priva SRR is expensive per-DSR — but customers who are running 1 request/year can handle it manually anyway. The economics flip at 10 or 100 blocks where per-request cost drops substantially and the volume is there to use the block. Position around annual block-size, not single-request pricing.
- **Pair with [[Microsoft Purview Audit]] Premium from day one.** DSR responses that can't prove they were conducted correctly (full audit trail, who searched, who reviewed, what was released, what was redacted) fail under regulatory audit. Audit Premium is what makes SRR output defensible. Bundle in the quote; don't let customers buy SRR and later discover the audit gap.
- **OneTrust-complementary, not competitive.** Customers with OneTrust already running the privacy program often ask "why do we need Priva SRR?" The answer: OneTrust knows about the request and tracks the case; Priva SRR does the M365 content search and review. OneTrust can't natively search M365 content — it journals or uses APIs that don't scale. Priva SRR plugs in via Graph API, searches natively, returns results to OneTrust. **Frame as "the Microsoft-native search layer under OneTrust"**, not as a OneTrust replacement. Trying to displace OneTrust usually fails.
- **The "Article 17 erasure" use case is the biggest demo hit.** Right-to-be-forgotten requests are the hardest DSRs to service because they require **finding and deleting** content across every workload, with an audit trail. Manual processes routinely miss content (Teams chats, OneDrive drafts, Exchange archive mailboxes). Priva SRR's multi-workload search + coordinated delete is the clean answer. Lead with this scenario in demos for GDPR-regulated customers.
- **Priority item detection is what sells against manual eDiscovery.** Privacy teams handling DSRs via eDiscovery drown in false positives — every email with the subject's name is a hit, including routine CC'd messages, newsletters, and irrelevant mentions. SRR's priority-detection ML narrows the review set by 60-80% in typical deployments; this is the demo point that gets the privacy team's attention.
- **F1 / F3 exclusion matters less for SRR than for PRM.** SRR searches for content *about* the subject, not content *authored by users*. A frontline-heavy tenant with 20,000 F3 users can still use SRR to handle DSRs, as long as the content being searched sits in Enterprise-licensed users' mailboxes / sites. Verify the specific scenario with each deal, but don't assume F1/F3 is a blocker.
- **Competitive landscape:**
  - **OneTrust DSR Automation** — dominant privacy-program DSR tool. Priva SRR complementary, not competitive; deployed together.
  - **TrustArc Request Manager** — similar to OneTrust DSR. Same Priva-complementary positioning.
  - **BigID Access Intelligence** — BigID's DSR module; directly competitive on M365 search + covers non-M365 sources. Wins for customers with substantial non-M365 personal data (databases, file shares, SaaS); loses on M365 + E5 Compliance economics.
  - **Securiti DSR Fulfillment** — modern privacy-plus-AI platform; directly competitive on M365 scope + broader. Often pitched against Priva for "one platform for DSR + AI governance."
  - **Exterro, Onna, Relativity One** — enterprise eDiscovery platforms that have added DSR modules. Stronger review workflows; weaker privacy-specific audit trails. Usually deployed for legal-led DSR programs where eDiscovery is the primary tool.
- **Positioning vs those competitors:** Microsoft wins on **M365-native Graph API integration + per-request economics** (no platform subscription; pay only for volume actually used). Loses on **non-M365 data sources** — if the customer has substantial personal data in SaaS apps, databases, or file shares outside M365, Priva SRR alone is insufficient. Acceptable framing: "Priva SRR for M365, OneTrust or BigID for everything else" — enterprise privacy programs usually need both.

## Related

- [[Microsoft Purview]] — surfaces in the Purview portal despite being a separate SKU family
- [[Microsoft Priva Risk Management]] — sibling Priva product for continuous privacy-risk scanning
- [[Microsoft Purview eDiscovery]] — separate tool for legal-matter content search; some workflow overlap but different legal frameworks
- [[Microsoft Purview Information Protection]] — classifiers that accelerate SRR search quality
- [[Microsoft Purview Audit]] — audit trail that makes SRR responses defensible
- [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Office 365 E3]] — base-license prerequisites

## External links

- [Microsoft Priva Subject Rights Requests product page](https://www.microsoft.com/en-us/security/business/privacy/microsoft-priva-subject-rights-requests)
- [Learn about Priva Subject Rights Requests (Microsoft Learn)](https://learn.microsoft.com/en-us/privacy/priva/subject-rights-requests)
- [Microsoft Priva service description (Microsoft Learn)](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-priva-service-description)
