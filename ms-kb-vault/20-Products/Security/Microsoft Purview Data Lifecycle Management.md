---
type: product
suite: Security
category: compliance
pillars: [Security]
deployment-model: [cloud]
aliases: [DLM, Purview DLM, Data Lifecycle Management, Records Management, Purview Records Management]
part-of:
  - "[[Microsoft Purview]]"
related:
  - "[[Microsoft Purview]]"
  - "[[Microsoft Purview eDiscovery]]"
  - "[[Microsoft Purview Information Protection]]"
  - "[[Microsoft Purview Audit]]"
  - "[[Microsoft Purview Compliance Manager]]"
  - "[[Exchange Online Archiving]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft Purview Suite]]"
prerequisites:
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
tags: [product, security, purview, compliance, retention, records-management]
url: https://learn.microsoft.com/en-us/purview/data-lifecycle-management
---

# Microsoft Purview Data Lifecycle Management

> **Retention, archival, and records management across M365 workloads.** The Purview product that decides *how long content lives, when it's deleted, and whether it can be modified in between*. Covers Exchange mail, SharePoint sites, OneDrive, Teams chats + channel messages, and Yammer. Two licensing tiers: **DLM basic** (retention policies + retention labels, included in [[Microsoft 365 E3]]) and **Records Management** (formal record declaration, disposition review, event-based retention, in [[Microsoft 365 E5]] or [[Microsoft Purview Suite]]). Part of the **Risk and Compliance pillar of [[Microsoft Purview]]**. The **retention substrate for defensible [[Microsoft Purview eDiscovery|eDiscovery]]** — you can't legally hold what was already auto-deleted.

## What it is

DLM answers three questions for every piece of content in the M365 tenant:

1. **How long do we keep it?** — retention period (7 years, indefinite, until event, etc.)
2. **Can it be changed while retained?** — regular retention allows edits; record-declared content is immutable
3. **What happens at the end?** — auto-delete, prompt an admin, trigger disposition review

Delivered through two primary mechanisms:

### Retention policies — broad, admin-driven

Apply to a workload or large scope ("retain all Exchange mail for 7 years," "delete Teams chats after 30 days"). Policies are invisible to end users and run on the back end. Good for baseline retention + compliance floors.

### Retention labels — granular, per-item

Label individual items with a retention rule ("Contract — retain 10 years, then disposition review"). Can be applied manually by users, automatically by classifier (via [[Microsoft Purview Information Protection]] auto-labeling), or by default on a SharePoint library. Labels can elevate content to **record** status — see below.

### Records Management (premium tier)

The sub-capability that separates DLM basic from compliance-grade records management:

- **Record declaration** — once labeled as a record, content is **immutable**: users can't edit, rename, or delete it (even admins need specific permissions to remove the label)
- **Disposition review** — at the end of a retention period, a human reviewer (records manager, legal, compliance) must approve deletion before it happens
- **Event-based retention** — retention starts from an event, not a date: "delete 7 years after employee termination," "delete 5 years after contract closure." Events surface via Graph API or manual declaration
- **Regulatory record labels** — labels configured to meet specific regulations (SEC 17a-4, FINRA, HIPAA) — content under these labels has the strictest protections Microsoft offers
- **Audit trail for disposition** — every record action (declaration, modification attempt, disposition) is logged to [[Microsoft Purview Audit]] for defensibility

## Cost model

- **DLM basic** — included in [[Microsoft 365 E3]] ($39 /user/month since July 1, 2026). Covers retention policies + retention labels across all M365 workloads.
- **Records Management + advanced retention** — requires [[Microsoft 365 E5]] ($60 /user/month since July 1, 2026) or [[Microsoft Purview Suite]] ($12 /user/month add-on, requires E3 or [[Office 365 E3]] base). Adds record declaration, disposition review, event-based retention, and regulatory record labels.
- **No standalone DLM SKU** — retention is licensed through M365 base plans and the E5 Compliance add-on; there is no per-retention-label or per-record consumption meter.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Purview Data Lifecycle Management** (this note) | Retention + Records Management for live M365 content | Archival / eDiscovery / backup | DLM decides *how long* content lives and *when/how* it's deleted while still in the user's mailbox/site/team. |
| **[[Exchange Online Archiving]]** | Per-user 100GB secondary mailbox; moves old mail out of primary inbox | DLM | EOA is an **archive mailbox** — mail moves there via Archive Policy tags; DLM **retention** prevents deletion regardless of archive location. Orthogonal, often deployed together. |
| **[[Microsoft Purview eDiscovery]]** | Legal hold + search + export for investigations / litigation | DLM | eDiscovery preserves content temporarily for a specific matter; DLM retains content systematically per policy. Legal hold (eDiscovery) **overrides** retention (DLM) — nothing is deleted while on hold, even if DLM policy says it should be. |
| **[[Microsoft Purview Audit]]** | Tenant-level audit log of user/admin activity | DLM records | Audit logs actions on content; DLM records declare the content itself immutable. DLM + Audit together = defensible disposition (the record, plus every action taken against it). |
| **Microsoft 365 Backup** (separate SKU) | Point-in-time backup + restore for SharePoint / OneDrive / Exchange | DLM retention | Backup protects against ransomware / admin error; DLM retention is for compliance. Legally: retention prevents deletion; backup recovers deletion. Different problems. |
| **Third-party archive (Smarsh, Global Relay, Mimecast)** | Compliance archive / journal for regulated industries | DLM + Records Management | Third-party archives journal a copy outside M365 for WORM / 17a-4 compliance. Microsoft's answer since ~2022: DLM Records Management + E5 Compliance can satisfy 17a-4(f)(2)(ii) via immutable retention labels + audit trail. Replacement pitch, but still fought in regulated-industry legal reviews. |

**Rule of thumb:** DLM is the *living-content* retention layer; eDiscovery is the *matter-specific legal hold* layer; Audit is the *admin-and-user-activity* layer. All three layer on the same content, and all three are needed for a defensible compliance story.

## Where it surfaces

- **Microsoft Purview portal** — `purview.microsoft.com` → Data Lifecycle Management and Records Management (separate areas in the left nav, share underlying label infrastructure)
- **Microsoft 365 compliance center** — legacy retention UI, redirects to the Purview portal
- **End-user surfaces** — users see retention labels in Outlook (mail item property), SharePoint (document library column), Teams (rare — channel retention is usually policy-level, invisible)
- **Disposition review workflow** — reviewers get a task in the Purview portal when labeled content reaches end-of-retention and needs human approval before deletion
- **Exchange admin center** — policy-level retention overlaps with Exchange Online mailbox policies; DLM supersedes legacy Exchange retention for E3/E5 tenants

## Prerequisites

- [[Microsoft 365 E3]] OR [[Office 365 E3]] minimum for DLM basic
- [[Microsoft 365 E5]] OR [[Microsoft Purview Suite]] (on top of E3) for Records Management + advanced retention

## Recommended companions

Not licensing prerequisites — but DLM lands incomplete without them:

- [[Microsoft Purview Information Protection]] — classifiers / sensitivity labels auto-populate retention labels for sensitive content (so users don't have to manually label)
- [[Microsoft Purview eDiscovery]] — legal hold workflow assumes DLM retention is the baseline; Premium eDiscovery + DLM together give defensible preservation
- [[Microsoft Purview Audit]] Premium — the audit-log retention behind disposition review evidence
- For regulated industries: legal review of the proposed retention schedule **before** enabling Records Management — disposition review at scale requires staffed records management, not just tool config

## VAR positioning

- **The pitch: "you can't eDiscover what was auto-deleted two years ago."** Legal teams regularly find out after-the-fact that mail / Teams messages they need for litigation were aged out by default retention. DLM fixes the retention-floor problem: "set baseline retention across all workloads; then layer hold / labels as needed." For customers who've had a discovery gap painful enough to remember, this lands immediately.
- **Records Management is the E5 Compliance upsell for regulated industries.** Financial services (SEC 17a-4, FINRA 4511), healthcare (HIPAA), legal (privilege + work-product retention), government (NARA records schedules), insurance, energy. For these customers, Records Management is the direct answer to "why do we need E5 Compliance and not just E3 retention?" — immutability + disposition review + regulatory record labels are the differentiators.
- **The 17a-4 conversation is the most common regulated-industry gate.** Customers in broker-dealer, investment advisor, or SEC-registered spaces ask: "can DLM Records Management satisfy 17a-4(f)(2)(ii) for WORM / immutable retention?" Microsoft's position since ~2022: yes, via regulatory record labels that enforce hardware-level immutability (backed by a third-party auditor attestation). Customers still fight this in legal review — be prepared for the attestation document and comparison matrix vs incumbent third-party archives (Smarsh, Global Relay).
- **E5 Compliance ($12) dominates E5 step-up for retention-driven deals.** Customers on E3 who want Records Management almost never need the full E5 stack. E5 Compliance covers Records Management + eDiscovery Premium + Audit Premium + DLP + IRM + DSPM + DSPM for AI for $12. Model against E5 step-up ($21 gap from E3); E5 Compliance wins unless Defender XDR or Teams Phone is also on the want-list.
- **Retention-schedule design is 80% of the deployment work.** DLM's tool surface is straightforward to configure; the hard part is **what retention periods apply to what content categories** — a records-and-information-management (RIM) exercise, not an IT exercise. For greenfield deals, include a deployment-services line for retention-schedule mapping; customers who turn on DLM without a defensible schedule end up with either under-retention (deletion gaps) or over-retention (discovery liability).
- **Disposition review scales with staffing, not tenants.** Customers enable disposition review expecting compliance benefit, then drown in review tasks because every expiring record lands in a queue. Position early: disposition review only works if someone owns the review queue (legal, records manager, compliance). For customers without that function, recommend retention-only (no disposition review) and save the escalation for after RIM is staffed.
- **Competitive landscape:**
  - **OpenText (Documentum / InfoArchive)** — legacy records management incumbent, especially in government + regulated manufacturing. Deep records lineage; loses on M365-native content (OpenText requires connectors + journaling to capture M365 mail/Teams).
  - **Smarsh / Global Relay** — financial-services compliance archive. Strong regulator relationships (SEC, FINRA accept their attestations); often **deployed alongside** DLM rather than replaced by it, especially for broker-dealer shops that won't risk the Microsoft-only bet.
  - **Mimecast / Proofpoint archive** — email-archive heritage expanding into broader content. Mimecast's 2024 acquisition of Code42 and their Microsoft-365-centric pivot makes them a closer DLM competitor for email + Teams retention.
  - **Iron Mountain Policy Center + Governance solutions** — records-schedule + policy management, often deployed *on top* of DLM as the policy authoring / legal-review layer rather than a replacement.
  - **Veritas Enterprise Vault** (now part of Cohesity after 2024 acquisition) — legacy email archive + records, strong in enterprise Exchange deployments. Declining share as M365 E5 Compliance replaces on-prem archive projects.
- **Positioning vs those competitors:** Microsoft wins on **M365-native content capture** — no journaling, no connectors, retention labels apply directly at the source. Loses on **non-M365 content** (file shares, ERP data, legacy Lotus/Notes, industry-specific systems) — customers with substantial non-M365 retention scope often keep OpenText or similar for those surfaces. Hybrid DLM + OpenText / DLM + Smarsh deployments are common and acceptable; don't position DLM as a full incumbent replacement unless the customer's retention scope is 100% in M365.

## Related

- [[Microsoft Purview]] — the umbrella portfolio; DLM is Risk and Compliance pillar
- [[Microsoft Purview eDiscovery]] — legal hold / preservation; layers on top of DLM retention
- [[Microsoft Purview Information Protection]] — sensitivity classifiers that can auto-trigger retention labels
- [[Microsoft Purview Audit]] — audit-log surface for defensible disposition evidence
- [[Microsoft Purview Compliance Manager]] — regulatory-framework scoring that DLM's record labels contribute to
- [[Exchange Online Archiving]] — archive mailbox storage; orthogonal to DLM retention, often deployed together
- [[Microsoft 365 E3]] — base tier with DLM basic
- [[Microsoft 365 E5]] / [[Microsoft Purview Suite]] — tiers with Records Management + advanced retention

## External links

- [Data Lifecycle Management overview (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/data-lifecycle-management)
- [Records Management overview (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/records-management)
- [SEC 17a-4 compliance with Microsoft 365 (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/retention-regulatory-requirements)
- [Microsoft Purview product page](https://www.microsoft.com/en-us/security/business/microsoft-purview)
