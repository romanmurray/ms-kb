---
type: product
suite: Security
category: threat-protection
status: ga
pillars: [Security]
deployment-model: [cloud]
in-skus: [Defender-Suite, EMS-E3, EMS-E5]
aliases: [MDCA, MDA, MCAS, Defender for Cloud Apps, Microsoft Cloud App Security]
part-of:
  - "[[Microsoft Security]]"
  - "[[Microsoft Defender XDR]]"
related:
  - "[[Microsoft Defender XDR]]"
  - "[[Microsoft Defender for Endpoint]]"
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Purview Information Protection]]"
  - "[[Microsoft Purview Data Loss Prevention]]"
  - "[[Microsoft Purview Insider Risk Management]]"
  - "[[Microsoft Defender for Cloud]]"
prerequisites:
  - "[[Microsoft Entra ID]]"
tags: [product, security, casb, sspm, defender]
url: https://learn.microsoft.com/en-us/defender-cloud-apps/
---

# Microsoft Defender for Cloud Apps

> **Microsoft's CASB + SSPM for SaaS applications.** Discovers Shadow IT, manages SaaS security posture (SSPM), applies session-level policy through Conditional Access App Control, governs OAuth-connected apps, and feeds SaaS threat signals into [[Microsoft Defender XDR]]. Bundled in [[Microsoft 365 E5]] / [[Microsoft Defender Suite]] / [[Enterprise Mobility + Security E5]]; available standalone. Formerly **Microsoft Cloud App Security (MCAS)** and, briefly, **Microsoft 365 Cloud App Security** — rebranded to Defender for Cloud Apps; older docs still reference the legacy names.

## What it is

MDCA is the SaaS-visibility-and-control product of the Microsoft security stack. Where MDE guards endpoints and MDO guards email, MDCA covers the space between: the SaaS apps employees reach from those endpoints, the data flowing into them, and the OAuth connections those apps establish with other apps.

Microsoft frames the product in **four pillars**:

1. **Fundamental CASB** — Shadow IT discovery, risk ranking of discovered apps from a catalog of 31,000+ evaluated SaaS services, usage visibility on sanctioned apps, and policy-based control (block, coach, sanction). Traffic logs from firewalls or [[Microsoft Defender for Endpoint]] feed the discovery; no network appliance required.
2. **SaaS Security Posture Management (SSPM)** — configuration hygiene for connected SaaS apps (Microsoft 365, Salesforce, ServiceNow, GitHub, Okta, and more). Surfaces misconfigurations and recommends fixes; feeds into **Microsoft Secure Score**.
3. **Information protection** — data loss prevention for SaaS content: scans connected apps for sensitive data, applies [[Microsoft Purview Information Protection]] sensitivity labels, can block downloads to unmanaged devices, remove external collaborators, and integrate [[Microsoft Purview Data Loss Prevention]] policies.
4. **Threat protection inside XDR** — user and entity behavior analytics (UEBA), adaptive access control, malware detection on files in SaaS storage, and incident correlation with the rest of the Defender stack inside [[Microsoft Defender XDR]]. Also covers **OAuth app governance** (app-to-app protection): monitors OAuth-connected apps for suspicious permissions, unused apps, expired credentials.

### Conditional Access App Control (session policies)

One of MDCA's distinctive capabilities: integrates with [[Microsoft Entra ID]] Conditional Access to reverse-proxy SaaS sessions, enabling **session-level** policies that Entra CA alone can't apply. Examples: block downloads from cloud apps to unmanaged devices, block file uploads to personal cloud storage, apply real-time sensitivity labels, watermark documents, limit copy/paste out of specific apps. Deployed per-app (OfficeMicrosoft 365, Salesforce, ServiceNow, and custom apps via the app catalog), delivered by routing session traffic through the MDCA service.

### App governance (OAuth app security)

A capability that shipped as a separate add-on, now included in MDCA: monitors OAuth applications granted tenant permissions for suspicious activity — unusual permission requests, dormant apps with excessive scopes, compromised publisher credentials. Raises alerts into the Defender XDR incident queue when OAuth apps misbehave. *GA.*

## Cost model

- **Per-user seat licensing.** Covers discovery, SSPM, information protection, and threat protection for the user across any number of connected apps.
- **Standalone pricing:** ~$3.50 /user/month (verify current partner catalog; list price has drifted over rebrands).
- **Bundled in:**
  - **[[Microsoft 365 E5]] / [[Microsoft 365 E7]]** — full MDCA entitlement
  - **[[Microsoft Defender Suite]]** add-on (layered on E3)
  - **[[Enterprise Mobility + Security E5]]** — full MDCA entitlement
- **Not bundled in:** E3, Business Premium, or any Office 365 SKU. Customers on those SKUs must buy MDCA standalone or step up to E5 Security.
- **App Governance** — once a separate add-on, now included in MDCA at no incremental cost.
- **Conditional Access App Control** — no additional license; included in MDCA. Requires [[Microsoft Entra ID]] P1 or higher for the Conditional Access policies that route sessions through MDCA.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Defender for Cloud Apps** (this note) | CASB + SSPM for SaaS apps | [[Microsoft Defender for Cloud]] (MDC) | **The single most common confusion in the Defender family.** MDCA is about **SaaS apps** (Salesforce, ServiceNow, Box, Dropbox, and hundreds more). MDC is about **cloud infrastructure** (Azure/AWS/GCP VMs, containers, storage, databases, AI services). Both have "Cloud" in the name; they protect entirely different things. Customers often buy one thinking it covers the other. |
| **[[Microsoft Entra ID]] Conditional Access** (native) | Identity-plane access policies at sign-in | MDCA's Conditional Access App Control | Entra CA decides **whether to allow a sign-in** based on user/device/location risk. MDCA's CA App Control decides **what the user can do in the session after sign-in** — block downloads, remove external shares, watermark files. They work together: Entra CA routes sessions to MDCA; MDCA applies session controls. Separate tools, layered. |
| **[[Microsoft Purview Data Loss Prevention]]** | DLP for M365 apps (Exchange, SharePoint, OneDrive, Teams, endpoints) | MDCA's DLP features | Purview DLP is the core DLP engine; it covers the M365 surface. MDCA **extends DLP to non-M365 SaaS** — Salesforce, ServiceNow, Box, etc. — and shares classification rules with Purview. Sold together in E5 Compliance (Purview DLP) + E5 Security (MDCA); both are needed for end-to-end DLP across M365 + SaaS. |
| **[[Microsoft Purview Information Protection]]** | Sensitivity labeling + encryption for M365 content | MDCA's sensitivity-label integration | MIP is the labeling engine; MDCA can **read and apply MIP labels** to content discovered in connected SaaS apps. Not a replacement; MDCA without MIP still does DLP but without label-driven policy. |
| **Netskope / Zscaler CASB / Cisco Cloudlock / Skyhigh Security / Palo Alto Prisma Access** | Competing CASBs | MDCA | See VAR positioning — most of these compete on network-proxy-based CASB rather than MDCA's API-connector-based model. |
| **Microsoft 365 Cloud App Security** (historical) | A trimmed-down MDCA SKU for Office-365-only customers | MDCA | **Distinct SKU that was sold around 2018-2020** — covered only Microsoft 365 apps, no third-party SaaS discovery. Largely deprecated; customers still on this SKU should evaluate stepping up to the full MDCA. |

**Rule of thumb:** if the question is "what SaaS apps are employees using and is our data safe in them" → MDCA. If it's "is our Azure VM configured safely" → [[Microsoft Defender for Cloud]]. If it's "is a user's sign-in risky" → Entra CA + [[Microsoft Entra ID Protection]].

## Where it surfaces

- **Microsoft Defender portal** (`security.microsoft.com`) — primary admin surface since MDCA's migration from the standalone portal. Incidents, alerts, app catalog, policies, discovery dashboards. *GA.*
- **[[Microsoft Defender XDR]]** — MDCA alerts correlate into cross-product XDR incidents (SaaS + endpoint + email + identity). *GA.*
- **[[Microsoft Entra ID]] Conditional Access** — reverse-proxy session routing. *GA.*
- **[[Microsoft Purview]] compliance portal** — shared DLP policies and sensitivity labels. *GA.*
- **[[Microsoft Sentinel]]** — MDCA events available through the Defender XDR connector; unified portal since July 2025. *GA.*
- **[[Microsoft Security Copilot]]** — embedded experiences for MDCA incident triage. *GA; consumption-priced.*
- **Legacy MCAS portal** (`portal.cloudappsecurity.com`) — historically the admin surface; retired as functionality migrated to the Defender portal. Not a surface for new deployments.

## Prerequisites

- [[Microsoft Entra ID]] tenant
- MDCA license per monitored user (via E5, E5 Security, EMS E5, or standalone)
- For Shadow IT discovery: a traffic signal source — either firewall log upload (manual or automated via log collector) or the Defender for Endpoint integration (recommended path, no log-collector infrastructure required)
- For Conditional Access App Control: [[Microsoft Entra ID]] P1 or higher
- For API-connector-based SSPM / DLP on third-party apps: admin credentials on the target SaaS to authorize the MDCA connector

## Recommended companions

- **[[Microsoft Defender for Endpoint]]** — cleanest Shadow IT discovery path (MDE sends endpoint network traffic metadata directly to MDCA, no log collector needed). *GA integration.*
- **[[Microsoft Entra ID]] P1+** — required for Conditional Access App Control. *GA.*
- **[[Microsoft Purview Information Protection]]** — enables label-driven policies on SaaS content. *GA.*
- **[[Microsoft Purview Data Loss Prevention]]** — shared classification + end-to-end DLP across M365 + SaaS. *GA.*
- **[[Microsoft Defender XDR]]** — incident correlation with the rest of the Defender stack. *GA.*
- **[[Microsoft Purview Insider Risk Management]]** — insider-threat signals paired with SaaS activity anomalies. *GA.*

## VAR positioning

- **The headline pitch: the native CASB for Microsoft-shop customers.** For any customer on M365 E5 or E5 Security, MDCA is already bundled — the question is activation, not purchase. For E3 customers, MDCA is a prominent reason to step up to E5 Security (alongside MDE P2 and MDI). Against third-party CASBs the pitch is **tenant-native integration depth**: alerts into Defender XDR, session control through Entra Conditional Access, labels from Purview MIP, DLP shared with Purview DLP. No connectors, no dual-console admin overhead.
- **Activation is harder than the pitch.** MDCA is a frequently *underused* product in customers who own it — they enable discovery, never turn on SSPM, never deploy Conditional Access App Control session policies. The VAR motion on an existing-E5 customer is often **activation services**: deploy log collectors (or MDE integration), connect the top 10 SaaS apps, stand up baseline policies. This is a real services engagement distinct from the license sale.
- **Shadow IT discovery is the demo-able wedge.** Most customers don't know what SaaS apps their employees use. MDCA + MDE generates a tenant-specific Shadow IT report in a week — typically shows 500-2000+ apps, of which 10-30% are unsanctioned business-critical. That report closes deals and justifies the CA App Control / SSPM upsell that follows.
- **Conditional Access App Control is the differentiator worth leading on.** Pure-play CASBs can do session policies via their own proxy, but they require routing traffic through a third-party service with separate identity federation. MDCA's Entra CA integration routes through Microsoft's edge without a separate SSO hop — cleaner architecture, fewer failure modes. For Microsoft-shop customers concerned about session-level DLP on unmanaged devices, this is the pitch.
- **SSPM is emerging; positioning matters.** The SSPM category (SaaS configuration hygiene) is hot — Microsoft, Wiz, Adaptive Shield (acquired by CrowdStrike), AppOmni, and Obsidian Security all compete. MDCA's SSPM covers the Microsoft-heavy SaaS estate (M365, Entra, plus connected third-party apps). For customers with SSPM as a primary need and a diverse non-Microsoft SaaS portfolio, dedicated SSPM vendors (AppOmni, Adaptive Shield) may have deeper coverage. Don't oversell MDCA SSPM as covering 100+ SaaS apps at the depth a dedicated SSPM vendor would.
- **OAuth app governance matters more post-2024.** Attackers increasingly abuse OAuth consent phishing to plant long-lived app grants in tenants. MDCA's app governance (formerly a separate add-on, now included) is the cleanest way to inventory and monitor those grants on a Microsoft tenant. Lead with this capability when the customer has had an OAuth-phishing incident or is concerned about the pattern.
- **Competitive landscape:**
  - **Netskope** — the CASB market leader by share; strong in large enterprises, strong network-proxy architecture, deep SaaS coverage. Wins in accounts with mature CASB programs and network-proxy preference. Loses in Microsoft-shop accounts that value tenant-native integration over proxy depth.
  - **Zscaler CASB (Zscaler Internet Access)** — CASB as part of the Zscaler SSE/SASE stack. Wins in Zscaler-shop accounts where network security is already Zscaler. Loses in accounts buying CASB as a Microsoft security-layer complement.
  - **Cisco Cloudlock** — legacy CASB, now folded into Cisco's broader SSE. Rarely wins net-new; blocks displacement in Cisco incumbents.
  - **Skyhigh Security** (McAfee Enterprise spinoff, sometimes paired with Trellix) — CASB + DLP bundle. Wins where customer has legacy McAfee DLP and continuity matters.
  - **Palo Alto Prisma Access / SaaS Security** — CASB inside the SASE stack. Wins in Palo Alto-shop accounts.
  - **Adaptive Shield (CrowdStrike acquisition)** and **AppOmni** — SSPM pure-plays; compete on SaaS configuration depth rather than traditional CASB scope. Wins where SSPM is the primary driver and customer has broad non-Microsoft SaaS.
- **Positioning vs those competitors:** Microsoft's differentiator is **session-level control via Entra CA + incident correlation via Defender XDR** — the integration depth no third-party CASB can match on a Microsoft tenant. The honest cut is that Netskope and Palo Alto have broader network-layer coverage for non-Microsoft SaaS depth, and if the customer's stack isn't Microsoft-centric that depth may matter more than tenant-native integration. **Where Microsoft loses:** accounts with heavy non-Microsoft SaaS portfolio and existing CASB investment, accounts with security teams that view CASB as a networking problem (firewall-adjacent) rather than an identity problem. **Where Microsoft wins:** tenant-native depth, no separate proxy to deploy, cleanest session-policy architecture on a Microsoft tenant.
- **Don't quote MDCA to a customer buying MDE.** MDCA is SaaS; MDE is endpoint. If the customer's question is "protect devices from malware," MDE. If it's "control what users do inside SaaS apps and discover Shadow IT," MDCA. If it's "both," that's E5 Security — quote the bundle, not the pieces.

## Related

- [[Microsoft Defender XDR]] — SOC portal destination for MDCA alerts
- [[Microsoft Defender for Endpoint]] — cleanest Shadow IT discovery path (endpoint telemetry, no log collector)
- [[Microsoft Entra ID]] — Conditional Access integration for session policies
- [[Microsoft Purview Information Protection]] — sensitivity-label policies on SaaS content
- [[Microsoft Purview Data Loss Prevention]] — shared classification and end-to-end DLP
- [[Microsoft Purview Insider Risk Management]] — insider-threat signals paired with MDCA activity anomalies
- [[Microsoft Defender for Cloud]] — different product, frequently confused (cloud infrastructure, not SaaS)

## External links

- [Defender for Cloud Apps overview (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-cloud-apps/what-is-defender-for-cloud-apps)
- [Defender for Cloud Apps docs hub](https://learn.microsoft.com/en-us/defender-cloud-apps/)
- [MDCA product page](https://www.microsoft.com/en-us/security/business/siem-and-xdr/microsoft-defender-cloud-apps)
- [Conditional Access App Control overview (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-cloud-apps/proxy-intro-aad)
