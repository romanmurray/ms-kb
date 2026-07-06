---
type: product
suite: Security
category: threat-protection
status: ga
pillars: [Security]
deployment-model: [hybrid]
in-skus: [Defender-Suite, EMS-E5]
aliases: [MDI, Defender for Identity, Azure ATP, Azure Advanced Threat Protection, AATP]
part-of:
  - "[[Microsoft Security]]"
  - "[[Microsoft Defender XDR]]"
related:
  - "[[Microsoft Entra ID Protection]]"
  - "[[Microsoft Defender XDR]]"
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Defender for Endpoint]]"
  - "[[Microsoft Defender Experts]]"
  - "[[Active Directory]]"
prerequisites:
  - "[[Microsoft Entra ID]]"
tags: [product, security, identity, itdr, defender]
url: https://learn.microsoft.com/en-us/defender-for-identity/what-is
---

# Microsoft Defender for Identity

> **Identity Threat Detection and Response (ITDR) across on-premises Active Directory, Microsoft Entra ID, and external IAM systems.** Detects lateral movement, credential compromise, reconnaissance, privilege escalation, and domain-dominance attacks using behavioral analytics over authentication signals. **2026 scope expansion:** MDI now monitors Entra ID and external IAM (Okta) in addition to on-prem AD via lightweight sensors + API connectors — the "on-prem-only" framing is outdated. Signals flow into [[Microsoft Defender XDR]] as identity context on cross-product incidents. Formerly **Azure Advanced Threat Protection (Azure ATP / AATP)**; older docs still use those names.

## What it is

MDI is the identity-plane threat detection layer of the Microsoft security stack. Where [[Microsoft Entra ID Protection]] covers **cloud identity risk** (risky sign-ins, risky users in Entra), MDI covers **identity attack behavior** across the full authentication lifecycle — lateral movement, credential abuse, service-account anomalies, privilege escalation, reconnaissance. The two are complementary: Entra ID Protection flags the user's Entra-side risk score; MDI detects the attack pattern that would compromise that user's identity in the first place.

### The scope expansion that matters (per 2026-02 docs)

For years MDI was framed as **"Azure ATP for on-prem Active Directory"** — a sensor on domain controllers monitoring NTLM/Kerberos authentication for known AD attacks (DCSync, Golden Ticket, Pass-the-Hash, Kerberoasting). The current-state product is broader:

- **On-premises Active Directory** — sensor-based monitoring of DCs, AD FS, and AD CS (certificate services)
- **[[Microsoft Entra ID]]** — API-connector-based monitoring of cloud identity signals
- **External IAM (Okta)** — API-connector-based monitoring of third-party identity systems
- **Non-human identities** — service accounts, synchronization accounts, application identities (increasingly the target of modern attacks)

This is a meaningful repositioning. Customers who bought MDI years ago for "AD detection" should hear that the product now covers their full hybrid identity estate, not just the on-prem half.

### What MDI detects

Organized by attack stage:

| Stage | Detections |
|---|---|
| **Reconnaissance** | User/group enumeration, resource enumeration, IP address scanning, suspicious discovery activity |
| **Compromised credentials** | Brute force, repeated failed authentications, suspicious group membership changes, password spray |
| **Lateral movement** | Pass-the-Hash, Pass-the-Ticket, Overpass-the-Hash, credential theft patterns |
| **Domain dominance** | DCSync, DCShadow, Golden Ticket, malicious domain controller replication, remote code execution on DCs, Skeleton Key |
| **Service account abuse** | Anomalous service account behavior, credential abuse by sync accounts, app identity anomalies |

### Identity security posture (feeds Microsoft Secure Score)

MDI includes posture assessments for common identity weaknesses — weak authentication protocols enabled, Kerberos delegation misconfigurations, dormant admin accounts, excessive lateral-movement paths, unprotected privileged accounts. These land in Microsoft Secure Score as actionable recommendations. Posture is the **preventive** half of MDI; detection is the reactive half.

### Architecture

- **On-prem AD sensors** — lightweight agent on domain controllers, AD FS servers, and AD CS certificate authority servers. Parses relevant network traffic and Windows events locally; sends only signals (not bulk telemetry) to the MDI cloud service.
- **API connectors** — for Entra ID and Okta, MDI pulls identity signals via API rather than sensors.
- **Cloud analytics** — behavioral profiling builds a baseline per-user/per-device/per-account; detections trigger on deviation.
- **Defender portal integration** — alerts surface in the Microsoft Defender portal (`security.microsoft.com`); incidents correlate with MDE/MDO/MDCA alerts in XDR.

## Cost model

- **Per-user seat licensing.** Covers sensors on DCs, AD FS, AD CS servers — licensing is by the user count, not server count.
- **Standalone pricing:** ~$5.50 /user/month (verify current partner catalog).
- **Bundled in:**
  - **[[Microsoft 365 E5]] / [[Microsoft 365 E7]]** — full MDI entitlement
  - **[[Microsoft Defender Suite]]** add-on (layered on E3)
  - **[[Enterprise Mobility + Security E5]]** — full MDI entitlement
- **Not bundled in:** E3, Business Premium, any Office 365 SKU, or EMS E3. Customers on those SKUs must buy MDI standalone or step up.
- **Sensor deployment is free** — no per-server license.
- **Okta / Entra ID API connectors** — included in the MDI entitlement; no separate add-on.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Defender for Identity** (this note) | ITDR for AD + Entra + external IAM — behavioral attack detection | [[Microsoft Entra ID Protection]] | **The most common Microsoft identity-security confusion.** MDI detects **attack behavior** (Kerberoasting, lateral movement, DCSync). Entra ID Protection scores **user risk** (impossible travel, leaked credentials, anomalous sign-in). Different signal types, different response mechanisms. Both are needed for full identity coverage; buying one is not a substitute for the other. |
| **[[Microsoft Entra ID Protection]]** | Risk-based Conditional Access signals (risky user, risky sign-in) | MDI | See above row. EIDP flags *"this sign-in looks suspicious, enforce MFA or block"*; MDI flags *"this attacker is moving laterally in AD right now"*. Separate products, separate licenses (EIDP ships in Entra ID P2 / E5; MDI ships in M365 E5 / E5 Security / EMS E5). |
| **[[Microsoft Defender XDR]]** | SOC portal for cross-product correlation | MDI | MDI is a *source*; XDR is the *destination*. Identity alerts from MDI correlate with endpoint/email/cloud-app alerts in XDR incidents. MDI without XDR works (alerts in Defender portal, no cross-product correlation). |
| **Native Active Directory logs + SIEM** | DIY AD monitoring via event log collection + custom rules | MDI | Possible to cobble together some of MDI's detection via event log forwarding + Sentinel analytics, but requires building + maintaining the detection rules for DCSync/Golden Ticket/etc. manually. MDI ships the detection content as a service. The build-vs-buy break-even strongly favors MDI for any enterprise with ≥1 Windows domain. |
| **CrowdStrike Falcon Identity Protection** | Competing ITDR | MDI | CrowdStrike acquired Preempt Security (2020) to build this. Wins in Falcon-shop accounts where endpoint is already CrowdStrike and identity follows the same vendor. Loses on Microsoft-tenant integration depth (no direct feed into Microsoft's Conditional Access, for instance). |
| **Semperis Directory Services Protector (DSP)** | AD-specific monitoring + recovery | MDI | Semperis is deeper on **AD configuration monitoring + disaster recovery** (roll-back of malicious directory changes). Not a behavioral-detection product primarily — complementary rather than competitive for most customers. |
| **Silverfort** | MFA overlay for legacy systems + ITDR | MDI | Silverfort adds MFA to systems that can't natively support it (service accounts, legacy apps), with ITDR as secondary capability. Different primary use case from MDI. |
| **Quest Change Auditor** | AD change auditing | MDI | Compliance/audit product — tracks "who changed what" in AD. Not a threat-detection product. Sold in audit-heavy organizations (financial services, regulated industries). Complementary to MDI, not replacing. |
| **Azure ATP / Azure Advanced Threat Protection** | Old names | MDI | Rebranded. Same product. Docs prior to ~2020 use "Azure ATP" extensively; some partner materials still do. |

**Rule of thumb:** if the customer has Active Directory, they need MDI. If they've been told "we're cloud-only, AD doesn't matter" — ask whether they have Entra Connect syncing any on-prem identity (most do); MDI still applies. The behavioral-detection signals simply can't be reproduced with DIY SIEM analytics in a reasonable engineering budget.

## Where it surfaces

- **Microsoft Defender portal** (`security.microsoft.com`) — primary admin surface since the portal consolidation. Identity alerts, entities, hunting queries. *GA.*
- **[[Microsoft Defender XDR]]** — MDI alerts correlate into cross-product XDR incidents. *GA.*
- **[[Microsoft Sentinel]]** — MDI events via the Defender XDR connector; unified portal since July 2025. *GA.*
- **Microsoft Secure Score** — posture assessment recommendations for identity hygiene. *GA.*
- **[[Microsoft Security Copilot]]** — embedded experiences for identity incident triage. *GA; consumption-priced.*
- **Legacy MDI standalone portal** — retired; all admin surfaces now in the Defender portal.

## Prerequisites

- [[Microsoft Entra ID]] tenant
- MDI license per monitored user (via E5, E5 Security, EMS E5, or standalone)
- For on-prem AD coverage: sensor deployment on domain controllers (required), AD FS servers (optional but recommended for federated environments), AD CS servers (optional but strongly recommended — AD CS is a common attack target)
- For Entra ID / Okta coverage: tenant admin consent for the relevant API connector
- Network connectivity from sensors to the MDI cloud service (443/HTTPS outbound)

## Recommended companions

- **[[Microsoft Entra ID Protection]]** — the cloud-identity-risk half of identity coverage. Pair MDI (attack behavior) + EIDP (user risk score) for full identity-plane coverage. *GA.*
- **[[Microsoft Defender XDR]]** — cross-product SOC pane; identity alerts correlate with endpoint + email + cloud-app signals. *GA.*
- **[[Microsoft Defender for Endpoint]]** — endpoint signals correlate with identity signals (lateral movement detection gets sharper with endpoint context). *GA.*
- **[[Microsoft Entra ID]] P2** — Conditional Access that consumes EIDP risk scores; MDI detections don't directly drive CA, but the combined posture is how the full identity-security story is delivered. *GA.*
- **[[Microsoft Sentinel]]** — long-retention identity hunting (useful for post-breach investigation beyond Defender's 30-day window). *GA.*
- **[[Microsoft Defender Experts]]** — managed XDR if the customer has MDI but no SOC capability. *GA.*

## VAR positioning

- **The headline pitch: MDI is the identity layer of the Defender family, and most Microsoft customers haven't priced it deliberately.** It ships inside M365 E5 / E5 Security / EMS E5, which means many customers already own it but haven't deployed sensors. The VAR motion is often **activation + sensor deployment services** rather than net-new license sale. For E3 customers, MDI is a prominent component of the E3 → E5 Security step-up pitch (alongside MDE P2 and MDCA).
- **Lead with the 2026 scope expansion.** Customers who last evaluated MDI 2-3 years ago remember it as "Azure ATP for AD" — a narrow on-prem product. The current-state product covers **on-prem AD + Entra ID + Okta + service accounts + AD CS**. For any customer re-evaluating identity security in 2026, the scope change is the thing to lead with — it changes the buy-vs-build math against DIY SIEM analytics and against dedicated ITDR vendors.
- **Don't confuse MDI with Entra ID Protection.** This is the single most common mis-positioning in the identity space. If the customer asks about "risky sign-in detection" or "Conditional Access risk signals," they're asking about EIDP (Entra ID P2 / E5 component). If they ask about "detecting the attack that would compromise the credential," they're asking about MDI. Both are needed; customers who buy E5 get both automatically.
- **The posture half is underused.** Many MDI customers deploy sensors, get alerts, and stop there — never touch the posture assessments that feed Microsoft Secure Score. This is a real services engagement: work through MDI's security posture recommendations (weak authentication protocols, Kerberos delegation misconfigurations, dormant admins, unconstrained delegation) and remediate them systematically. The posture work often reveals identity-hygiene problems that have been latent for years.
- **Sensor deployment has real operational considerations.** MDI sensors on DCs are lightweight but not free — they parse network traffic and some event logs, costing a few % of DC CPU and memory. For customers with very small DCs, or high-volume authentication environments, deployment needs capacity planning. **Include a sensor-sizing assessment in every MDI activation engagement.**
- **AD CS sensor is the most important recent deployment target.** Attackers have increasingly targeted Active Directory Certificate Services (AD CS misconfigurations enable privileged lateral movement — see the "Certified Pre-Owned" research). MDI's AD CS sensor catches the attack patterns specific to that surface. If the customer has AD CS deployed, this sensor is mandatory regardless of their broader MDI maturity.
- **Competitive landscape:**
  - **CrowdStrike Falcon Identity Protection** — the leading third-party ITDR, built from the Preempt acquisition. Wins in **Falcon-shop accounts** where endpoint is already CrowdStrike. Loses on **Microsoft-tenant integration depth** (no native feed into Entra CA, no shared Defender XDR incident view).
  - **Semperis Directory Services Protector (DSP)** — deep AD monitoring + configuration rollback. Complementary rather than competitive for most customers; customers with dedicated AD administration teams often run Semperis + MDI together (Semperis for configuration hygiene + recovery, MDI for behavioral detection).
  - **Silverfort** — MFA overlay + ITDR. Competes where customer's primary need is MFA on legacy systems; loses where Microsoft tenant-native ITDR is the primary need.
  - **Quest Change Auditor** — AD audit/change tracking. Not a direct competitor — audit-focused product. Some customers conflate the categories.
  - **BloodHound Enterprise / SpecterOps** — attack path analysis product. Complementary to MDI (attack path mapping → MDI behavioral detection). Security teams increasingly run both.
  - **Tenable.ad** (formerly Alsid) — identity security posture platform. Narrower scope than MDI; rarely head-to-head.
- **Positioning vs those competitors:** Microsoft's differentiator is **tenant-native integration with the Conditional Access + XDR + Secure Score surfaces customers already run**. For Microsoft-shop customers, MDI is the default — purchasing a third-party ITDR means dual-console admin, separate alert queues, and no Conditional Access feedback loop. **Where Microsoft loses:** Falcon-shop accounts where endpoint has standardized on CrowdStrike, accounts with dedicated identity-security teams evaluated specifically on ITDR capability depth, accounts with strong preference for vendor separation between identity provider and identity threat detection. Honest framing preserves the relationship.
- **Don't under-quote the sensor services.** MDI activation looks deceptively simple in the license sale — "ship a few sensors." The reality includes DC sizing, AD FS sensor decisions, AD CS deployment, posture-assessment walkthrough, alert-tuning for the customer's specific AD topology (nested OUs, delegated admins, service accounts with legitimate NTLM usage that looks Pass-the-Hash-adjacent). **Quote the services explicitly**; don't bundle them into "free activation."

## Related

- [[Microsoft Entra ID Protection]] — cloud-identity-risk complement (user risk vs MDI's attack-behavior detection)
- [[Microsoft Defender XDR]] — SOC portal destination for MDI alerts
- [[Microsoft Entra ID]] — identity platform MDI monitors via API connector
- [[Microsoft Defender for Endpoint]] — endpoint context for lateral-movement correlation
- [[Microsoft Defender Experts]] — managed XDR option for MDI customers without SOC capability
- [[Active Directory]] — on-prem identity platform MDI monitors via sensor

## External links

- [Defender for Identity overview (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-for-identity/what-is)
- [Defender for Identity docs hub](https://learn.microsoft.com/en-us/defender-for-identity/)
- [MDI product page](https://www.microsoft.com/en-us/security/business/identity-access-management/microsoft-defender-identity)
- [Deploy Defender for Identity sensors (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-for-identity/deploy/deploy-defender-identity)
