---
type: product
pillars: [Security]
deployment-model: [cloud]
status: ga
in-skus: [M365-E5, O365-E5, Purview-Suite]
aliases: [Communication Compliance, Purview Communication Compliance, Microsoft Purview Communication Compliance, CommComp]
suite: Security
category: compliance
related:
  - "[[Microsoft Purview]]"
  - "[[Microsoft Purview Insider Risk Management]]"
  - "[[Microsoft Purview Data Loss Prevention]]"
  - "[[Microsoft Purview eDiscovery]]"
  - "[[Microsoft Purview DSPM for AI]]"
  - "[[Microsoft Purview Audit]]"
  - "[[Microsoft Teams]]"
  - "[[Exchange Online]]"
  - "[[Viva Engage]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft Purview Suite]]"
  - "[[Microsoft 365 E5 Compliance]]"
tags: [product, security, purview, compliance, supervision]
url: https://learn.microsoft.com/en-us/purview/communication-compliance
---

# Microsoft Purview Communication Compliance

> **Message-supervision platform** for inappropriate communication, sensitive-information leakage, and regulated-industry message review. Scans [[Microsoft Teams]] chat / channels / meetings, [[Exchange Online]] mail, [[Viva Engage]] (formerly Yammer) posts, and [[Microsoft 365 Copilot]] prompts + responses against ML-trained classifiers and policy templates. Part of the **Risk and Compliance pillar of [[Microsoft Purview]]**. Licensed through [[Microsoft 365 E5]] / [[Microsoft 365 E7]] / [[Microsoft 365 E5 Compliance]] / [[Microsoft Purview Suite]].

## What it is

Communication Compliance answers the regulator question: "How do you supervise employee communications for regulatory and policy violations, and demonstrate that supervision is happening?" The product runs continuously over enabled communication sources, scoring messages against active policies, queueing matches for human-analyst triage, and producing audit-trail evidence that a regulator can inspect.

The customer-facing decision is rarely "should we deploy Communication Compliance" — it's "which scenarios do we deploy policies for" + "who is the analyst team that triages the matches." It's a workflow product, not a black-box automation.

Three loose deployment shapes:

- **Workplace-conduct supervision** — harassment, threats, offensive language, conflict-of-interest detection. Driven by HR / legal / employee-relations stakeholders. Scope is usually broad (whole workforce) with low-volume serious-match expectation.
- **Regulatory message supervision** — financial-services 17a-4 / FINRA 4511 / SEC supervision rules / NYDFS Part 504, healthcare 21 CFR 11, government export-controls. Driven by compliance officers. Scope is usually narrow (regulated employee population) with high-volume sample-rate triage.
- **Sensitive-information leakage** — overlap with [[Microsoft Purview Data Loss Prevention|DLP]]: detects sensitive info patterns in communications. Communication Compliance is **the supervision side**; DLP is **the prevention side**. Both can run on the same content, addressing different audiences (analyst review vs end-user blocking).

## Policy templates

Communication Compliance ships with pre-built policy templates that customers configure rather than author from scratch. The current template set (April 2026):

- **Offensive language, profanity, and threats** — ML classifier for harassment, abusive language, threatening content. Typically scoped workforce-wide for HR conduct supervision.
- **Sensitive information** — pattern detection for credit cards, SSN, tax IDs, financial data, and customer-defined sensitive-information types. Configurable per regulation (PCI / HIPAA / GDPR / region-specific personal-data classifiers).
- **Regulatory compliance** — financial-services scenarios: stock manipulation language, gift / hospitality, money laundering, market-abuse signals, customer complaints. Designed for FINRA / SEC / NYDFS / FCA-regulated employee populations.
- **Conflict of interest** — detection of communications between flagged user groups (e.g., investment-banking advisory team and public-side trading desk). Supports MNPI / wall-crossing supervision.
- **Customer complaints** — detects inbound communication patterns indicating a complaint event; supports CFPB / consumer-protection regulator workflows.

Customers can also author **custom policies** combining classifiers, keyword dictionaries, sensitive-information types, and user-group scoping. ML classifiers can be tuned with feedback loops — analyst false-positive marks improve future scoring.

## Scope and sources

Coverage by source — the **native vs connector-based** distinction matters for deployment planning:

| Source | Native or connector | Notes |
|---|---|---|
| [[Microsoft Teams]] chat (1:1 + group) | Native | Full message body + edits + deletions captured |
| [[Microsoft Teams]] channels | Native | Standard + private + shared channels |
| [[Microsoft Teams]] meetings (chat, transcripts) | Native | Meeting chat + post-meeting transcript when generated |
| [[Exchange Online]] mail | Native | Inbound + outbound + internal; covers attachments via DLP integration |
| [[Viva Engage]] (formerly Yammer) | Native | Community + private message scope |
| [[Microsoft 365 Copilot]] prompts + responses | Native (via [[Microsoft Purview DSPM for AI]] integration) | Captures Copilot Chat prompts + grounded-response text; depends on DSPM for AI configuration |
| Bloomberg, Symphony, Refinitiv, FactSet | **Third-party connector** | Required for FINRA-regulated firms; connector ecosystem provided through Microsoft 365 third-party data import (formerly "data connectors") |
| Slack, Zoom Chat, WebEx, ICE Chat, WhatsApp Business | **Third-party connector** | Mainly via partner connectors (Movius, Globanet, TeleMessage, 17a-4 LLC) |
| SMS / iMessage / WhatsApp on mobile | **Third-party connector** | Required for FINRA off-channel-communication compliance; archive partner ecosystem |

The native sources cover a typical M365 deployment out of the box. The connector ecosystem is the bridge for regulated firms whose employees use trading-floor communication tools, mobile messaging, or non-Microsoft collaboration platforms.

## Analyst triage and workflow

The product's core workflow is **review queues with disposition** — not automated blocking. Matches surface in:

1. **Pending review** queue — analyst sees the matching message, surrounding context, sender / recipient details, classifier confidence score.
2. **Disposition decisions** — analyst marks: `Resolve` (false positive or addressed), `Notify` (auto-coach the user), `Tag and notify`, `Escalate` (to eDiscovery / legal / HR).
3. **Escalation to [[Microsoft Purview eDiscovery]]** — escalated matches create an eDiscovery case with the matching messages preloaded as evidence + custodian holds applied.
4. **Analyst-action audit trail** — every disposition decision is itself audit-logged (regulator-defensible chain of custody for the supervision program).

Role separation is required by design — analysts review messages in scoped views without seeing user identities by default (privacy-preserving review). Identity reveal requires elevated `Communication Compliance Investigators` role, audit-logged on access. This addresses the GDPR Article 32 + EU works-council "supervision must not become surveillance" tension.

## Adaptive Protection cross-reference

Communication Compliance signals **feed [[Microsoft Purview Insider Risk Management]] Adaptive Protection scoring**. A user accumulating Communication Compliance matches (especially in policy categories like "data leaks by disgruntled users") tips into a higher Adaptive Protection risk tier, which automatically tightens [[Microsoft Purview Data Loss Prevention|DLP]] policy strictness and [[Conditional Access]] requirements for that user. The integration:

- Communication Compliance match → IRM signal source → Adaptive Protection risk score adjustment → tighter DLP / CA policy automatically applied for that user.
- The reverse direction works too — a high IRM score can trigger heightened Communication Compliance scrutiny on that user's communications via custom-policy user-group scoping.

This is the strategic Microsoft pitch for the Risk-and-Compliance pillar: signals don't stay in their silos; they cross-feed across IRM / DLP / Communication Compliance / Adaptive Protection / Conditional Access.

## Regulated-industry framing

Communication Compliance is most-deployed in regulated populations. Common drivers:

- **FINRA Rule 3110 / 4511** (financial services) — broker-dealer supervision of registered representative communications. Books-and-records 17a-4 retention paired with active supervision.
- **SEC Investment Advisers Act** + **NYDFS Part 504** — registered investment-adviser communications; transaction-monitoring + supervision attestations.
- **FCA SYSC + MAR market-abuse** (UK) — equivalent for UK-regulated firms; Communication Compliance scopes the supervision side, [[Microsoft Sentinel]] / [[Microsoft Defender XDR]] handle the broader trade-surveillance landscape.
- **GDPR Article 32** + **EU works-council requirements** — process-integrity attestation that personal data is supervised proportionately; the privacy-preserving analyst workflow + role separation are the design answer to the works-council objection that supervision = surveillance.
- **HIPAA + 21 CFR Part 11** (healthcare / life sciences) — communications supervision in PHI-handling and clinical-trial contexts; less prescribed than financial-services but increasingly part of compliance program scope.
- **CFTC Rule 1.31 + 17a-4** off-channel communication enforcement — the 2022-2024 SEC / CFTC fine wave on off-channel communications (WhatsApp / personal SMS) made connector-based mobile + chat coverage a board-level question. Communication Compliance + the third-party-connector ecosystem is the Microsoft answer.

## Cost model

- **Audit Standard** N/A — Communication Compliance is Premium-only, not bundled in E3 / O365 E3.
- **Bundled** in [[Microsoft 365 E5]] / [[Microsoft 365 E7]] / [[Microsoft 365 E5 Compliance]] ($12/u/mo on E3 base) / [[Microsoft Purview Suite]] (academic + Frontline variants).
- **Per-custodian licensing** — like eDiscovery, Communication Compliance Premium licensing must be assigned to the **custodians being supervised**, not the analyst team. Model the quote against full regulated-employee headcount.
- **Third-party connector cost** — separate per-source licensing through partner ecosystems (Movius, Globanet, TeleMessage, 17a-4 LLC, etc.); not included in M365 / Purview Suite licensing. Verify connector vendor pricing at quote time for FINRA / off-channel deployments.
- **Bloomberg, Refinitiv, Symphony, Slack** — Microsoft maintains native connectors; configuration cost is typically T&M services rather than incremental per-user license.

## Where it surfaces

- **Microsoft Purview portal** — `purview.microsoft.com` → Communication Compliance (primary admin + analyst triage UI).
- **Microsoft Teams app** — analyst triage app within Teams for compliance officers who live in Teams (preview-quality feature, not a replacement for the portal).
- **Microsoft Graph audit search API** — programmatic access to disposition decisions for SIEM / SOAR integration.
- **Email notifications** — analysts receive alerts on new high-priority queue items.
- **Analyst training surface** — labeled feedback loop on classifier matches improves ML scoring over time.

## Talking points

- **It's a supervision workflow, not an automation product.** Customers asking for "automatic message blocking" want [[Microsoft Purview Data Loss Prevention|DLP]], not Communication Compliance. Lead with: "Communication Compliance creates the analyst triage queue; DLP creates the user-blocking policy. Most regulated customers need both."
- **Per-custodian licensing is the most common quoting mistake.** Customers try to license a 10-person compliance team. The license has to cover the people whose communications are being supervised. Model the quote against the regulated-employee population — for FINRA shops, that's typically the entire registered-rep workforce.
- **Connector ecosystem is the FINRA story.** The 2022-2024 off-channel-communication enforcement wave (SEC / CFTC fines exceeding $2.5B against major broker-dealers) made connector-based mobile + WhatsApp + SMS coverage a board-level requirement. Microsoft's native sources don't cover those; the partner connector ecosystem (Movius, Globanet, TeleMessage, 17a-4 LLC) is the bridge. Lead with this for any regulated-financial-services deal.
- **Adaptive Protection is the Purview pillar wedge.** Communication Compliance + IRM + DLP + Adaptive Protection is the cross-feeding signal story. For customers buying multiple Risk-and-Compliance products, position the Adaptive Protection auto-tightening as the differentiator vs point-product competitors. Theta Lake / Smarsh / Behavox can do supervision; they can't auto-tighten DLP and Conditional Access based on supervision signals.
- **Privacy-preserving analyst workflow is the EU answer.** Works-council deployments in EU subsidiaries hit "supervision = surveillance" objections. The default identity-anonymization in analyst views + audit-logged identity-reveal workflow is Microsoft's design answer; lead with this for EU-headquartered or EU-subsidiary deals.
- **Copilot prompt supervision is a 2026 talking point.** Communication Compliance + DSPM for AI integration extends supervision to Copilot prompts + responses. Regulated customers asking "how do we supervise our AI usage" — this is the answer. Forward-leaning pitch that tracks the 2025-2026 surge in AI-governance regulation.
- **Custom-classifier services pitch.** ML classifiers improve with feedback; partners can deliver classifier-tuning services for industry-specific vocabularies (insurance underwriting, pharma sales-rep compliance, energy-trading parlance). Recurring services revenue beyond the initial licensing motion.
- **Competitive landscape:**
  - **Theta Lake** — communications-compliance specialist; deepest connector breadth on UC platforms (Teams, Zoom, RingCentral, WebEx, Slack); strong on regulated-financial-services deployments. Microsoft wins on bundled-with-E5 economics + native M365 sources; Theta Lake wins on cross-platform breadth + UC-meeting depth (call transcripts, video).
  - **Smarsh Communication Intelligence** (formerly Actiance + Digital Reasoning) — broker-dealer / FINRA incumbent; richest mobile + off-channel coverage; Behavox-style ML supervision. Microsoft wins on M365 native + bundled pricing; Smarsh wins on regulated-financial-services depth + multi-platform legacy install base.
  - **Proofpoint Intelligent Compliance** (formerly NEXUS / TAP / Information Archiving) — email-supervision incumbent; recently expanded to broader UC. Microsoft wins on M365 native; Proofpoint wins on customers already standardized on the Proofpoint email-security stack.
  - **Behavox** — AI-driven trade-surveillance + communications platform; deep ML; strong on hedge-fund / quant-trading deployments. Microsoft Communication Compliance is more workflow-oriented; Behavox is detection-engine-oriented. Customers needing serious trade-surveillance often run both.
  - **Relativity Trace** — communications-supervision built on the Relativity platform; strong for shops already standardized on Relativity for eDiscovery. Microsoft wins on bundled M365 economics; Relativity wins on the legal-platform integration story.

## Not the same as

| Microsoft Purview Communication Compliance is... | Not... | Why it matters |
|---|---|---|
| **Supervision workflow** (analyst review queue + disposition) | [[Microsoft Purview Data Loss Prevention|DLP]] (user-side blocking) | Communication Compliance creates analyst triage; DLP enforces at the user. Different audiences; both run on overlapping content. Most regulated customers need both. |
| Communications supervision | [[Microsoft Purview Insider Risk Management|IRM]] (user-activity insider risk) | Communication Compliance scores messages; IRM scores users. Communication Compliance match → IRM signal → Adaptive Protection. Different abstraction levels. |
| Communications supervision | [[Microsoft Purview eDiscovery]] (legal hold + search) | Communication Compliance is proactive supervision; eDiscovery is reactive litigation discovery. Communication Compliance escalates to eDiscovery for matters that become legal proceedings. |
| Pre-built + custom ML classifiers | Custom regex + dictionary rules only | Modern Communication Compliance is ML-driven with classifier feedback loops; legacy "transport rules" approach was regex-only and fundamentally less effective. |
| Multi-source (Teams + Exchange + Viva + Copilot + connector ecosystem) | Email-only supervision | Old "Supervision Policies" predecessor (in legacy Security & Compliance Center) was email-focused. Communication Compliance is the modern multi-source replacement. |
| Theta Lake / Smarsh / Proofpoint Intelligent Compliance / Behavox / Relativity Trace | Communication Compliance's competitive lane | Different vendors. Microsoft's wedge: bundled-with-E5 + native-M365-sources + Adaptive Protection cross-feeding. Where Microsoft loses: cross-platform UC depth (Theta Lake) or regulated-financial-services connector breadth (Smarsh). |

**Rule of thumb:** Communication Compliance = *message review*. IRM = *user scoring*. DLP = *user blocking*. eDiscovery = *legal hold + search*. All four are signals into Adaptive Protection on E5 Compliance / Purview Suite.

## Related

- [[Microsoft Purview]] — umbrella portfolio; Communication Compliance is in the Risk and Compliance pillar
- [[Microsoft Purview Insider Risk Management]] — Communication Compliance match feeds IRM Adaptive Protection scoring
- [[Microsoft Purview Data Loss Prevention]] — sibling enforcement product; supervision side vs prevention side
- [[Microsoft Purview eDiscovery]] — escalation target for matches that become legal matters
- [[Microsoft Purview DSPM for AI]] — Copilot prompt + response supervision integration
- [[Microsoft Purview Audit]] — analyst-disposition audit trail
- [[Microsoft Teams]] — primary native source
- [[Exchange Online]] — primary native source
- [[Viva Engage]] — primary native source
- [[Microsoft 365 E5]] / [[Microsoft Purview Suite]] / [[Microsoft 365 E5 Compliance]] — Premium tier bundled here

## External links

- [Communication Compliance docs (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/communication-compliance)
- [Communication Compliance policy templates](https://learn.microsoft.com/en-us/purview/communication-compliance-policies)
- [Communication Compliance third-party connectors](https://learn.microsoft.com/en-us/purview/communication-compliance-channels)
- [Microsoft Purview product page](https://www.microsoft.com/en-us/security/business/microsoft-purview)
