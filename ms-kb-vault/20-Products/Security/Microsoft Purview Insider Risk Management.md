---
type: product
suite: Security
category: data-security
pillars: [Security]
deployment-model: [cloud]
in-skus: [M365-E5, O365-E5, Purview-Suite]
aliases: [IRM, Insider Risk, Insider Risk Management, Purview Insider Risk Management, Purview IRM]
part-of:
  - "[[Microsoft Purview]]"
related:
  - "[[Microsoft Purview]]"
  - "[[Microsoft Purview Data Loss Prevention]]"
  - "[[Microsoft Purview Information Protection]]"
  - "[[Microsoft Purview Communication Compliance]]"
  - "[[Microsoft Purview eDiscovery]]"
  - "[[Microsoft Purview DSPM]]"
  - "[[Microsoft Defender for Endpoint]]"
  - "[[Conditional Access]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft Purview Suite]]"
prerequisites:
  - "[[Microsoft 365 E5]]"
tags: [product, security, purview, data-security, insider-risk]
url: https://learn.microsoft.com/en-us/purview/insider-risk-management
---

# Microsoft Purview Insider Risk Management

> **Anomaly detection for employee-origin data risk.** Spots data exfiltration, departing-employee IP theft, accidental leaks, and insider threats using ML on M365 activity signals. Part of the **Data Security pillar of [[Microsoft Purview]]**. The *Adaptive Protection* feature feeds IRM's risk scores into [[Microsoft Purview Data Loss Prevention|DLP]] and [[Conditional Access]] so policies tighten automatically for high-risk users. Licensed through [[Microsoft 365 E5]] or [[Microsoft Purview Suite]].

## What it is

IRM watches user activity across M365 workloads (Exchange, SharePoint, OneDrive, Teams, endpoints via Defender for Endpoint, browser via Edge) and scores individual users against **policy templates** that describe common insider scenarios:

- **Data theft by departing employees** — heightened watch during the HR-flagged notice period, catches end-of-employment exfiltration patterns
- **General data leaks** — broad exfiltration detection for the whole workforce
- **Data leaks by priority users** — tighter thresholds for executives, finance, IP holders
- **Data leaks by disgruntled users** — correlates communication sentiment signals with data movement
- **Security-policy violations** — intersects with Defender signals (malware handling, policy bypass)
- **Risky AI usage** — new in 2025-2026, correlates DSPM-for-AI signals into IRM scoring

Alerts flow to an analyst triage queue. Analysts triage, then hand off to Communication Compliance, eDiscovery, HR, or legal depending on severity and case type. **Full separation between analyst views and user identity** is a pseudo-anonymization layer enforced by design — a compliance-required feature in EU / works-council markets.

### Adaptive Protection

IRM's marquee differentiator since 2023 is **Adaptive Protection** — a capability that converts a user's IRM risk score into **dynamic DLP policy** and **Conditional Access signals**:

- Low-risk users: normal DLP (warn on sensitive data)
- Moderate-risk users: stricter DLP (block sensitive data movement to USB / personal cloud)
- High-risk users: strictest DLP (block all sensitive data egress; re-auth; session controls)

This means policies tighten **automatically** around risky users without a human-in-the-loop — a big unlock for under-staffed security teams.

## Cost model

- **Bundled in [[Microsoft 365 E5]]** ($60 /user/month since July 1, 2026)
- **Bundled in [[Microsoft Purview Suite]]** ($12 /user/month add-on, requires [[Microsoft 365 E3]] or [[Office 365 E3]] base)
- **No standalone SKU** — IRM is not sold separately; E5 Compliance is the cheapest path for customers on E3.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Purview Insider Risk Management** (this note) | **Insider** risk: employees doing risky things with company data | External threat products | IRM looks *inward* at workforce behavior, not outward at threat actors |
| **[[Microsoft Defender XDR]]** | External threat detection (malware, phishing, intrusion) | IRM | Defender = *outsider* threats; IRM = *insider* risk |
| **[[Microsoft Purview Communication Compliance]]** | Message supervision for policy violations in Teams / email | IRM | Comm Compliance inspects *message content* against policy; IRM scores *activity patterns* across data movement |
| **[[Microsoft Purview Data Loss Prevention]]** | Policy-based data-movement blocks | IRM | DLP is rule-enforced (block / warn on match); IRM is ML-scored (risk profile over time). Adaptive Protection bridges them. |
| **[[Entra ID Governance]]** | Access lifecycle + reviews | IRM | Entra IDG = *who has access*; IRM = *what they did with that access* |

**Rule of thumb:** DLP is rule-based "did this specific action match a policy," IRM is ML-based "is this user's pattern of activity looking risky over time." Deploy together; they solve different halves of the same problem.

## Where it surfaces

- **Microsoft Purview portal** — `purview.microsoft.com` → Insider Risk Management (primary admin + analyst UI)
- **Microsoft 365 admin center** — license assignment
- **Defender XDR portal** — IRM alerts cross-surface as incidents for SOC analyst review
- **Microsoft Entra admin center** — Adaptive Protection surfaces as user-risk signals consumed by [[Conditional Access]] policies
- **End-user surfaces** — generally invisible to end users by design; only actions (Adaptive Protection-triggered DLP blocks, Conditional Access step-up) surface

## Prerequisites

- [[Microsoft 365 E5]] OR [[Microsoft Purview Suite]] (on top of [[Microsoft 365 E3]] or [[Office 365 E3]])

## Recommended companions

Not licensing prerequisites — but IRM detection quality suffers meaningfully without them:

- Defender for Endpoint P2 deployed via [[Microsoft Defender for Endpoint]] — endpoint activity signals deepen IRM detection quality substantially
- Information Protection labels deployed via [[Microsoft Purview Information Protection]] — label-aware IRM policies catch more of the right things
- For HR signal ingest: HR connector configured with an HRIS source (Workday, SAP SuccessFactors, BambooHR, etc.) — enables the "departing-employee" template
- Works-council / EU deployments: privacy-preserving configuration (anonymization on by default, role separation for analyst views)

## VAR positioning

- **The pitch: "your biggest breach risk sits at desks you paid for."** Verizon DBIR / IBM Cost-of-a-Breach numbers consistently show insider incidents as ~20% of breaches and significantly higher cost-per-incident than most external breaches. IRM is the direct answer — it's the only Purview product dedicated to *insider* activity. For customers worrying about IP theft, compliance exposure, or regulated-data handling, IRM is the deal-shaper.
- **Departing-employee deal is the quickest-win scenario.** Every enterprise has turnover; every enterprise has leavers who email files to themselves. IRM's departing-employee template needs only HR integration + 30 days of activity baseline to start flagging exfil events. Customers see value in 60-90 days — a fast-validation pitch compared to most security products.
- **Adaptive Protection is the 2024+ upgrade pitch.** Customers with existing DLP deployments (common — DLP is E3) can layer IRM via E5 Compliance to get Adaptive Protection. The story is "your DLP policies are static; Adaptive Protection makes them dynamic." Concrete, visible, measurable — shows up as reduced false-positive volume (Strict DLP for 2% of workforce, not 100%).
- **E5 Compliance ($12) is the usual attach path.** Customers on E3 who want IRM almost never jump to full E5 — E5 Compliance is the right SKU. Attach with eDiscovery Premium, DSPM, DSPM for AI, DLM in the same quote; the $12 covers the whole Purview compliance story.
- **Deployment gotcha: IRM without DfE is weak.** Customers running IRM without [[Microsoft Defender for Endpoint]] miss 50-70% of the endpoint exfiltration signal (USB, local upload, print-screen). When quoting IRM, check DfE coverage. If absent, quote DfE P2 alongside — otherwise the customer buys IRM and blames the tool when the signal quality is poor.
- **Privacy compliance is a gate in EU / works-council markets.** German, French, Dutch deployments need works-council agreements; IRM's anonymization + role-separation features exist because of this. Frame early: "this is designed for works-council markets — here's the anonymization layer." Without that framing, deals stall in legal review.
- **Competitive landscape:**
  - **DTEX Systems** — deep endpoint telemetry, strong insider-threat heritage (ex-Symantec DNA). Wins on endpoint-only depth; loses on M365 + email + cloud breadth and on price.
  - **Code42 Incydr** (part of Mimecast since 2024 acquisition) — strong at file-movement detection specifically; weaker on behavioral analytics. Often deployed alongside M365 E3; IRM replaces it for E5 Compliance customers.
  - **Forcepoint Insider Threat** — legacy Raytheon DLP + insider heritage, government-sector stronghold. Wins on cross-domain (air-gapped) scenarios; loses on M365-cloud-native coverage and UX.
  - **Proofpoint Insider Threat Management** (formerly ObserveIT) — strong on user session recording / replay; weaker on ML scoring. Complementary rather than directly competitive in many deployments.
- **Positioning vs those competitors:** Microsoft wins on **M365-native signal breadth** (Exchange + SharePoint + Teams + OneDrive + endpoint via DfE + browser via Edge + AI via DSPM for AI) and on **Adaptive Protection** (no competitor has a direct equivalent that ties risk score into DLP + Conditional Access natively). Loses on **endpoint-only depth vs DTEX** and **session-recording / replay vs Proofpoint ITM** — if the customer needs full keystroke/screen recording for forensics, IRM is not the right answer alone. Competitive framing: "IRM + DfE + DLP is broader than any point product; add DTEX/ITM if you need depth on a specific surface."

## Related

- [[Microsoft Purview]] — the umbrella portfolio; IRM is Data Security pillar
- [[Microsoft Purview Data Loss Prevention]] — Adaptive Protection bridges IRM risk into DLP policy
- [[Microsoft Purview Information Protection]] — label-aware IRM policies need IP deployed first
- [[Microsoft Purview Communication Compliance]] — handoff surface for message-based cases
- [[Microsoft Purview eDiscovery]] — investigation / legal-hold surface for confirmed insider cases
- [[Microsoft Purview DSPM]] — posture umbrella whose signals feed IRM scoring
- [[Microsoft Defender for Endpoint]] — recommended signal source; IRM without DfE is meaningfully weaker
- [[Conditional Access]] — consumes Adaptive Protection risk as a sign-in condition
- [[Microsoft 365 E5]] / [[Microsoft Purview Suite]] — the two licensing paths

## External links

- [Insider Risk Management docs (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/insider-risk-management)
- [Adaptive Protection in IRM](https://learn.microsoft.com/en-us/purview/insider-risk-management-adaptive-protection)
- [Microsoft Purview product page](https://www.microsoft.com/en-us/security/business/microsoft-purview)
