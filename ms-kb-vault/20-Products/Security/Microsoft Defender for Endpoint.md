---
type: product
suite: Security
category: threat-protection
status: ga
pillars: [Security]
deployment-model: [cloud]
in-skus: [Defender-Business-Servers, Defender-Servers-Plan-1, Defender-Servers-Plan-2, Defender-Suite, M365-A3, M365-A5, M365-Business-Premium, M365-E3, M365-F3, Teams-Rooms-Pro, Windows-11-Enterprise-E5]
aliases: [MDE, Defender for Endpoint, MDATP, Microsoft Defender ATP]
part-of:
  - "[[Microsoft Security]]"
  - "[[Microsoft Defender XDR]]"
related:
  - "[[Microsoft Defender for Business]]"
  - "[[Microsoft Defender XDR]]"
  - "[[Microsoft Defender Vulnerability Management]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Microsoft Intune]]"
  - "[[Microsoft Defender Experts]]"
  - "[[Microsoft Defender for Office 365]]"
prerequisites:
  - "[[Microsoft Entra ID]]"
tags: [product, security, endpoint, edr, defender]
url: https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-endpoint
---

# Microsoft Defender for Endpoint

> **Enterprise endpoint security platform — NGAV, EDR, ASR, and threat & vulnerability management across Windows, macOS, Linux, iOS, and Android.** Microsoft's current licensing docs frame endpoint protection as **three peer plans** — [[Microsoft Defender for Business]] (SMB, ≤300 users), **MDE Plan 1** (enterprise NGAV + ASR, no EDR), and **MDE Plan 2** (full EDR + automated investigation + advanced hunting + Endpoint Attack Notifications). All three feed [[Microsoft Defender XDR]] for cross-product correlation. Formerly **Microsoft Defender ATP (MDATP)** — older docs still use that name. **Unified Role-Based Access Control (URBAC)** is the default for new customers as of February 16, 2025; existing customers keep legacy RBAC.

## What it is

Defender for Endpoint is the endpoint layer of the Microsoft security stack — the piece that runs on laptops, servers, phones, and tablets to prevent, detect, investigate, and respond to threats at the device level. Signals from every enrolled device stream into the Microsoft Defender portal where [[Microsoft Defender XDR]] correlates them with email, identity, SaaS app, and cloud-workload signals for cross-product incident narratives.

**The three-plan framing (per Microsoft Learn, updated November 2025).** Microsoft's current endpoint licensing page positions the endpoint family as three peer offerings:

- **[[Microsoft Defender for Business]]** — SMB-targeted, ≤300 users, hard cap. Same detection engine as MDE, simpler admin surface, bundled in [[Microsoft 365 Business Premium]]. Separate SKU. See its own note for depth.
- **MDE Plan 1** — enterprise-grade NGAV + ASR + manual response actions + centralized management. No EDR, no advanced hunting. Designed for customers who need endpoint *protection* without a full SOC workflow. Bundled in [[Microsoft 365 E3]]. (Office 365 E5 does **not** include MDE — O365 SKUs are Office-surfaces-only and stop at MDO P2 for security; endpoint protection requires an M365 SKU or the E5 Security add-on.)
- **MDE Plan 2** — the full SOC product. Everything in P1 plus EDR, Automated Investigation and Response (AIR), advanced hunting with KQL, Threat & Vulnerability Management (TVM) baseline, Deep Analysis / sandbox detonation, and access to **Endpoint Attack Notifications** (proactive hunting by Microsoft analysts — the former "Defender Experts for Hunting" entitlement). Bundled in [[Microsoft 365 E5]] and [[Microsoft Defender Suite]].

Historically the framing was "MDE P1/P2 with MDB as a sibling SMB product"; Microsoft's own licensing pages as of late 2025 now treat MDB as a peer tier, not a sibling. Adjust pitch accordingly.

### Platform coverage

Windows 10/11, Windows Server (2012 R2 and later), macOS, Linux, iOS, Android. Capability parity varies by platform — Windows is the depth platform; Linux and macOS cover the core EDR + NGAV loop; iOS and Android are web-protection-focused. Full capability matrix is the [supported capabilities by platform](https://learn.microsoft.com/en-us/defender-endpoint/supported-capabilities-by-platform) page on Microsoft Learn.

### What MDE Plan 1 includes

- **Next-generation antivirus** — Microsoft Defender Antivirus with cloud-delivered protection, ML-based blocking, behavior-based/heuristic/real-time protection
- **Attack surface reduction (ASR)** — ASR rules, controlled folder access (ransomware mitigation), device control (USB/removable media), web protection (URL filtering + category-based web content filtering), network protection, network firewall, application control
- **Manual response actions** — isolate device, run antivirus scan, block/allow file indicators
- **Centralized management** — Microsoft Defender portal + Intune integration
- **RBAC/URBAC** — Unified RBAC is mandatory for new tenants since Feb 16 2025

### What MDE Plan 2 adds on top of P1

- **Endpoint detection and response (EDR)** — full device timeline, alerts, investigations, and response across endpoint telemetry
- **Automated Investigation and Response (AIR)** — playbook-driven auto-remediation
- **Advanced hunting** — KQL-based query surface over 30 days of endpoint telemetry (unified with other Defender XDR data sources inside the portal)
- **Threat & Vulnerability Management baseline** — integrated [[Microsoft Defender Vulnerability Management]] core capabilities (inventory, CVE exposure, Secure Score for Devices). Full DVM add-on unlocks advanced posture, baselines, browser extensions, firmware.
- **Deep Analysis / sandbox detonation** — detonate suspicious files in isolated sandbox, get detailed behavior report
- **Endpoint Attack Notifications** — human-led proactive hunting from Microsoft analysts (built-in; the [[Microsoft Defender Experts]] for Hunting capability, included in MDE P2)
- **Threat analytics** — Microsoft-curated threat-actor and campaign intelligence landing in-product
- **Full Defender XDR correlation** — P1 signals feed XDR minimally; P2 lights up the full cross-product incident experience

## Cost model

- **Per-user seat licensing.** No consumption pricing. Licenses cover the user and their associated devices (up to 5 devices per user for most SKUs).
- **Plan-level list pricing (standalone):**
  - **MDE Plan 1:** $3 /user/month
  - **MDE Plan 2:** $5.20 /user/month
  - **[[Microsoft Defender for Business]]:** $3 /user/month (separate SKU; ≤300 users)
- **Typical bundled paths (don't double-quote):**
  - **[[Microsoft 365 E3]]** includes **MDE P1**
  - **[[Microsoft 365 E5]] / [[Microsoft 365 E7]]** include **MDE P2**
  - **[[Microsoft Defender Suite]]** add-on includes **MDE P2** (layered on E3)
  - **[[Microsoft 365 Business Premium]]** includes **[[Microsoft Defender for Business]]** (not MDE)
  - **[[Office 365 E5]]** does **not** include MDE — O365 E5's security ceiling is MDO P2; customers need M365 E3+ or the E5 Security add-on to get endpoint protection
- **Server coverage is a separate line item.** For Windows/Linux servers, the path is either **[[Microsoft Defender for Business Servers]]** (SMB, $3/server/month, paired with [[Microsoft Defender for Business]]), or **Defender for Servers P1/P2** plans inside **[[Microsoft Defender for Cloud]]** (enterprise, Azure-meter-priced, protects Azure + AWS + GCP + on-prem VMs via Arc). User-seat MDE licenses do not cover servers.
- **No separate per-plan license notes in this vault.** MDE P1 and P2 are treated as product tiers rather than distinct license SKUs, because they aren't separately quoted on most purchase orders — they ride inside the M365 bundles. By contrast, [[Microsoft Defender for Office 365 Plan 1]] and [[Microsoft Defender for Office 365 Plan 2]] *do* have separate license notes because MDO is frequently quoted standalone as an email-security upgrade.
- **Per-plan feature comparison:** [MDE plan comparison (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-endpoint/defender-endpoint-plan-1) — doc lives under the P1 overview page; the older `/defender-endpoint-plan-1-2` URL has 404'd since Microsoft restructured the docs.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Defender for Endpoint** (this note) | Enterprise endpoint NGAV + EDR | [[Microsoft Defender for Business]] | MDE is the enterprise endpoint product (no user cap, P1/P2 plan split). MDB is SMB-only (≤300 users, simpler admin, bundled in Business Premium). Same detection engine underneath; different licensing and admin experience. |
| **MDE Plan 1** | NGAV + ASR + manual response, no EDR | MDB | Very close in capability scope at the protection layer; differences are *no 300-user cap*, *ships inside E3*, and slightly different feature packaging. **Don't quote both** — pick one based on the customer's broader SKU path. |
| **MDE Plan 2** | Full EDR + AIR + hunting + Endpoint Attack Notifications | MDE Plan 1 | P2 is the SOC tier. The split is roughly *"is this customer going to run incident investigations"* — if yes, P2; if no (protection-only motion), P1 is sufficient. |
| **[[Microsoft Defender Antivirus]]** (Windows built-in) | The NGAV engine shipped in Windows | MDE P1 | Built-in Defender Antivirus is the detection engine MDE uses. MDE adds cloud management, cross-device reporting, ASR rules with centralized policy, EDR (P2), and XDR integration. Standalone Defender AV with no MDE license is free with Windows but has no cloud console. |
| **Defender for Servers** (plan inside [[Microsoft Defender for Cloud]]) | VM threat protection for Azure/AWS/GCP/hybrid workloads | MDE for servers | Defender for Servers **uses MDE under the hood** for Windows/Linux VMs and adds Azure-native features (just-in-time network access, file integrity monitoring, vulnerability assessment). Customers sometimes double-license — only Defender for Servers is needed for VM protection, and it bills on the Azure consumption meter rather than per-user seats. |
| **[[Microsoft Defender Vulnerability Management]]** (standalone add-on) | Advanced vulnerability + posture management | MDE P2's built-in TVM | MDE P2 includes **baseline** TVM — inventory, CVE exposure, Secure Score for Devices. The **standalone DVM add-on** ($3/user/month) adds advanced posture (security baselines assessment, browser extension inventory, certificate inventory, firmware + hardware, network share analysis). Sell DVM on top of MDE P2 when the customer's vulnerability program needs exceed baseline scope. |
| **[[Microsoft Defender XDR]]** | SOC portal — cross-product correlation | MDE | MDE is a *source* feeding XDR; XDR is the *destination*. MDE without XDR still works (MDE-only customers see endpoint alerts in the Defender portal, just without cross-product correlation). XDR without any Defender product is an empty portal. |
| **[[Microsoft Intune]]** | Device management (MDM/MAM) | MDE | Intune manages devices (enrollment, configuration, app deployment, compliance policy). MDE secures devices (detects threats, runs EDR, responds to incidents). **Tight integration**: Intune signals feed into MDE's device compliance context; MDE alerts can trigger Intune-managed Conditional Access. Most M365 E5 customers run both. |
| **CrowdStrike Falcon / SentinelOne Singularity / Cortex XDR (endpoint)** | Competing enterprise EDR platforms | MDE | See VAR positioning — these are the most common competitive displacements. |

**Rule of thumb:** if the customer is Microsoft-shop and sizing into E3 or E5, MDE is the default — it rides in the bundle and integrates tenant-natively. If the customer has ≤300 users, they should be on [[Microsoft Defender for Business]] inside Business Premium, not MDE. If they're already CrowdStrike or SentinelOne for endpoint, displacing is a multi-quarter campaign — lead with XDR correlation (where MDE wins) rather than agent-on-agent capability comparison.

## Where it surfaces

- **Microsoft Defender portal** (`security.microsoft.com`) — primary admin surface for alerts, incidents, device inventory, hunting, response actions. *GA.*
- **[[Microsoft Intune]] admin center** — policy authoring for ASR, device compliance policies that reference MDE risk signals, onboarding/offboarding. *GA.*
- **Microsoft Defender XDR** — endpoint alerts correlate into cross-product XDR incidents. *GA.*
- **[[Microsoft Sentinel]]** — endpoint events available via the Microsoft Defender XDR connector (unified in the Defender portal since July 2025). *GA.*
- **[[Microsoft Security Copilot]]** — embedded experiences for incident summarization, KQL query generation, script analysis. *GA; consumption-priced add-on.*
- **Graph Security API / Defender XDR APIs** — programmatic access for SIEM/SOAR integrations, custom automation. *GA.*
- **End-user surface** — Windows Security app on endpoints (same UX as consumer Defender AV).

## Prerequisites

- [[Microsoft Entra ID]] tenant
- At least one MDE Plan 1 or MDE Plan 2 license per protected user (or Microsoft Defender for Business for SMB tenants, ≤300 users)
- Windows 10/11, Windows Server 2012 R2+, macOS 11+, or supported Linux distribution (RHEL, Ubuntu, SUSE, Oracle Linux, Debian) on the endpoint
- For mobile: iOS 14+ or Android 8+
- Server coverage beyond SMB scope is delivered via Defender for Cloud's Defender for Servers plans, not via MDE seat licenses — see Cost model for the routing

## Recommended companions

Not prerequisites, but MDE lands better with these:

- **[[Microsoft Defender XDR]]** — cross-product SOC pane (mandatory for real value at P2 tier — otherwise you're paying for hunting capabilities that deliver half their worth without email + identity + cloud-app context)
- **[[Microsoft Intune]]** — management + Conditional-Access-with-device-compliance loop
- **[[Microsoft Defender for Identity]]** — identity-plane detection feeding XDR correlation
- **[[Microsoft Defender for Office 365]]** — email-plane detection feeding XDR correlation (the "phishing link clicked → endpoint blocks file → XDR purges from all mailboxes" attack-disruption demo requires both)
- **[[Microsoft Defender Vulnerability Management]]** — the standalone add-on, for customers whose vulnerability program needs exceed MDE P2's baseline TVM
- **[[Microsoft Sentinel]]** — long-retention hunting and third-party SIEM integration; unified in the Defender portal since July 2025
- **[[Microsoft Security Copilot]]** — SOC productivity for analyst triage (consumption-priced; optional)
- **[[Microsoft Defender Experts]]** — managed XDR service if the customer has MDE P2 but no in-house SOC

## VAR positioning

- **The headline pitch: MDE is the default enterprise endpoint for any Microsoft-shop customer on E3 or E5.** It ships inside the bundle the customer is already buying, integrates tenant-natively with Intune (MDM), Entra (identity), and the rest of the Defender stack (email/identity/cloud-apps/cloud), and has the broadest platform coverage in the Defender family. The pitch is almost never "MDE standalone" — it's "your E5 license already includes MDE P2; let's light it up" or "stepping E3 up to E5 Security gets you MDE P2 plus the rest of the Defender XDR stack for ~$12/user/month."
- **P1 vs P2 is a SOC-maturity question, not a capability-shopping question.** Customers without incident-investigation workflows — no SOC, no MSSP, no analyst on staff — buy P1 and accept NGAV + ASR as the coverage. Customers with any investigation motion need P2 for EDR + AIR + hunting. If the customer is considering Sentinel, Security Copilot, or an MSSP, they need P2.
- **The three-peer-plan shift (Microsoft's 2025 reframe) matters at SMB-to-enterprise boundary.** Historically the pitch at the 300-user ceiling was "MDB → MDE P1/P2" as a migration. Microsoft now positions MDB + MDE P1 + MDE P2 as three peer tiers; the migration conversation is less "graduate to the grown-up product" and more "choose the tier that fits your size and SOC capability today." **Practical effect:** at 250+ users, proactively model the step-up from Business Premium to E3 + E5 Security (or direct to E5) — don't wait for the 300-user cap to force a renewal crisis.
- **Don't let customers double-license the endpoint layer.** Common misquotes:
  - Customer has E5 (includes MDE P2) and someone quotes them DVM thinking it's part of the stack — DVM is a *separate* add-on, $3/user/month on top. Only sell if the vulnerability program needs advanced posture depth.
  - Customer has MDC Defender for Servers enabled and someone also quotes MDE P2 for the server workloads — Defender for Servers already uses MDE under the hood. Double-license.
  - Customer has Business Premium (includes MDB) and someone quotes MDE P1 for the same endpoints — MDB already covers endpoints. Pick one.
- **Competitive landscape — endpoint is the single most contested Defender-family category:**
  - **CrowdStrike Falcon** — the market share leader, strong brand, dedicated security-team preference. Falcon wins in accounts with dedicated cloud-security teams, in regulated industries where CrowdStrike's incident-response pedigree matters, and where the customer has already standardized Falcon before the Microsoft security conversation starts. Falcon also has deeper MDR (Falcon Complete) packaging. **Hardest head-to-head competitor.**
  - **SentinelOne Singularity** — strong agent technology reputation, good Linux coverage, appealing to customers who want AI/autonomous-response marketing. Wins in Linux-heavy accounts and where customer has committed to a non-Microsoft EDR.
  - **Palo Alto Cortex XDR** — endpoint + XDR bundled, wins in Palo Alto-shop accounts where endpoint follows firewall/SASE buying patterns.
  - **Trellix (formerly McAfee Enterprise + FireEye)** — incumbent in many regulated enterprises; rarely wins new deals but blocks displacement through multi-year contracts.
  - **Sophos Intercept X** — strong mid-market presence, MDR packaging via Sophos MTR. Wins where customer wants bundled managed service.
  - **Cybereason** — niche player, technical depth in behavioral detection.
- **Positioning vs those competitors:** Microsoft's differentiator is **tenant-native integration** — MDE signals flow into the same Defender portal as Exchange (MDO), Entra (MDI), SaaS (MDCA), and Azure workloads (MDC) without connectors or ETL. No third-party EDR can match that depth. The attack-disruption demo (endpoint detects malware → XDR tenant-wide purges the file from mailboxes → forces MFA re-auth → revokes tokens → isolates device) is the closer demo. **Where Microsoft loses:** dedicated cloud-security teams who evaluated EDRs on their technical merits and picked Falcon or SentinelOne; accounts with hard "vendor diversification" mandates; Linux-heavy accounts where SentinelOne's Linux depth shows through. **Honest framing:** don't try to displace a Falcon-Complete-managed incumbent with tech specs — lead with XDR correlation, Intune-with-device-compliance loops, and bundle economics.
- **The MSSP motion.** For customers who want endpoint security but lack SOC capability, the play is **MDE P2 + [[Microsoft Defender Experts]] for XDR** — Microsoft's managed XDR service. Alternative: third-party MSSP running on top of Defender XDR (many MSSPs now offer this as their Microsoft-shop motion). Don't sell MDE P2 to a customer with no SOC and no MSSP plan; the EDR capabilities will go unused and they'll churn at renewal.
- **Attack Simulation Training is on MDO P2, not MDE.** Customers sometimes ask about MDE simulations — those are phishing simulations, a [[Microsoft Defender for Office 365 Plan 2]] feature. Redirect cleanly.

## Related

- [[Microsoft Defender for Business]] — SMB-peer plan (≤300 users)
- [[Microsoft Defender XDR]] — SOC portal destination for MDE signals
- [[Microsoft Defender Vulnerability Management]] — advanced posture add-on (baseline TVM is in MDE P2)
- [[Microsoft Defender for Cloud]] — Defender for Servers uses MDE on Azure/AWS/GCP VMs
- [[Microsoft Intune]] — device management + compliance loop
- [[Microsoft Defender Experts]] — managed XDR service for MDE P2 customers without SOC capability
- [[Microsoft Defender for Office 365]] — email-plane peer in the XDR correlation

## External links

- [Defender for Endpoint overview (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-endpoint)
- [MDE Plan 1 overview (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-endpoint/defender-endpoint-plan-1)
- [Supported capabilities by platform (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-endpoint/supported-capabilities-by-platform)
- [Microsoft 365 security & compliance licensing guidance](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-365-security-compliance-licensing-guidance)
- [Unified RBAC for Microsoft Defender (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-xdr/manage-rbac)
