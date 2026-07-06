---
type: product
suite: Security
category: data-security
status: ga
pillars: [Security]
deployment-model: [cloud]
in-skus: [M365-E5, O365-E3, O365-E5, Purview-Suite]
aliases: [DLP, Purview DLP, M365 DLP]
part-of:
  - "[[Microsoft Purview]]"
related:
  - "[[Microsoft Purview]]"
  - "[[Microsoft Purview Information Protection]]"
  - "[[Microsoft Purview Insider Risk Management]]"
  - "[[Microsoft Purview DSPM]]"
  - "[[Microsoft Purview DSPM for AI]]"
  - "[[Microsoft Defender for Cloud Apps]]"
  - "[[Microsoft Defender for Endpoint]]"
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
tags: [product, security, purview, data-security, dlp]
url: https://learn.microsoft.com/en-us/purview/dlp-learn-about-dlp
---

# Microsoft Purview Data Loss Prevention

> **Policy-based detection and blocking of sensitive-data movement across M365, endpoints, Teams, and connected SaaS.** Part of the **Data Security pillar of [[Microsoft Purview]]**. Shares classifiers and sensitivity labels with [[Microsoft Purview Information Protection]]; consumes insider-risk signals from [[Microsoft Purview Insider Risk Management]] via *Adaptive Protection*; extends to non-Microsoft SaaS through [[Microsoft Defender for Cloud Apps]]. Basic DLP (Exchange, SharePoint, OneDrive, Teams-channel) is bundled in [[Microsoft 365 E3]] / [[Microsoft 365 Business Premium]] / [[Office 365 E3]]; Endpoint DLP and Teams-chat DLP require [[Microsoft 365 E5]] or [[Microsoft Purview Suite]].

## Provides features

- [[Data Loss Prevention]] policies
- [[Endpoint DLP]]

## What it is

Purview DLP is the rule-enforced side of Microsoft's data-protection stack. Where [[Microsoft Purview Information Protection|MIP]] *classifies* content (sensitivity labels, trainable classifiers, sensitive info types) and [[Microsoft Purview Insider Risk Management|IRM]] *scores* user behavior, DLP is the **enforcement layer** that turns "this content matches this classification" into "notify the user / block the action / require override / encrypt in place."

### Where DLP runs

DLP evaluates content against policy at each supported surface:

- **Exchange Online** — inspects mail flow (inbound and outbound), applies label-based and classifier-based rules, can block sends to external recipients, apply encryption (OME), or redirect for manager approval.
- **SharePoint Online / OneDrive for Business** — scans at-rest documents and blocks/warns on sharing actions. Covers external-sharing and unmanaged-device downloads.
- **Teams (channels + chat)** — blocks sensitive content in 1:1 and channel messages. Channel DLP is broadly licensed; chat DLP is the premium tier gated behind E5 / E5 Compliance.
- **Endpoint DLP** — native agent on Windows 10/11 and macOS (no separate install — rides the Defender/Intune client). Monitors copy-to-USB, upload-to-browser, print, clipboard, copy-to-network-share, Bluetooth/RDP transfers. **The biggest deployment value driver** and the reason most customers step up to E5 Compliance.
- **Browser DLP** — native in [[Microsoft Edge]]; extension for Chrome. Monitors uploads, downloads, and copy/paste into sensitive-data destinations.
- **On-premises file shares** — via the Purview information-protection scanner (same scanner that applies MIP labels on-prem); DLP rules evaluated as labels are applied.
- **Non-Microsoft SaaS** — DLP extends into SaaS apps connected through [[Microsoft Defender for Cloud Apps]] (Salesforce, Box, ServiceNow, Dropbox, and more). Shared classifiers mean a policy written once covers M365 + SaaS.

### Classification substrate

DLP detection is powered by the same classification engine as Information Protection:

- **Sensitive info types (SITs)** — ~300 out-of-box patterns (credit cards, SSNs, tax IDs, health record numbers, etc.); custom SITs via regex + keyword + proximity logic.
- **Trainable classifiers** — ML models trained on tenant data (source code, legal contracts, resumes, financial statements); premium tier, E5.
- **Sensitivity labels** ([[Microsoft Purview Information Protection]]) — policies can match "anything labeled Confidential / Internal" without re-classifying.
- **Exact Data Match (EDM)** — hashes customer data (employee IDs, customer records) for precise matching with low false-positive rates; premium tier, E5.
- **Document fingerprinting** — matches forms and templates by shape; premium tier, E5.

### Policy actions

Per rule, DLP can: **notify** the user (policy tip in Word/Outlook/etc.), **warn-with-override** (user can proceed with justification), **block-with-override**, **block-no-override**, **encrypt** (apply a label that encrypts), **restrict access** (downgrade sharing), **redirect for approval**, or generate an incident for SOC / compliance review without user-facing action.

### Adaptive Protection

The marquee integration since 2023: [[Microsoft Purview Insider Risk Management|IRM]] feeds per-user risk scores into DLP so policies **tighten automatically for risky users** without a human-in-the-loop:

- Low-risk users → default DLP (warn on sensitive data)
- Moderate-risk users → stricter DLP (block sensitive-data movement to USB / personal cloud)
- High-risk users → strictest DLP (block egress entirely; require re-auth; session controls)

Requires IRM licensed (E5 or E5 Compliance). This is the most common reason an E3-on-basic-DLP customer steps up — static DLP policies frustrate users because they apply uniformly; Adaptive Protection restricts to the 2-5% of the workforce actually behaving riskily. *GA.*

### DLP for Copilot / generative AI

DLP policies can block sensitive content from being referenced by [[Microsoft 365 Copilot]] grounding or from being pasted into Copilot prompts. [[Microsoft Purview DSPM for AI]] is the visibility layer; DLP is the enforcement layer for the AI surface. *GA for M365 Copilot surfaces; DSPM for AI GA April 2026.*

## Cost model

DLP is tiered — basic features ride the E3-family SKUs; advanced features require E5 / E5 Compliance. Budget conversations usually center on whether Endpoint DLP (the unlock) is worth the step-up.

- **Basic DLP (Exchange, SharePoint, OneDrive, Teams **channel** DLP):** bundled in
  - [[Microsoft 365 E3]] (~$36 /user/month)
  - [[Microsoft 365 Business Premium]] (~$22 /user/month — SMB equivalent)
  - [[Office 365 E3]] (~$26 /user/month — O365-only equivalent)
- **Endpoint DLP + Teams **chat** DLP + trainable classifiers + EDM + document fingerprinting:** bundled in
  - [[Microsoft 365 E5]] ($60 /user/month since July 1, 2026)
  - [[Microsoft Purview Suite]] ($12 /user/month add-on, requires [[Microsoft 365 E3]] / [[Office 365 E3]] base)
- **Adaptive Protection:** requires IRM licensed (E5 or E5 Compliance — same tiers as advanced DLP).
- **DLP extended to non-M365 SaaS:** requires [[Microsoft Defender for Cloud Apps]] licensed (bundled in [[Microsoft 365 E5]] / [[Microsoft Defender Suite]] / [[Enterprise Mobility + Security E5]]; standalone ~$3.50 /user/month).
- **No standalone Purview-DLP SKU** — unlike MDO or MDE, you can't buy "just DLP." It attaches to the M365 SKU family.

> **Rule of thumb for the step-up math:** an E3 customer at 500 users wanting Endpoint DLP pays $12 × 500 = $6,000/month for E5 Compliance (full Purview compliance stack), vs. $21 × 500 = $10,500/month to jump to full E5. E5 Compliance is the right answer unless the customer also needs Defender XDR, Teams Phone, or Power BI Pro.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Purview Data Loss Prevention** (this note) | Policy-based enforcement — "did this specific action match a policy? block/warn/notify" | [[Microsoft Purview Insider Risk Management]] | DLP is **rule-based** (deterministic, match-on-action); IRM is **ML-scored** (user-risk pattern over time). Adaptive Protection bridges them — IRM score drives DLP policy tier. Deploy together. |
| **[[Microsoft Purview Information Protection]]** | Classifies content (sensitivity labels, classifiers, SITs) | DLP | MIP decides **what the data is**; DLP decides **what can happen to it**. Same classification engine; different job. MIP without DLP has no enforcement; DLP without MIP loses the label-driven policy layer. |
| **[[Microsoft Defender for Cloud Apps]]** DLP features | DLP for non-M365 SaaS (Salesforce, ServiceNow, Box, Dropbox) | Purview DLP | MDCA **extends** Purview DLP classifiers into third-party SaaS. Not a replacement — same policy engine, wider surface. E5 Security + E5 Compliance together cover end-to-end. |
| **[[Microsoft Defender for Office 365]]** | Threat protection for email + collaboration (anti-phish, Safe Links, Safe Attachments) | DLP | MDO protects against **threats coming in** (malware, phishing); DLP prevents **sensitive data going out**. Run both; they solve different halves of the email-security problem. |
| **[[Microsoft Intune]] MAM / APP protection policies** | Conditional prevent-copy-paste between managed and unmanaged apps on mobile | Endpoint DLP | Intune MAM prevents **cross-app** data movement on mobile at the OS-container level; Endpoint DLP monitors **any app's** interaction with sensitive content on Windows/Mac. Complementary. |
| **Legacy "Office 365 DLP" / "Exchange DLP"** | Pre-Purview DLP branding (2014-2022) | Purview DLP | Same product line, earlier names. All current DLP is "Purview DLP" — older docs, admin-center breadcrumbs, and PowerShell cmdlets still reference the legacy names. |

**Rule of thumb:** MIP = classification. DLP = enforcement. IRM = behavioral scoring. MDCA = reach into non-M365 SaaS. Customers on any one of these without the others leave obvious gaps — sell them as a stack, not individually.

## Where it surfaces

- **Microsoft Purview portal** (`purview.microsoft.com` → Data Loss Prevention) — primary admin UI for policy authoring, rule management, alert triage. *GA.*
- **Microsoft 365 Defender portal** — DLP alerts correlate into Defender XDR incidents when paired with MDE/MDCA. *GA.*
- **End-user surfaces** — policy tips in Outlook / Word / Excel / PowerPoint / Teams; justification prompts for warn-with-override rules; block notifications at upload / USB / print time on endpoints. *GA.*
- **Microsoft Edge** — native browser DLP surface; Chrome extension delivers equivalent UX. *GA.*
- **Windows 10/11 + macOS endpoints** — Endpoint DLP rides the Defender/Intune client; no separate agent. *GA.*
- **[[Microsoft Sentinel]]** — DLP events flow through the Defender XDR connector; available in the unified SOC experience. *GA.*
- **[[Microsoft Security Copilot]]** — embedded triage for DLP incidents (summarize the match, suggest policy tuning). *GA; consumption-priced.*
- **PowerShell / Graph API** — policy management and incident export available for automation. *GA.*

## Prerequisites

- [[Microsoft Entra ID]] tenant
- One of: [[Microsoft 365 E3]] / [[Microsoft 365 Business Premium]] / [[Office 365 E3]] (minimum for basic DLP) — or step up to [[Microsoft 365 E5]] / [[Microsoft Purview Suite]] for Endpoint + Teams-chat DLP and premium classifiers.
- For Endpoint DLP: Windows 10/11 or macOS devices onboarded to the Microsoft Endpoint DLP service (uses the Defender for Endpoint client stack; MDE license not strictly required for DLP-only, but MDE is the recommended path).

Sub-feature companions (Adaptive Protection via IRM, SaaS-extended DLP via MDCA) are covered in **Recommended companions** below — they unlock specific DLP capabilities but aren't prerequisites for the base product.

## Recommended companions

Not licensing prerequisites — but DLP deployments without these leave visible gaps:

- [[Microsoft Purview Information Protection]] — label-driven policies are dramatically easier to author and maintain than pure classifier/SIT-based rules. Deploy labels first, DLP second.
- [[Microsoft Defender for Endpoint]] — Endpoint DLP uses the MDE client stack; MDE P2 licensed means endpoint-activity telemetry deepens DLP detection quality and enables Adaptive Protection integration with endpoint signals.
- [[Microsoft Purview Insider Risk Management]] — unlocks Adaptive Protection, the single biggest DLP-experience upgrade.
- [[Microsoft Defender for Cloud Apps]] — extends DLP into the SaaS estate; same policies, wider surface.
- [[Microsoft Purview DSPM]] — posture dashboard surfaces DLP coverage gaps (unlabeled sensitive data, policies not applied to certain workloads).
- [[Microsoft Purview DSPM for AI]] — for customers deploying [[Microsoft 365 Copilot]] / [[Microsoft Agent 365]], pair DLP for Copilot with DSPM for AI visibility.

## VAR positioning

- **Endpoint DLP is the deal-shaper.** Basic DLP (Exchange/SP/OD + Teams channel) ships in E3 — customers often have it turned on at baseline. The step-up pitch is **Endpoint DLP**: block USB copies, browser uploads, clipboard operations, print jobs. This is what compliance officers and CISOs actually want when they say "we need DLP." If the customer is on E3 and has ever had a data-exfiltration incident (or auditor finding), Endpoint DLP is the answer; E5 Compliance is the SKU.
- **Adaptive Protection is the upgrade pitch, not the opening pitch.** Customers new to DLP get overwhelmed by Adaptive Protection's risk-tier complexity. Open with static policies for the top 2-3 sensitive-data types (PII, financial records, source code if dev-heavy), prove value in 60 days, then layer Adaptive Protection via IRM. Leading with Adaptive Protection requires IRM licensed AND a working policy baseline — rare in first deployments.
- **Labels-first deployment order is the right-speed motion.** Customers who deploy DLP without MIP labels deployed first write policies against SITs only ("match credit card numbers") and hit false-positive volume that kills adoption. The right order: MIP labels deployed to the top 3 content types → auto-labeling policies → DLP policies that match *labels* (not raw patterns). Sell the services sequence, not just the licenses.
- **Teams-chat DLP is often the unexpected lever.** Channel DLP is E3-tier; chat DLP is E5/E5 Compliance. In customers where Teams is the primary collaboration surface (most now), "basic DLP" misses 1:1 and group chat — the exact surface where sensitive data usually leaks. Quote chat DLP as a specific Endpoint-DLP companion; it's cheaper to argue than a generic "get more DLP" pitch.
- **Regulated verticals auto-qualify.** Financial services (GLBA, FINRA), healthcare (HIPAA), retail/hospitality (PCI-DSS), government contractors (CUI, ITAR, CMMC) — DLP is compliance-framework-mandated in all of these. Pair with [[Microsoft Purview Suite]] and [[Microsoft Purview eDiscovery]] Premium in the same quote; the buying committee (CISO + Compliance + Legal) is aligned.
- **The Copilot attachment story.** Security-skeptical customers considering [[Microsoft 365 Copilot]] ask "what stops sensitive data from flowing into LLM prompts / responses?" DLP-for-Copilot + [[Microsoft Purview DSPM for AI]] is the answer. Position as "you can't responsibly deploy Copilot without the Purview governance layer" for the legal/compliance reviewers blocking Copilot rollouts.
- **Licensing math: E5 Compliance usually beats full E5 for DLP-only buyers.** A typical 500-user E3 customer wanting Endpoint DLP + chat DLP + Adaptive Protection pays $12 × 500 = $6,000/month (E5 Compliance) vs $10,500/month (step to full E5). E5 Compliance wins unless the customer also wants XDR / Teams Phone / Power BI Pro — in which case full E5 is cheaper than adding the pieces separately.
- **Competitive landscape:**
  - **Symantec DLP (Broadcom)** — the enterprise incumbent; broadest multi-channel coverage (network, email, endpoint, discovery). Wins on cross-platform depth (Linux endpoint, legacy apps) and in accounts with 5+ year Symantec incumbency. Loses on M365-native integration, modern UX, deployment complexity, and the Broadcom-acquisition customer-sentiment tax.
  - **Forcepoint DLP** — government / defense stronghold, cross-domain / air-gapped strength. Wins in regulated verticals with non-Microsoft endpoints. Loses on M365 cloud-native coverage and per-seat economics vs E5 Compliance.
  - **Trellix DLP (McAfee legacy)** — similar to Symantec with less product momentum post-McAfee-split. Rarely wins net-new; holds install base.
  - **Netskope DLP / Zscaler DLP** — DLP as part of SASE/SSE stack. Win in accounts where the customer has committed to a third-party SSE / SWG as the primary network-security layer. Lose in Microsoft-shop accounts where Defender + Purview delivers equivalent coverage natively.
  - **Proofpoint Information Protection** — email-centric DLP + insider-threat add-ons, strong in financial services. Often paired with Proofpoint email security; displaced by MDO + Purview DLP when the email-security incumbent changes.
  - **Nightfall AI** — cloud-native API-first DLP. Wins in dev-centric / SaaS-native orgs that want DLP embedded in CI/CD and developer tooling. Complementary to Purview DLP rather than displacing it in most deals.
  - **Varonis** — data-access governance with DLP features; often deployed **alongside** Purview DLP for the file-permissions + access-anomaly story Purview covers less deeply.
  - **Code42 Incydr** (Mimecast, post-2024 acquisition) — file-movement detection closer to IRM than to classic DLP; increasingly converged story. Displaced by Purview IRM + DLP for E5 Compliance customers.
- **Positioning vs those competitors:** Microsoft's edge is **tenant-native depth** — DLP runs inside M365 as a native service, no connectors to maintain on the SP/OD/Exchange/Teams side; Endpoint DLP uses the MDE/Intune client already deployed; Edge browser DLP has no extension overhead. Shared classifiers/labels with MIP eliminate the dual-policy authoring tax customers pay with Symantec/Forcepoint. **Where Microsoft loses:** shops with heavy non-Windows/Mac endpoint estates (Linux desktops, legacy POS terminals) — Endpoint DLP is Windows/macOS only, so Linux DLP needs a third-party. Shops with deep non-Microsoft SaaS portfolios where MDCA's connector coverage is thinner than Netskope/Zscaler's network-layer inspection. Accounts where DLP is viewed as a network problem (firewall-adjacent) rather than a data problem. **Where Microsoft wins:** any Microsoft-shop account that already pays for E3+, where the services/integration tax of a third-party DLP outweighs the license-line savings. That's most of the SMB-through-mid-market segment and a growing share of enterprise.
- **Don't quote DLP to a customer who doesn't know what sensitive data they have.** A DLP deployment on a customer with no data classification inventory produces a false-positive flood and a failed rollout. If the customer can't name their top 3 sensitive-data types, quote a **data-discovery engagement** (Purview DSPM + MIP services) **first** — DLP second, after labels are deployed. Skipping this step is the most common cause of DLP deployment failure.

## Related

- [[Microsoft Purview]] — the umbrella portfolio; DLP is Data Security pillar
- [[Microsoft Purview Information Protection]] — classification engine shared with DLP; label-driven policies
- [[Microsoft Purview Insider Risk Management]] — Adaptive Protection source (risk-tier-driven DLP)
- [[Microsoft Purview DSPM]] — posture dashboard surfacing DLP coverage gaps
- [[Microsoft Purview DSPM for AI]] — AI-interaction visibility; DLP for Copilot enforcement
- [[Microsoft Defender for Cloud Apps]] — extends DLP classifiers into third-party SaaS
- [[Microsoft Defender for Endpoint]] — endpoint signal source; client stack Endpoint DLP rides
- [[Microsoft 365 E3]] / [[Microsoft 365 Business Premium]] / [[Office 365 E3]] — basic DLP bundle
- [[Microsoft 365 E5]] / [[Microsoft Purview Suite]] — Endpoint DLP + Teams-chat DLP + premium classifiers

## External links

- [DLP overview (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/dlp-learn-about-dlp)
- [Endpoint DLP getting started](https://learn.microsoft.com/en-us/purview/endpoint-dlp-getting-started)
- [Adaptive Protection in DLP](https://learn.microsoft.com/en-us/purview/insider-risk-management-adaptive-protection)
- [DLP for Microsoft 365 Copilot](https://learn.microsoft.com/en-us/purview/dlp-microsoft365-copilot-learn-about)
- [Microsoft Purview product page](https://www.microsoft.com/en-us/security/business/microsoft-purview)
