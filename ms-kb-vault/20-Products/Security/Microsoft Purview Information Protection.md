---
type: product
suite: Security
category: data-security
status: ga
pillars: [Security]
deployment-model: [cloud]
in-skus: [EMS-E3, EMS-E5, M365-A5, M365-Business-Premium, M365-E3, M365-E5, O365-E3, Purview-Suite]
aliases: [MIP, Sensitivity Labels, AIP, Purview Information Protection, Information Protection]
part-of:
  - "[[Microsoft Purview]]"
related:
  - "[[Microsoft Purview]]"
  - "[[Microsoft Purview Data Loss Prevention]]"
  - "[[Microsoft Purview Insider Risk Management]]"
  - "[[Microsoft Purview DSPM]]"
  - "[[Microsoft Purview DSPM for AI]]"
  - "[[Microsoft Defender for Cloud Apps]]"
  - "[[Microsoft 365 Copilot]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Office 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft Purview Suite]]"
prerequisites:
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Office 365 E3]]"
tags: [product, security, purview, data-security, data-protection, labels]
url: https://learn.microsoft.com/en-us/purview/information-protection
---

# Microsoft Purview Information Protection

> **The classification engine for Microsoft's data-security stack.** Sensitivity labels, encryption, content marking, container labels, and auto-labeling across M365, endpoints, and on-prem file shares. Part of the **Data Security pillar of [[Microsoft Purview]]**. Labels drive policy in [[Microsoft Purview Data Loss Prevention|DLP]], [[Microsoft Purview Insider Risk Management|IRM]], [[Microsoft Defender for Cloud Apps|MDCA]], and [[Microsoft 365 Copilot]] grounding controls. **P1 tier** (manual labels, basic encryption, container labels) is bundled in [[Microsoft 365 E3]] / [[Microsoft 365 Business Premium]] / [[Office 365 E3]]; **P2 tier** (auto-labeling, trainable classifiers, Double Key Encryption) requires [[Microsoft 365 E5]] or [[Microsoft Purview Suite]]. Successor to **Azure Information Protection (AIP)** — AIP unified-labeling client retired March 2024; remaining configuration migrated into the Purview portal.

## Provides features

- [[Sensitivity Labels]]
- [[Container Labels]] (Teams, SharePoint, M365 Groups)
- [[Trainable Classifiers]]
- [[Auto-labeling]]
- [[Double Key Encryption]]

## What it is

Information Protection is the **classification and persistent-protection layer** under the Purview Data Security pillar. Where DLP enforces policy at action time (block / warn / encrypt on send) and IRM scores user behavior over time, MIP *tags content* with a sensitivity label that travels with the file — and that label carries protection (encryption, access restrictions, visual marking) plus metadata other Purview products and third-party apps can read via the [[MIP SDK]].

### Sensitivity labels

The core MIP construct. A label (e.g., *Public*, *Internal*, *Confidential*, *Highly Confidential*) can:

- **Encrypt** the content (via Azure Rights Management) so only named users or groups can open it, even if the file leaks.
- **Apply content marking** — visible headers, footers, watermarks (e.g., "Confidential — do not share externally").
- **Restrict access** at a granular level — offline access, expiration, allow / block print, copy, forward, save-as.
- **Drive downstream policy** — DLP rules that match by label, Conditional Access grants by label, MDCA sharing controls by label, Copilot grounding exclusion by label.

Labels are applied **manually** (user clicks the Sensitivity button in Word/Outlook), **mandatorily** (policy requires one before save/send), or **automatically** (auto-labeling policies scan content and apply a label without user action).

### Container labels

Labels applied not to individual files but to Teams channels, SharePoint sites, and M365 Groups. They govern:

- External sharing (allow / block / restrict to specified domains)
- Privacy (public vs private group)
- Device access (managed-device only, or allow unmanaged with limited functionality)
- Default-file-label inheritance (files saved to this container get labeled automatically)

Container labels are the governance-operations lever most underused across Microsoft-shop deployments — they're E3-tier and deliver immediate external-sharing hygiene.

### Auto-labeling

**Service-side auto-labeling** (SharePoint / OneDrive / Exchange) scans existing content and new uploads, applying labels based on sensitive-info-type matches, classifier output, or fingerprint hits. Runs in the cloud service — no user action required.

**Client-side auto-labeling** (Word/Excel/PowerPoint/Outlook on Windows and Mac) evaluates content as it's authored, suggests or applies a label, can enforce ("you must label this before saving").

Auto-labeling is **P2 only** — requires M365 E5 or E5 Compliance. It's the single most common reason E3-on-MIP customers step up to E5 Compliance, because manual-only labeling has predictable adoption problems.

### Trainable classifiers

ML models trained on tenant-specific content to detect categories that out-of-box sensitive-info-types miss: source code, legal contracts, resumes, financial statements, M&A documents, HR performance reviews, etc. Shared with DLP — same classifier drives labeling and policy matching.

Custom classifiers require ~100 positive training samples + negative samples; Microsoft also ships pre-trained classifiers for common categories. **P2 only.**

### Sensitive info types (SITs)

~300 out-of-box regex-plus-keyword-plus-proximity patterns (credit cards, SSNs, passport numbers, health-record numbers, country-specific tax IDs, etc.). Custom SITs for internal identifier formats. Shared with DLP — define once, use in both classification (MIP) and enforcement (DLP). **P1 tier.**

### Double Key Encryption (DKE)

A premium-tier encryption mode where the second encryption key is held by the customer (on-prem or in a customer-controlled cloud), not Microsoft. Required for data under specific regulatory regimes (German BDSG, French foreign-key-sovereignty requirements, ITAR-regulated content) where "Microsoft can decrypt if compelled" is unacceptable. **P2 only; rare outside regulated industries.**

### Information Protection scanner

Agent-based scanner for on-prem file shares (SMB / DFS) — scans existing files, applies labels based on policy, and honors the same classifier/SIT substrate. Successor to the AIP scanner with the same functional model. Useful for customers with large legacy file-share estates needing labels before a cloud migration.

### MIP SDK

SDK for third-party apps to **read and write** MIP labels. Major adopters: Adobe Acrobat (reads labels, enforces permissions), Box (labels on Box content interoperate with MIP), Salesforce (Attachments label-aware), various DLP and archive vendors. Lets the label travel into the non-Microsoft data estate.

### AIP → MIP migration status

**Azure Information Protection** was the 2016-2022 branding for the same product line. The AIP unified-labeling client was retired March 2024; all remaining AIP administration is now in the Purview portal. Customers on legacy AIP classic client, AIP scanner, or AIP tenant configuration should be on a migration path — Microsoft's tooling does most of the work, but verifying label-store consistency and re-authoring policies into the Purview surface is non-trivial services work for large tenants.

## Cost model

MIP is tiered P1 / P2 — same bundling pattern as DLP.

- **P1 (manual labels, container labels, basic encryption, visual marking, SITs, MIP SDK, scanner):** bundled in
  - [[Microsoft 365 E3]] (~$36 /user/month)
  - [[Microsoft 365 Business Premium]] (~$22 /user/month — SMB equivalent)
  - [[Office 365 E3]] (~$26 /user/month — O365-only equivalent, covers cloud-service labeling only; endpoint / scanner features come with M365 E3's Windows licensing)
- **P2 (auto-labeling service-side + client-side, trainable classifiers, Double Key Encryption, advanced classification):** bundled in
  - [[Microsoft 365 E5]] ($60 /user/month since July 1, 2026)
  - [[Microsoft Purview Suite]] ($12 /user/month add-on, requires [[Microsoft 365 E3]] / [[Office 365 E3]] base)
- **No standalone MIP SKU** — the legacy AIP Plan 1 and Plan 2 standalones were retired; MIP is only available through the M365 family or E5 Compliance.
- **Azure Rights Management (RMS)** — the encryption substrate — is included in every tier; cost is covered by the MIP license.

> **Step-up math for P2:** for a 500-user customer on E3, P2 costs $12 × 500 = $6,000/month via E5 Compliance (full Purview stack included) vs. $21 × 500 = $10,500/month for full E5. E5 Compliance is the right answer unless the customer also wants Defender XDR / Teams Phone / Power BI Pro.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Purview Information Protection** (this note) | Classification + persistent protection (labels + encryption + marking) | [[Microsoft Purview Data Loss Prevention]] | MIP *classifies*; DLP *enforces*. Same substrate (SITs, classifiers), different job. MIP without DLP has no action layer; DLP without MIP loses label-driven policies (forces rule-by-pattern, higher false-positive volume). |
| **Azure Information Protection (AIP)** | Legacy branding of the same product | MIP | **AIP is MIP's old name** — same product, continuous migration. AIP unified-labeling client retired March 2024. Customers still on "AIP" language in docs / quotes should be on a migration path to the Purview portal. |
| **Azure Rights Management (RMS)** | The underlying encryption / rights-enforcement service | MIP | RMS is the **crypto substrate** MIP uses to encrypt content. Not sold separately; included in every MIP tier. Older docs reference "RMS templates" — today those are sensitivity-label encryption settings. |
| **[[BitLocker]] / device encryption** | Disk-level encryption on Windows endpoints | MIP encryption | BitLocker encrypts **the disk**; MIP encrypts **the content** (file-level, per-label). BitLocker stops access when the device is stolen; MIP stops access when the file is emailed or shared. Complementary; run both. |
| **Teams Premium sensitivity labels on meetings** | Label-driven meeting protections (watermarks, prevent-copy, end-to-end encryption) | MIP document labels | [[Teams Premium]] uses the **same label store** as MIP but applies labels to *meetings* rather than *content*. Same admin surface; different object type. |
| **Microsoft Information Protection SDK** | Developer SDK for third-party apps to read/write labels | Product MIP | MIP SDK is how Adobe Acrobat, Salesforce, Box, etc. integrate with the label layer. Not a separate product — part of the MIP surface. |
| **[[Microsoft Purview Data Governance\|Purview Data Map]]** classification | Tag-based classification for Azure / AWS / Snowflake / Databricks data estates | MIP labels | Data Governance classification covers **non-M365 data platforms**; MIP covers M365 files + emails + containers. Different surface, different buyer (data engineering vs security). |

**Rule of thumb:** MIP tags content. DLP enforces action. IRM scores behavior. MDCA extends DLP into non-M365 SaaS. DSPM provides posture over all of them. Each layer is additive; customers rarely get full value from any one without the others.

## Where it surfaces

- **Microsoft Purview portal** (`purview.microsoft.com` → Information Protection) — primary admin UI for label taxonomy, policies, auto-labeling, scanner configuration. *GA.*
- **Office apps** (Word, Excel, PowerPoint, Outlook on Windows, Mac, web, iOS, Android) — Sensitivity button in the ribbon; label-driven visual marking; label-driven encryption. *GA.*
- **Microsoft Teams / SharePoint / OneDrive** — container label UI at site / team / group level; file-level label surface in OneDrive/SharePoint. *GA.*
- **Microsoft Defender portal** — label-tagged DLP incidents cross-reference for SOC review. *GA.*
- **Windows / Mac File Explorer** — label chip visible on labeled files; right-click "Apply sensitivity label" with the MIP client. *GA.*
- **[[Microsoft 365 Copilot]]** — label-aware grounding: Copilot respects file labels when deciding whether to use a file as a grounding source for a prompt. *GA.*
- **[[Microsoft Purview DSPM for AI]]** — label signals feed DSPM for AI's coverage dashboards. *GA April 2026.*
- **MIP SDK-integrated apps** — Adobe Acrobat, Box, Salesforce, archive/DLP partners read labels and enforce permissions. *GA.*
- **Azure portal** — legacy AIP blade; deprecating; read-only for most tenants. *Retired March 2024 for new configuration.*
- **PowerShell / Graph API** — label and policy management for automation. *GA.*

## Prerequisites

- [[Microsoft Entra ID]] tenant
- One of: [[Microsoft 365 E3]] / [[Microsoft 365 Business Premium]] / [[Office 365 E3]] (minimum for P1) — or step up to [[Microsoft 365 E5]] / [[Microsoft Purview Suite]] for P2 (auto-labeling, trainable classifiers, DKE).
- For client-side auto-labeling: supported Office client build (Microsoft 365 Apps, not legacy Office 2016/2019 perpetual).
- For the Information Protection scanner: Windows Server + service account with read access to target file shares.
- For Double Key Encryption: customer-held key service (Azure Key Vault Managed HSM, or a customer-hosted HSM).

Sub-feature companions (label-aware Copilot grounding via [[Microsoft 365 Copilot]]) are covered in **Recommended companions** below — Copilot unlocks MIP's AI-surface governance story but isn't a prerequisite for MIP itself.

## Recommended companions

Not licensing prerequisites — but MIP delivers materially less value without them:

- [[Microsoft Purview Data Loss Prevention]] — label-driven DLP policies are the highest-value MIP outcome. Deploy labels first, DLP second.
- [[Microsoft Purview Insider Risk Management]] — label-aware IRM scoring sharpens "user moved labeled content to USB" detections.
- [[Microsoft Defender for Cloud Apps]] — extends label enforcement into non-M365 SaaS (Salesforce, Box, Dropbox).
- [[Microsoft Purview DSPM]] — posture surface that identifies unlabeled sensitive content.
- [[Microsoft Purview DSPM for AI]] — for Copilot / Agent 365 deployments, DSPM for AI reports label coverage on AI-referenced data.
- [[Microsoft 365 Copilot]] — label-aware grounding is a primary answer to "what stops Copilot from surfacing confidential data."

## VAR positioning

- **Labels are the data-security substrate — sell them first.** Every other Purview data-security product (DLP, IRM, MDCA, DSPM, DSPM for AI, Copilot governance) delivers better outcomes when labels are deployed. Customers who skip labels and start with DLP get false-positive floods; customers who deploy Copilot without labels get unbounded grounding. The labels-first motion is the single most durable VAR playbook in the Purview portfolio — it front-loads services revenue and sets up every future Purview attach.
- **Container labels are the quickest-win E3-tier pitch.** Most Microsoft-shop customers have external-sharing sprawl on Teams/SharePoint. Container labels deliver measurable hygiene (block external sharing on sensitive sites, force private groups, limit unmanaged-device access) in 30 days with no encryption-rollout complexity. It's the entry wedge before the full labels-on-files rollout.
- **Auto-labeling is the P2 upgrade pitch and the real E5 Compliance justification.** Manual-only labeling has ~20-40% adoption ceiling in most deployments — users forget, pick wrong, or skip the dialog. Auto-labeling closes that gap by classifying at service level regardless of user behavior. When a customer sees their manual-labeling adoption plateau, the step-up to E5 Compliance unlocks auto-labeling and fixes it. This is the most common "MIP P1 → P2" motion in the field.
- **Co-authoring-with-labels unblocks the encryption rollout.** Before 2022, customers avoided encrypted labels because co-authoring broke on encrypted docs — users would email-and-remove-protection to collaborate. Microsoft shipped co-authoring-on-encrypted-content in 2022; it's now GA and works across Word/Excel/PowerPoint on desktop and web. This is the specific technical unlock to cite when a customer says "we tried encryption and it broke collaboration."
- **Copilot rollout is driving 2026's MIP surge.** The "can we deploy [[Microsoft 365 Copilot]] without sensitive data leaking into grounding?" question is answered by labels-plus-DSPM-for-AI. Customers who bought Copilot without labels are now back in the market for a labels deployment as a precondition for broader Copilot rollout. Lead Copilot conversations with "you need labels before you scale Copilot" — and quote a labels services engagement alongside the Copilot seats.
- **AIP migration closes on real deadlines.** Customers still running AIP unified-labeling client (retired March 2024), AIP scanner (superseded by the Purview scanner), or legacy AIP tenant config have unsupported configurations today. AIP-to-MIP migration is not pure lift-and-shift — label taxonomy often needs a review, policy syntax has changed, and on-prem scanner migration is its own project. This is a billable services story independent of net-new MIP growth.
- **Double Key Encryption is niche — don't lead with it.** DKE is the right answer for specific regulated scenarios (German BDSG data-sovereignty, French foreign-key-sovereignty, ITAR-regulated content, customers with a legal / compliance team that specifically prohibits Microsoft-held-only keys). Outside those scenarios, DKE adds complexity (second key service to operate) without commensurate value. Lead with it only when asked.
- **Competitive landscape:**
  - **Titus (Fortra)** — long-standing classification incumbent, email and file headers/footers, strong in defense / government / financial services. Wins in accounts with 5-10 year Titus deployments and non-Microsoft primary collaboration stacks. Loses on M365-native integration depth and total cost for Microsoft-shop accounts.
  - **Boldon James Classifier (Fortra, post-HelpSystems acquisition)** — similar to Titus, stronger in UK / EU government. Same competitive dynamics.
  - **Fortra Data Classification Suite** (the umbrella over Titus + Boldon James) — Fortra is actively bundling classification with their DLP / EDR / email-gateway stack; wins in accounts that want one-vendor data-security across classification + DLP + anti-phish.
  - **Seclore** — data-centric Enterprise Digital Rights Management (EDRM), persistent protection across cloud + on-prem. Wins in manufacturing / engineering accounts with heavy PLM / CAD content going to external suppliers. Loses in M365-centric accounts where MIP's native integration is decisive.
  - **Virtru** — email encryption + data-centric protection, strong in healthcare (HIPAA-focused), education, and regulated-SMB. Wins where customer wants ECRM email encryption without deep M365 integration. Loses as soon as the customer owns E3+.
  - **Digital Guardian (Fortra)** — classification + endpoint DLP + UEBA combo. Competes with MIP + DLP + IRM as a bundle; wins in non-Microsoft-shop accounts or where Fortra is the incumbent data-security vendor.
  - **Google Workspace Labels / Google DLP** — competitive if customer is Google-shop; labels live in Google Drive / Gmail with native classification. Not competitive in M365-primary accounts.
  - **Adobe Acrobat document security / rights management** — for PDF-heavy workflows; Adobe's classification reads MIP labels via the MIP SDK, so it's typically complementary rather than competitive.
- **Positioning vs those competitors:** Microsoft's edge is **depth of M365 integration** — labels applied in Word/Excel/PowerPoint/Outlook work identically on desktop/web/mobile without a separate client; container labels cover Teams/SharePoint/Groups natively; co-authoring-with-labels works; Copilot is label-aware out of the box; DLP shares the substrate so policy doesn't double-author. **Where Microsoft loses:** shops where the primary content estate is non-M365 (Adobe-heavy creative orgs, engineering orgs on PLM/CAD, accounts where most authoring happens in Google Workspace). Shops where EDRM requirements go beyond M365 surfaces to external-supplier workflows — Seclore is stronger there. Shops with long-standing Titus / Boldon James deployments where the incumbency cost is hard to dislodge. **Where Microsoft wins:** any M365 E3+ customer where labels are either absent or stuck on a legacy AIP config. That's most of the market.
- **Don't quote MIP without services.** Labels are a taxonomy exercise first, a tech deployment second. A customer who buys MIP licenses and tries to DIY the label taxonomy usually ends up with 15+ labels nobody uses. The deal shape should always include **a labels-design workshop** (typically 2-3 weeks, 3-5 labels designed, pilot-to-general-rollout sequenced). Customers who do labels-design-first have adoption curves that materially outperform those who don't.

## Related

- [[Microsoft Purview]] — the umbrella portfolio; MIP is Data Security pillar
- [[Microsoft Purview Data Loss Prevention]] — shares classification substrate; label-driven DLP is the highest-value pairing
- [[Microsoft Purview Insider Risk Management]] — label-aware IRM scoring
- [[Microsoft Purview DSPM]] — posture surface identifying unlabeled sensitive content
- [[Microsoft Purview DSPM for AI]] — label coverage for Copilot / LLM grounding
- [[Microsoft Defender for Cloud Apps]] — extends label enforcement into non-M365 SaaS
- [[Microsoft 365 Copilot]] — label-aware grounding; labels are the Copilot-governance precondition
- [[Microsoft 365 E3]] / [[Microsoft 365 Business Premium]] / [[Office 365 E3]] — P1 bundle
- [[Microsoft 365 E5]] / [[Microsoft Purview Suite]] — P2 bundle (auto-labeling, trainable classifiers, DKE)

## External links

- [Information Protection overview (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/information-protection)
- [Sensitivity labels documentation](https://learn.microsoft.com/en-us/purview/sensitivity-labels)
- [Auto-labeling policies](https://learn.microsoft.com/en-us/purview/apply-sensitivity-label-automatically)
- [Double Key Encryption](https://learn.microsoft.com/en-us/purview/double-key-encryption)
- [AIP to Purview Information Protection migration](https://learn.microsoft.com/en-us/purview/information-protection-move-from-legacy-classic-client)
- [Microsoft Purview product page](https://www.microsoft.com/en-us/security/business/microsoft-purview)
