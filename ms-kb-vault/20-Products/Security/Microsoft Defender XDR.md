---
type: product
suite: Security
category: threat-protection
status: ga
pillars: [Security]
deployment-model: [cloud]
in-skus: [Defender-Suite, M365-A5, M365-E5, M365-E7]
aliases: [Defender XDR, M365 Defender, Microsoft 365 Defender, MTP, Microsoft Threat Protection]
part-of:
  - "[[Microsoft Security]]"
related:
  - "[[Microsoft Defender for Endpoint]]"
  - "[[Microsoft Defender for Office 365]]"
  - "[[Microsoft Defender for Identity]]"
  - "[[Microsoft Defender for Cloud Apps]]"
  - "[[Microsoft Defender Vulnerability Management]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Microsoft Defender for AI]]"
  - "[[Microsoft Entra ID Protection]]"
  - "[[Microsoft Purview Data Loss Prevention]]"
  - "[[Microsoft Purview Insider Risk Management]]"
  - "[[Microsoft Sentinel]]"
  - "[[Microsoft Security Copilot]]"
tags: [product, security, xdr, soc, defender]
url: https://learn.microsoft.com/en-us/defender-xdr/
---

# Microsoft Defender XDR

> **The unified SOC portal for the entire Microsoft security stack.** Correlates signals across endpoint, email, identity, SaaS apps, cloud workloads, AI workloads, DLP, and insider risk into a single incident queue at `security.microsoft.com`. Runs attack disruption (auto-containment across products), self-healing, and cross-product threat hunting with unified KQL. **[[Microsoft Sentinel]] is now GA inside the same portal** — customers onboarding Sentinel after July 1, 2025 are auto-connected; unified SecOps (Defender XDR + Sentinel in one pane) is the current-state experience, not a future roadmap. XDR itself is not a separately-sold SKU — it activates whenever a customer licenses any combination of the underlying Defender products. Formerly branded **Microsoft 365 Defender** and before that **Microsoft Threat Protection (MTP)**; current docs use Defender XDR exclusively.

## What it is

Defender XDR is the cross-product correlation layer that sits above the individual Defender products. Each product (MDE, MDO, MDI, MDCA, MDVM, MDC, Defender for AI) generates its own alerts independently; XDR stitches those alerts into **incidents** — multi-signal attack narratives — and runs automated response actions that span products. The core pitch is *one incident queue, not eleven alert queues*; the practical delivery is the Defender portal at `security.microsoft.com`.

### Products whose signals feed Defender XDR

Per current Microsoft docs, XDR correlates signals from any of these that a customer has licensed:

- **[[Microsoft Defender for Endpoint]]** — Windows / macOS / Linux / iOS / Android endpoint EDR + next-gen AV
- **[[Microsoft Defender for Office 365]]** — email/collab threat protection (Safe Links, Safe Attachments, anti-phishing, attack simulation)
- **[[Microsoft Defender for Identity]]** — on-premises Active Directory threat detection
- **[[Microsoft Defender for Cloud Apps]]** — CASB (Shadow IT, SaaS threat protection, OAuth app governance, Conditional Access App Control)
- **[[Microsoft Defender Vulnerability Management]]** — asset inventory + risk-based vulnerability assessment
- **[[Microsoft Defender for Cloud]]** — CNAPP (cloud workload protection, posture, AI threat protection via the Defender for AI sub-plan)
- **[[Microsoft Defender for AI]]** — gen AI threat protection (subset of Defender for Cloud; alerts land in XDR)
- **[[Microsoft Entra ID Protection]]** — cloud identity risk (risky user / risky sign-in signals)
- **[[Microsoft Purview Data Loss Prevention]]** — DLP alerts from Exchange/SharePoint/Teams/endpoints
- **[[Microsoft Purview Insider Risk Management]]** — insider-risk signals
- **App Governance** — OAuth / third-party SaaS app risk (also part of Defender for Cloud Apps)

XDR only correlates what the customer is licensed for. A customer on M365 E3 with no Defender add-ons sees a nearly-empty portal; a customer on M365 E5 + Defender for Cloud sees the full picture.

### Core capabilities

- **Combined incidents queue** — one pane for all cross-product incidents, grouped by attack narrative rather than by product source
- **Automatic attack disruption** — when one product detects a threat, XDR orchestrates a response across others: endpoint blocks a file → XDR instructs MDO to scan and remove that file from mailboxes tenant-wide; identity product detects a compromised account → XDR forces sign-out + requires password change + blocks token use
- **Self-healing** — AI-powered automatic remediation for devices (isolate, scan, reimage flows), user identities (revoke sessions, reset passwords), and mailboxes (remove malicious messages, disable forwarding rules)
- **Advanced hunting with KQL** — query-based access to 30 days of historic raw signals across endpoint, email, identity, and app data; custom detection rules can be built from hunting queries and promoted to analytics
- **Cross-product single pane of glass** — the Defender portal at `security.microsoft.com`; one navigation, one search, one incident queue
- **MITRE ATT&CK framework coverage** — alerts and incidents are mapped to ATT&CK tactics and techniques
- **[[Microsoft Security Copilot]] embedded experiences** — incident summarization, KQL query generation, script analysis, guided response (optional paid add-on, consumption-priced)

### Unified SecOps (Defender XDR + Sentinel)

**As of July 1, 2025, new Sentinel workspaces auto-onboard to the Defender portal.** Existing Sentinel customers can connect workspaces manually (Settings → Microsoft Sentinel → Connect a workspace). Once connected:

- **One primary Sentinel workspace per Entra tenant** connects to the Defender portal; additional workspaces can attach as secondary
- **Incidents and Advanced Hunting unify** — XDR incidents + Sentinel incidents in one queue; advanced hunting queries run across Defender data (30-day retention) and Sentinel data (configurable retention, up to years)
- **Sentinel capabilities land inside Defender portal**: workbooks, hunts, notebooks, threat intelligence, content hub, analytics rules, automation rules, watchlists, data connectors
- **The Azure portal Sentinel experience still exists** — customers can use either or both during transition. Long-term direction is Defender portal as primary.
- **Licensing:** Sentinel is available in the Defender portal **with or without** Defender XDR or an E5 license — the portal unification is not E5-gated.

This is the biggest in-flight change in the Microsoft security stack. Customers still thinking of XDR and Sentinel as separate products are behind; the operational reality is one unified portal.

## Cost model

- **No standalone "Defender XDR" SKU.** XDR activates automatically when a customer licenses any of the underlying Defender products. Scope and depth of correlation tracks which products are licensed.
- **Typical licensing paths to "full XDR"** (all cross-product correlation lit up on M365 side):
  - **[[Microsoft 365 E5]]** — includes MDE P2, MDO P2, MDI, MDCA, MDVM, Entra ID Protection P2, Purview DLP, Purview IRM (E5 Compliance components). Most comprehensive single-SKU path.
  - **[[Microsoft 365 E3]] + [[Microsoft Defender Suite]] add-on** — Entra ID P2, MDE P2, MDI, MDCA. Covers the endpoint + identity + CASB Defender family; does not include the compliance-side products (Purview DLP/IRM need E5 Compliance separately).
  - **[[Microsoft 365 E3]] + [[Microsoft Defender Suite]] + [[Microsoft Purview Suite]]** — roughly equivalent to E5 via add-ons; price check against E5 direct.
  - **[[Microsoft 365 Business Premium]]** — Defender for Business + MDO P1 + Entra ID P1; XDR correlation is real but scope-limited compared to E5.
- **Azure-side Defender coverage** ([[Microsoft Defender for Cloud]] and its sub-plans including Defender for AI) is licensed separately on Azure consumption meters — not bundled in any M365 SKU.
- **[[Microsoft Security Copilot]] is a separate consumption-priced product** — XDR portal has Security Copilot embedded experiences but the feature activates only if the customer has purchased Security Copilot capacity.
- **Sentinel remains consumption-priced** on its Log Analytics workspace ingestion — portal unification did not change Sentinel billing.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Defender XDR** (this note) | The SOC portal that correlates Microsoft security product alerts into incidents | Individual Defender products (MDE, MDO, etc.) | Each Defender product is a *source*; Defender XDR is the *destination*. XDR without any Defender products underneath is an empty portal; a Defender product without XDR still works but loses cross-product correlation. |
| **[[Microsoft Sentinel]]** | Cloud SIEM/SOAR for multi-source telemetry | Defender XDR | Sentinel ingests from Microsoft + third-party sources, holds long-term log retention, runs custom analytics/hunting at scale. XDR is narrower — Microsoft-security-product correlation + automated response. **Since July 2025 they share the Defender portal**, but underneath they're still distinct products with distinct billing. Rule: *"if the question is 'correlate across Microsoft security products' → XDR. If it's 'ingest from 60 sources including firewalls, AWS, on-prem SIEM' → Sentinel."* Most mature SOCs run both. |
| **[[Microsoft Security Copilot]]** | AI-powered SOC assistant | Defender XDR | Security Copilot is embedded *inside* XDR (and other security portals) as an assistant layer — incident summaries, KQL generation, script analysis. It's not the portal itself; it's a paid add-on consumption service layered over the portal. Using XDR without Security Copilot works; Security Copilot without XDR isn't a typical deployment. |
| **Splunk Enterprise Security / IBM QRadar / LogRhythm** | Classical SIEMs | XDR | Those are full SIEMs — the **Sentinel** counterpart, not the XDR counterpart. Customers with existing Splunk / QRadar often keep them as SIEM and run Defender XDR as the Microsoft-side XDR, with one-way forwarding into the SIEM. |
| **Palo Alto Cortex XDR / CrowdStrike Falcon Insight XDR / Trellix XDR** | Competing XDR platforms | Defender XDR | Same product category, different vendors. Defender XDR wins on Microsoft-product correlation depth (it has native access to Exchange, Teams, SharePoint, Entra, AOAI, Foundry signals no third-party XDR can match). Loses to Cortex XDR / Falcon Insight when the customer is already a Palo Alto or CrowdStrike shop for endpoint and wants a unified XDR from the same vendor. |
| **Microsoft 365 Defender / MTP** | Old names | Defender XDR | Rebranded. Same product. Older docs, some older Microsoft Learn URLs, and partner materials may still use these names. |
| **[[Microsoft Defender for Cloud]]** | Azure CNAPP | Defender XDR | MDC is a *source* that feeds XDR. MDC has its own Azure portal admin surface (enabling plans, viewing posture); XDR is where MDC's alerts get correlated with endpoint / email / identity signals. Do not tell customers "you don't need MDC if you have XDR" — they serve different purposes. |

**Rule of thumb:** if the question is "where does the SOC work from day-to-day on Microsoft-security-product incidents" → XDR. If it's "protect the specific workload" → the individual Defender product for that workload. If it's "long-retention multi-source analytics" → Sentinel (now inside the same portal).

## Where it surfaces

- **Microsoft Defender portal** (`security.microsoft.com`) — **the** surface for Defender XDR. Incidents, alerts, hunting, actions, settings, Sentinel (if connected). All SOC workflows happen here.
- **Microsoft Graph Security API** — programmatic access for integrations (SIEMs, SOAR, ITSM, custom dashboards)
- **Azure portal** — Sentinel legacy experience still works at `portal.azure.com` for workspaces not connected to the Defender portal, and for workspace-level admin (RBAC, ingestion, pricing tier)
- **Microsoft Defender mobile app** — triage-level incident visibility for analyst-on-call workflows
- **Third-party integrations** — ServiceNow, Splunk, Sentinel-to-external-SIEM forwarding, Teams / Slack incident webhooks via Graph

## Prerequisites

Defender XDR itself has no prerequisites beyond an Entra tenant; the value comes from the underlying Defender products the customer licenses. See Cost model above for typical licensing paths.

- Microsoft Entra tenant (the XDR portal is tenant-scoped)
- At least one underlying Defender product licensed (otherwise the portal is effectively empty)
- Security Administrator or Security Reader role in Entra for admin / analyst access
- For Sentinel-in-portal: Log Analytics workspace with Sentinel enabled; Owner or User Access Administrator at subscription level to onboard; Microsoft Sentinel Contributor on workspace

## Recommended companions

Not prerequisites, but XDR is substantially more useful paired with these:

- **[[Microsoft Sentinel]]** — closes the SIEM gap (third-party telemetry, long retention, custom analytics). Now inside the same portal — this is the current best-practice baseline
- **[[Microsoft Security Copilot]]** — AI assistant for incident triage, KQL generation, executive summaries. Consumption-priced
- **[[Microsoft Defender for Cloud]]** — extends XDR correlation to Azure workloads (VMs, containers, storage, databases, AI) and to AWS / GCP via multi-cloud connectors
- **[[Microsoft Purview]]** — DLP and Insider Risk Management signals into XDR incidents; matters most for insider-threat and compliance-adjacent investigations
- **[[Microsoft Intune]]** — device-compliance signals feed into XDR via endpoint integration; the Conditional-Access-with-device-compliance story closes the loop from XDR detection to access enforcement

## VAR positioning

- **The headline pitch: one SOC portal, one incident queue, one hunt surface across Microsoft's entire security stack.** Tenant-native is the lead differentiator — XDR is the only XDR that can correlate an endpoint alert with an Exchange email signal with an Entra risky-sign-in with a SharePoint DLP event with an AOAI prompt-injection detection, because those signals are all Microsoft-first-party. No third-party XDR has that depth. For a Microsoft-shop customer, XDR is the default SOC pane.
- **E5 carries XDR; everything else is upsell.** The cleanest enterprise quote is M365 E5 (gets most of the Defender family bundled) + Defender for Cloud (Azure workload coverage) + Sentinel (SIEM completion) + optional Security Copilot. For E3 customers the path is **E3 + E5 Security add-on** to light up the endpoint/identity/CASB side of XDR; **add E5 Compliance** to get DLP/IRM feeding in. Business Premium covers the SMB end.
- **The Sentinel unification is the biggest talk track for 2026.** If a customer still sees Sentinel and Defender XDR as separate portals, they're behind. Lead every SOC conversation with the unified portal story — **one pane, cross-product correlation, Sentinel long-retention hunting, Defender's 30-day fast-hunt layer, Security Copilot on top.** This is a meaningful operational simplification, and it's real today.
- **Positioning against Splunk / QRadar / LogRhythm:** don't sell against them; sell with them. Almost every large enterprise has a classical SIEM. The move is **Defender XDR as the Microsoft-side SOC pane, legacy SIEM for everything else, Sentinel as the bridge**. Forwarding XDR incidents into Splunk via connector is a common shape. Customers who fight their Splunk incumbency bleed political capital; customers who layer XDR beside it win.
- **Positioning against Cortex XDR / Falcon Insight:** the honest cut is **they win where the customer's endpoint is already Palo Alto or CrowdStrike**. Both vendors have real XDR platforms and correlate their own stack tightly. Defender XDR wins where the customer's endpoint is already MDE (or will be — Defender for Business SMB, M365 E5 enterprise) and where they want Microsoft-product correlation depth that only Microsoft can provide. Don't try to win an MDE displacement deal against an incumbent Falcon customer — lead with the Microsoft-side advantages that Falcon can't match (Entra, Exchange, SharePoint, Copilot/AOAI/Foundry threat-protection layer).
- **Attack disruption is the demo-able differentiator.** Most customers understand "one incident queue" abstractly; what closes deals is seeing the automated cross-product response in action — *user clicks a phishing link on their laptop → endpoint detects malware → XDR scans the whole tenant for that file in mailboxes, removes it, isolates the device, forces MFA re-auth, revokes tokens*. Run this in every major POV. Microsoft has specific attack-disruption scenarios (BEC, ransomware-in-progress, human-operated ransomware) documented as reference architectures — use them.
- **Security Copilot is a separate conversation, not a bundled assumption.** Customers who ask about Security Copilot at XDR-pitch time are ready for it; customers who don't, aren't. Don't bundle Security Copilot into the XDR / M365 E5 quote unprompted — consumption pricing can surprise. Show the embedded experiences in the demo; close Security Copilot separately if interest emerges.
- **Competitive landscape (beyond the XDR category vendors already noted):**
  - **[[Microsoft Sentinel]]** — not a competitor, companion. Sell together.
  - **Sumo Logic / Chronicle (Google) / Elastic Security** — more niche SIEM/XDR players; rare head-to-head with Defender XDR
  - **Arctic Wolf / eSentire / Expel** — managed SOC providers rather than XDR platforms; these are MSSP plays that often **run on top of Defender XDR** for Microsoft-shop customers. Not direct competitors — partner opportunities for MSSP-adjacent VAR motion.
- **Overall positioning note:** Defender XDR is the one Defender-family product with the broadest deal-surface — it touches every security conversation regardless of which specific Defender products are in scope. Any Microsoft-shop security conversation should start with "what does the customer's SOC pane look like today?" and pivot to XDR from whatever the answer is.

## Related

- [[Microsoft Defender for Endpoint]] — endpoint signals into XDR
- [[Microsoft Defender for Office 365]] — email signals into XDR
- [[Microsoft Defender for Identity]] — on-prem AD signals into XDR
- [[Microsoft Defender for Cloud Apps]] — CASB + SaaS signals into XDR
- [[Microsoft Defender Vulnerability Management]] — vulnerability context into XDR
- [[Microsoft Defender for Cloud]] — Azure/AWS/GCP workload signals into XDR
- [[Microsoft Defender for AI]] — gen AI threat signals into XDR (subset of Defender for Cloud)
- [[Microsoft Entra ID Protection]] — cloud identity risk signals into XDR
- [[Microsoft Purview Data Loss Prevention]] — DLP events into XDR
- [[Microsoft Purview Insider Risk Management]] — insider-risk signals into XDR
- [[Microsoft Sentinel]] — unified in the Defender portal since July 2025
- [[Microsoft Security Copilot]] — embedded AI assistant for SOC workflows

## External links

- [Defender XDR overview (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-xdr/microsoft-365-defender)
- [Connect Microsoft Sentinel to the Defender portal (Microsoft Learn)](https://learn.microsoft.com/en-us/unified-secops/microsoft-sentinel-onboard)
- [Microsoft Defender portal](https://security.microsoft.com/)
- [Defender XDR licensing requirements (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-xdr/prerequisites)
