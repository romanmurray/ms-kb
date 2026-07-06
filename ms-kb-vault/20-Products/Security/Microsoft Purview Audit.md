---
type: product
suite: Security
category: compliance
pillars: [Security]
deployment-model: [cloud]
status: ga
in-skus: [M365-E5, O365-E5, Purview-Suite]
aliases: [Audit, Advanced Audit, Purview Audit, Microsoft Purview Audit]
related:
  - "[[Microsoft Purview]]"
  - "[[Microsoft Purview eDiscovery]]"
  - "[[Microsoft Purview Data Lifecycle Management]]"
  - "[[Microsoft Purview Insider Risk Management]]"
  - "[[Microsoft Sentinel]]"
  - "[[Microsoft Defender XDR]]"
  - "[[Microsoft 365 E3]]"
  - "[[Office 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft Purview Suite]]"
  - "[[Microsoft 365 E5 Compliance]]"
tags: [product, security, purview, compliance, audit]
url: https://learn.microsoft.com/en-us/purview/audit-solutions-overview
---

# Microsoft Purview Audit

> **Tenant-wide activity log for M365.** Two tiers: **Standard** (90-day retention for most workloads, 180 days for Entra sign-ins; bundled in [[Microsoft 365 E3]] / [[Office 365 E3]]) and **Premium** (1-year default retention, configurable up to 10 years with the long-term retention add-on; high-bandwidth search API; crucial events; custom per-user / per-workload retention policies; bundled in [[Microsoft 365 E5]] / [[Microsoft 365 E5 Compliance]] / [[Microsoft 365 E7]] / [[Microsoft Purview Suite]]). Part of the **Risk and Compliance pillar of [[Microsoft Purview]]**.

## What it is

Audit is the **action log** side of M365 compliance — every administrative and user action across Exchange, SharePoint, OneDrive, Teams, Entra ID, Defender, Power Platform, Dynamics 365, and most Microsoft cloud services is captured as a unified audit record. Forms the evidentiary substrate for:

- **Legal discovery** — alongside [[Microsoft Purview eDiscovery]], audit logs answer "who did what when" while eDiscovery answers "what content exists." A defensible discovery program needs both.
- **Insider risk detection** — audit events feed [[Microsoft Purview Insider Risk Management]] scoring (download volume, sharing patterns, departing-employee anomalies).
- **Security investigation** — audit ingestion into [[Microsoft Sentinel]] / [[Microsoft Defender XDR]] for SOC analysts running incident response.
- **Compliance attestation** — auditor evidence for ISO 27001 / SOC 2 / HIPAA / NIST 800-171 / FedRAMP control testing (who accessed what, when policies changed, who escalated privileges).
- **Regulatory hold** — financial-services 17a-4, healthcare 21 CFR Part 11, sectoral mandates that require multi-year retention of administrative actions.

The product itself is straightforward (logs go in, retention applies, search comes out). The customer decision is almost always **Standard vs Premium tier and how long retention needs to be** — both are answered by the bundling math.

## Standard vs Premium

| Capability | Standard | Premium |
|---|---|---|
| Default retention | 90 days (180 days for Entra sign-in / audit logs) | **1 year** (configurable down to 90 days) |
| Maximum retention | 90-180 days (no extension) | **10 years** with Audit Long-Term Retention add-on |
| Custom audit retention policies | — | ✅ per-user, per-record-type, per-workload |
| Crucial events (MailItemsAccessed, Send, SearchQueryInitiatedExchange, SearchQueryInitiatedSharePoint) | — | ✅ |
| High-bandwidth Office 365 Management Activity API | Throttled, lower limits | **2,000 req/min** (10× Standard headroom) |
| PowerShell `Search-UnifiedAuditLog` cmdlet | ✅ | ✅ (deprecation announced — see Search section below) |
| Audit Search graph API + Search v2 portal | ✅ | ✅ |
| Audit log export | CSV (max 50K rows / search) | CSV + Sentinel ingestion + Graph API |
| Microsoft Graph audit search API | Limited tier | Full tier with concurrent-job headroom |

**Practical read:** Standard answers "we ran into a problem 3 weeks ago and need to look up who clicked what." Premium answers "regulator just asked for 18 months of access logs on this 50-person team." Any organization with regulatory exposure, insider-risk program, or active legal practice should be on Premium.

### Crucial events (Premium-only)

The four "crucial events" are high-value compliance signals that historically required custom log instrumentation. Premium captures them in the unified audit log out of the box:

- **MailItemsAccessed** — Exchange mailbox-item read events (when a user actually opened a message, not just synced a folder). Foundational for breach investigation: "did this attacker actually read the CFO's mail?"
- **Send** — outbound mail send events with destination metadata. Insider-threat / data-exfiltration signal.
- **SearchQueryInitiatedExchange** + **SearchQueryInitiatedSharePoint** — what users searched for. Departing-employee detection (searched for "salary survey" + "client list" + "compete agreement"), insider-investigation forensics, regulator-curiosity signal.

Standard tier customers don't get these events at all — there's no upgrade path short of Premium licensing. For incident response, this is the most-cited gap that pushes E3 customers to E5 / E5 Compliance.

## Cost model

- **Audit Standard** — bundled in [[Microsoft 365 E3]] / [[Office 365 E3]] / [[Microsoft 365 Business Premium]] (no incremental license cost).
- **Audit Premium** — bundled in [[Microsoft 365 E5]] / [[Microsoft 365 E7]] / [[Microsoft 365 E5 Compliance]] ($12/u/mo on E3 base) / [[Microsoft Purview Suite]] (academic + Frontline variants).
- **Audit Long-Term Retention add-on** — extends retention to 10 years for record types covered. Per-user-per-month add-on; only purchasable on top of an Audit Premium-eligible base SKU. Verify current pricing at quote time — moves with the Purview portfolio.
- **Sentinel ingestion** — exporting audit logs to [[Microsoft Sentinel]] is metered through Sentinel's Analytics-tier ingestion (M365 audit logs included free under the Defender XDR Benefit; see [[Microsoft Sentinel]] cost-model for the ~100 MB/user/day allowance and overage rates).

## Where it surfaces

- **Microsoft Purview portal** — `purview.microsoft.com` → Audit (primary search + export UI; new Audit Search v2 experience).
- **PowerShell** — `Search-UnifiedAuditLog` cmdlet (Exchange Online PowerShell). Microsoft has announced deprecation in favor of the Audit Search graph API and the portal Search v2 experience; existing scripts work today but plan a migration before Microsoft sets a hard sunset date.
- **Microsoft Graph audit search API** — programmatic case + search management; concurrent-job + retention controls; the strategic surface for SIEM / SOAR / matter-management integration.
- **Office 365 Management Activity API** — pull-based feed of audit records; the integration surface for legacy SIEM connectors. Premium tier gets 2,000 req/min throughput (10× Standard).
- **Microsoft Sentinel + Defender XDR** — audit logs flow into both as a signal source via the Defender XDR Benefit (free up to ~100 MB/user/day for E5; overage metered).
- **Microsoft 365 admin center** — limited admin-action audit surface (license assignment, role changes); the full unified audit log lives in the Purview portal.

## Long-term retention (7-year framing)

Many regulated industries need multi-year retention (FINRA 17a-4 = 7 years; HIPAA = 6 years; SOX = 7 years for some controls). The path:

1. **Audit Premium** as the base — gives 1-year default + custom-retention-policy capability.
2. **Audit retention policies** — per-record-type / per-user / per-workload retention up to **10 years**. Configurable in the Purview portal Audit settings.
3. **Audit Long-Term Retention add-on** required for retention beyond 1 year on most record types (some Entra ID / Exchange types extend to 10 years on Premium alone; the add-on is the safety net for full coverage).
4. **Watch the record-type coverage** — not every record type supports 10-year retention. The auditor question on regulator engagements is "do you retain these specific event types for the required period?" — verify the type list in the Purview Audit retention-policy schema rather than assuming blanket coverage.
5. **Search UX caveat** — multi-year audit searches against billions of records require the high-bandwidth API or the Audit Search v2 experience. PowerShell `Search-UnifiedAuditLog` will time out on long retention windows.

## eDiscovery integration

The Audit + eDiscovery story is the **defensible discovery** story. Audit logs are the evidentiary substrate that makes [[Microsoft Purview eDiscovery]] holds and searches admissible:

- **Defensible disposition** — when content is deleted under [[Microsoft Purview Data Lifecycle Management]] retention policies, audit logs capture the deletion event (who triggered, when, under which policy, which records). This is the evidence chain a regulator needs to accept "yes, we deleted X under our published retention policy" as a legitimate disposition.
- **Hold-event preservation** — audit logs of legal-hold creation / modification / release. Foundational for proving the chain of custody on preserved data.
- **Search-event preservation** — every eDiscovery search executed by legal-ops staff is itself audit-logged. Important for showing the regulator that legal teams haven't abused discovery powers.
- **Custodian-action correlation** — eDiscovery identifies *what* a custodian had; audit shows *what they did with it* (when they accessed it, who they sent it to, what they searched for). The two surfaces answer different questions about the same custodians.

For a defensible-discovery program, treat Audit Premium and eDiscovery Premium as a pair — quoting one without the other leaves an evidence gap that a serious regulator or opposing counsel will probe.

## Insider risk + security integration

- **[[Microsoft Purview Insider Risk Management]]** — audit events are a foundational signal source for IRM scoring. Download volume, anomalous sharing, departing-employee searches all trace back to specific audit events. Premium tier (with crucial events) gives IRM a richer signal set; Standard tier IRM is meaningfully less effective.
- **[[Microsoft Sentinel]]** — audit logs flow into Sentinel as a free Defender XDR Benefit data source for E5 customers (~100 MB/user/day allowance). Standard analytic-tier rules are pre-built for common detection patterns.
- **[[Microsoft Defender XDR]]** — audit signals appear in the unified incident graph for cross-product correlation (audit + endpoint + identity + email).
- **Adaptive Protection** ([[Microsoft Purview Insider Risk Management]] feature) — uses audit signals as one of several detection sources to dynamically adjust DLP / IRM policy strictness per user.

## Talking points

- **Standard is "lookup tool"; Premium is "compliance program."** Customers on E3 often think they have audit covered — they don't realize Standard is missing the crucial events (MailItemsAccessed, Send, SearchQueryInitiatedExchange + SharePoint). For breach investigation, insider risk, or any matter requiring proof of who-read-what, Standard is structurally inadequate. Lead with this gap when pitching E5 / E5 Compliance to E3 customers.
- **MailItemsAccessed is the single most-cited crucial event.** If a customer has a CISO or runs an incident-response playbook, show them the difference between knowing "the attacker authenticated" (Standard) vs "the attacker actually read these specific 47 messages" (Premium). It's the answer to the post-incident regulator question.
- **Custodian-licensing rule applies (same as eDiscovery).** Premium audit retention requires the user to be licensed at the time the action was taken. Putting Premium on the legal-ops or IR team is wrong — it has to be on the custodians whose activity needs preservation. Model the quote against full-workforce coverage.
- **Long-term retention is an add-on, not a default.** "We have 7-year retention" is wrong without the Audit Long-Term Retention add-on AND verifying record-type coverage. Burn-the-quote-twice mistake: quoting Premium and then discovering the retention add-on is missing during regulator engagement.
- **Audit + eDiscovery + DLM is the defensible-discovery triad.** Don't sell one without the others. Customers who buy eDiscovery Premium without Audit Premium have an evidence gap; customers who buy without DLM have no retention substrate.
- **Sentinel free ingestion is the SecOps wedge.** Audit logs flow into Sentinel as a free Defender XDR Benefit for E5 customers. For SOC-led conversations, this is "you already have it for free, why not pipe it to your SIEM" — converts E5 sunk cost into Sentinel adoption momentum.
- **Search-UnifiedAuditLog deprecation is a 2026 modernization talking point.** Customers with PowerShell-based audit-search scripts need to plan a migration to Audit Search v2 / Graph API before Microsoft sets a hard cutover. Services pitch for partners: audit-search modernization assessment.
- **Competitive landscape:** Splunk Enterprise Security + IBM QRadar + Sumo Logic + Elastic Security all ingest M365 audit logs through the Office 365 Management Activity API; Microsoft Audit competes by being native + included-in-bundle, not by being the analytics platform itself. The pitch isn't "replace Splunk with Audit" — it's "Audit is the source of truth; pipe it wherever you analyze." For greenfield SIEM, Sentinel + Audit is the consolidated story.

## Not the same as

| Microsoft Purview Audit is... | Not... | Why it matters |
|---|---|---|
| The **action log** for M365 (who did what when) | [[Microsoft Purview eDiscovery]] (what content exists) | Audit and eDiscovery answer different questions about the same custodians; a defensible program needs both. |
| Tenant-wide unified audit log (Exchange + SharePoint + OneDrive + Teams + Entra + Defender + Power Platform + D365) | Workload-specific admin logs | The unification is the point — investigators don't have to query 8 separate logs; one search hits all. |
| Premium tier (crucial events, 1-year default, high-bandwidth API) | Standard tier (90-180 days, no crucial events) | Standard is structurally inadequate for compliance and incident response. The upgrade path is E5 / E5 Compliance / Purview Suite. |
| Audit Long-Term Retention add-on (10-year capability) | Premium-default 1-year retention | "We have multi-year retention" requires both Premium AND the add-on. Verify record-type coverage. |
| Audit Search v2 (portal) + Microsoft Graph audit API (programmatic) | `Search-UnifiedAuditLog` PowerShell (deprecating) | Microsoft has announced PowerShell deprecation in favor of the API and v2 portal experience. Customers with legacy scripts need a migration path. |
| Audit log signal source for [[Microsoft Sentinel]] | The SIEM analytics platform itself | Audit produces records; Sentinel correlates and detects. Audit logs flow free into Sentinel for E5 customers under the Defender XDR Benefit. |
| Audit signal source for [[Microsoft Purview Insider Risk Management]] | Insider Risk Management itself | IRM consumes audit events as detection inputs (especially crucial events on Premium); without Premium, IRM scoring is meaningfully less effective. |
| Microsoft 365 admin sign-in audit | Entra ID sign-in logs | Sign-in logs are an Entra surface; audit covers the broader M365 action surface. Both flow into the unified audit log on Premium tier; Standard tier covers Entra sign-ins for 180 days. |

**Rule of thumb:** Audit = *activity* (an action log). eDiscovery = *content* (what data exists). DLM = *retention* (the substrate both ride on). All three are needed for a defensible compliance program.

## Related

- [[Microsoft Purview]] — umbrella portfolio; Audit is in the Risk and Compliance pillar
- [[Microsoft Purview eDiscovery]] — sibling product; content side of the defensible-discovery story
- [[Microsoft Purview Data Lifecycle Management]] — retention substrate; audit logs are themselves retained under DLM-style policies
- [[Microsoft Purview Insider Risk Management]] — audit events feed IRM detection scoring
- [[Microsoft Sentinel]] — audit log ingestion target via Defender XDR Benefit free data source
- [[Microsoft Defender XDR]] — audit signals appear in the unified incident graph
- [[Microsoft 365 E3]] / [[Office 365 E3]] — Standard tier bundled here
- [[Microsoft 365 E5]] / [[Microsoft Purview Suite]] / [[Microsoft 365 E5 Compliance]] — Premium tier bundled here

## External links

- [Audit solutions overview (Microsoft Learn)](https://learn.microsoft.com/en-us/purview/audit-solutions-overview)
- [Audit Standard vs Premium feature comparison](https://learn.microsoft.com/en-us/purview/audit-premium)
- [Configure audit retention policies](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies)
- [Office 365 Management Activity API](https://learn.microsoft.com/en-us/office/office-365-management-api/office-365-management-activity-api-reference)
- [Microsoft Purview product page](https://www.microsoft.com/en-us/security/business/microsoft-purview)
