---
type: product
suite: Security
category: threat-protection
status: ga
pillars: [Security]
deployment-model: [cloud]
in-skus: [Defender-O365-Plan-2, Defender-Suite, M365-Business-Premium, M365-E3, O365-E3, O365-E5]
aliases: [MDO, Defender for O365, Defender for Office, MDOP1, MDOP2, Office 365 ATP, O365 ATP]
part-of:
  - "[[Microsoft Security]]"
  - "[[Microsoft Defender XDR]]"
related:
  - "[[Microsoft Defender for Office 365 Plan 1]]"
  - "[[Microsoft Defender for Office 365 Plan 2]]"
  - "[[Exchange Online Protection]]"
  - "[[Microsoft Defender XDR]]"
  - "[[Microsoft Defender for Endpoint]]"
  - "[[Safe Links]]"
  - "[[Safe Attachments]]"
  - "[[Attack Simulation Training]]"
  - "[[Threat Explorer]]"
  - "[[Automated Investigation and Response]]"
prerequisites:
  - "[[Microsoft Entra ID]]"
tags: [product, security, email-security, defender]
url: https://learn.microsoft.com/en-us/defender-office-365/mdo-about
---

# Microsoft Defender for Office 365

> **Advanced email + collaboration security layered on top of [[Exchange Online Protection]].** Protects against phishing, malware, zero-day attacks, business email compromise (BEC), and malicious links/attachments across Exchange, Teams, SharePoint, and OneDrive. Two plans: **MDO P1** (prevent/detect — Safe Links, Safe Attachments, anti-phishing impersonation) and **MDO P2** (adds investigate/respond — Threat Explorer, Attack Simulation Training, Automated Investigation and Response, advanced hunting on Teams messages). The separate plans are separately quoted — see [[Microsoft Defender for Office 365 Plan 1]] and [[Microsoft Defender for Office 365 Plan 2]] for the license-side notes. Formerly **Office 365 Advanced Threat Protection (O365 ATP)**; some older docs still use that name.

## What it is

MDO is the email-and-collaboration threat-protection layer of the Microsoft security stack. Every M365 tenant with a cloud mailbox already has [[Exchange Online Protection]] (EOP) for baseline anti-spam, anti-malware, and anti-phishing. MDO sits **above EOP** and adds the capabilities that stop targeted attacks: link rewriting with detonation, attachment sandboxing, impersonation protection, Teams-channel protection, phishing simulation, and the SOC investigation workflows (Threat Explorer, AIR) that let analysts hunt and respond after an incident.

### The three-layer protection ladder (per Microsoft's 2026-04 docs)

Microsoft now documents MDO as one rung in an ascending ladder:

1. **Built-in security for all cloud mailboxes** (EOP) — anti-spam, anti-malware, anti-phishing (spoofing), connection filtering, quarantine, ZAP for email, message trace. Included free with any M365 mailbox SKU.
2. **Defender for Office 365 Plan 1** — adds **prevent/detect**: Safe Links (URL detonation at click-time), Safe Attachments (email attachment sandboxing + SharePoint/OneDrive/Teams file scanning), advanced anti-phishing with impersonation protection (user and domain impersonation, mailbox intelligence / contact graph), phishing email thresholds, Tenant Allow/Block List for Teams, user-reported Teams items, Teams messages in quarantine.
3. **Defender for Office 365 Plan 2** — everything in P1, plus **investigate/respond**: Threat Explorer (interactive threat hunting across email + Teams), Attack Simulation Training (tenant-native phishing simulations + assigned training), Automated Investigation and Response (AIR — playbook-driven remediation), Threat Trackers, Campaigns, advanced hunting on Teams messages, Remove Users from Teams Chats response action, SIEM integration for automated investigations.

### What MDO covers

- **Exchange Online** mailboxes — the primary surface. All MDO capabilities apply to inbound and outbound email.
- **Microsoft Teams** — Safe Links in chat messages, Safe Attachments for files shared in channels, user-reported Teams items, ZAP for Teams messages, advanced hunting on Teams messages (P2), remove user from Teams chat (P2). **Teams is first-class in MDO's protection scope, not an afterthought.**
- **SharePoint Online and OneDrive for Business** — Safe Attachments scans uploaded files; detected threats block open/download.
- **Office clients** — Safe Links in Word, Excel, PowerPoint, Outlook — URLs rewritten through safelinks.protection.outlook.com for click-time verification.

### What makes MDO distinctive

- **Click-time detonation (Safe Links).** Every URL in email/Teams is rewritten to route through Microsoft's verification service at click-time, not just at delivery. Catches URLs that were benign when the message arrived but weaponized later.
- **Mailbox intelligence / contact graph.** Anti-phishing uses each user's communication pattern (who they email with, who they receive from) to flag anomalous sender/recipient pairs. Detects impersonation attempts that spoofed-domain detection alone misses.
- **Attack Simulation Training (P2).** Tenant-native phishing simulation — admin creates a simulation, MDO delivers the fake phish from a test sender, tracks who clicks, auto-assigns training. Integrated with the M365 admin surface; no separate SSO or training platform.
- **Automated Investigation and Response (P2).** Playbook-driven auto-remediation: user-reported phish triggers investigation that scans the tenant for the same campaign, purges messages, triggers Intune device compliance actions, notifies the SOC. Reduces mean-time-to-contain dramatically for identified campaigns.

## Cost model

- **Per-user seat licensing.** Covers the user's mailbox plus Teams, SharePoint, OneDrive access.
- **Bundled in:**
  - **[[Microsoft 365 E5]] / [[Microsoft 365 E7]]** — includes **MDO P2**
  - **[[Office 365 E5]]** — includes **MDO P2**
  - **[[Microsoft Defender Suite]]** add-on — includes **MDO P2**
  - **[[Microsoft 365 Business Premium]]** — includes **MDO P1**
- **Available standalone:**
  - **[[Microsoft Defender for Office 365 Plan 1]]** — $2.00 /user/month (standalone add-on to Office 365 E1/E3, Exchange Online, Business Basic/Standard)
  - **[[Microsoft Defender for Office 365 Plan 2]]** — $5.00 /user/month (standalone add-on with similar prereqs)
- **Per-plan license notes exist in this vault because MDO P1/P2 are separately quoted on purchase orders.** Unlike MDE P1/P2 (which ride inside M365 bundles and rarely appear standalone), MDO is the most frequently standalone-quoted Defender product — customers on Office 365 E1/E3 or Exchange-only plans routinely buy MDO P1 or P2 as their only security upsell.
- **90-day trial available** — MDO P2 trial at the [Defender portal trials hub](https://security.microsoft.com/trialHorizontalHub?sku=MDO).
- **Standalone MDO P1 / P2 SKU prices unchanged on July 1, 2026** per Microsoft's [2026 M365 Packaging & Pricing Updates](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates). The bundling shift is more material than any price change: MDO P1 becomes a built-in inclusion in Microsoft 365 E3 / Office 365 E3 (and G3 GCC variants) on July 1, 2026 — the standalone P1 attach motion narrows to the SKUs that still don't bundle it (Business Basic / Standard, Exchange Online standalone, F-tier).

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Defender for Office 365** (this note) | Advanced email + collab security | [[Exchange Online Protection]] (EOP) | EOP is the free baseline for all M365 mailboxes — anti-spam, anti-malware, basic anti-phishing. MDO is the **advanced layer on top**: detonation, impersonation protection, investigation workflows. EOP without MDO stops ~95% of volume threats but misses targeted attacks; MDO without EOP is not a deployable configuration (EOP is mandatory for Exchange Online). |
| **MDO Plan 1** | Prevent/detect features only | MDO Plan 2 | P1 stops threats. P2 adds the workflow to investigate and respond to threats that got through, plus Attack Simulation Training. If the customer has no SOC and no phishing-training program, P1 is sufficient. If they investigate incidents or run simulations, P2. |
| **MDO Plan 2** | Full prevent/detect/investigate/respond | MDO Plan 1 | See P1 row — P2 is the SOC-workflow tier. Attack Simulation Training alone is often the deciding factor: customers who want tenant-native phishing simulation need P2 (not available in P1). |
| **[[Microsoft Defender XDR]]** | SOC portal for cross-product correlation | MDO | MDO is a *source*; XDR is the *destination*. MDO alerts land in the Defender portal and correlate with MDE / MDI / MDCA alerts in XDR incidents. MDO without XDR still works (email alerts in the Defender portal, no cross-product correlation). |
| **[[Microsoft Purview Data Loss Prevention]]** | DLP for M365 content | MDO | DLP prevents **data leaving** (sensitive info in an outbound email, file shared externally). MDO protects against **threats entering** (malicious email, phishing, malware). Different directions, complementary products. |
| **[[Microsoft Purview Communication Compliance]]** | Detects inappropriate communications | MDO | Comm Compliance catches policy violations (harassment, conflict of interest, regulated-industry rules) in employee communications. MDO catches external attacks. Different problem domains. |
| **Proofpoint Email Protection / Abnormal Security / Mimecast / Barracuda** | Competing email security products | MDO | See VAR positioning — the most contested Defender category after MDE. |
| **Office 365 Advanced Threat Protection (O365 ATP)** | The old name | MDO | Rebranded. Same product. Docs prior to ~2020 use ATP extensively; some partner materials still do. |

**Rule of thumb:** if the question is "stop phishing / malware / BEC in email" → MDO. If it's "prevent sensitive data from leaving via email" → [[Microsoft Purview Data Loss Prevention]]. If it's "correlate email incidents with endpoint / identity" → XDR (with MDO feeding it).

## Where it surfaces

- **Microsoft Defender portal** (`security.microsoft.com`) — all MDO admin surfaces moved here from the legacy Security & Compliance center. Incidents, alerts, policies, Threat Explorer, Attack Simulation, AIR. *GA.*
- **Exchange admin center** — some legacy mail-flow settings still live here.
- **[[Microsoft Defender XDR]]** — email incidents correlate into cross-product XDR incidents. *GA.*
- **[[Microsoft Sentinel]]** — email events available through the Defender XDR connector (and Office 365 Management Activity API as a backup path); unified portal since July 2025. *GA.*
- **[[Microsoft Security Copilot]]** — embedded experiences for email incident triage, campaign summarization. *GA; consumption-priced.*
- **End-user report buttons** — "Report message" button in Outlook / OWA; "Report" action in Teams. Reported items feed MDO's user-reported submissions queue.

## Prerequisites

- [[Microsoft Entra ID]] tenant
- At least one Exchange Online mailbox SKU (Exchange Online Plan 1/2, Microsoft 365 Business Basic/Standard/Premium, Office 365 E1/E3/E5, Microsoft 365 E3/E5)
- MDO P1 or P2 license per protected user (bundled in the SKUs above or standalone add-on)
- For Safe Attachments for SharePoint/OneDrive/Teams — SharePoint Online and OneDrive provisioned for the tenant
- For Conditional Access integration: [[Microsoft Entra ID]] P1+

## Recommended companions

- **[[Microsoft Defender XDR]]** — cross-product SOC correlation (near-mandatory for MDO P2 value — hunting and AIR land better with endpoint + identity context). *GA.*
- **[[Microsoft Defender for Endpoint]]** — the "phishing link clicked → endpoint isolates / scans / purges from mailboxes" attack-disruption story requires both. *GA.*
- **[[Microsoft Defender for Identity]]** — identity-plane context when compromised credentials emerge from email attacks. *GA.*
- **[[Microsoft Purview Data Loss Prevention]]** — complements MDO (outbound DLP + inbound threat protection). *GA.*
- **[[Microsoft Security Copilot]]** — SOC productivity for email-incident triage. *GA; consumption-priced.*
- **[[Microsoft Sentinel]]** — long-retention email hunting and third-party SIEM integration. *GA.*
- **DMARC/DKIM/SPF configuration** — not a product but a prerequisite for MDO's anti-phishing to reach full effectiveness. Customers without email authentication configured leave impersonation-detection accuracy on the table.

## VAR positioning

- **The headline pitch: MDO is the default email security for any Microsoft-shop customer.** Exchange Online is Microsoft's mail; MDO is Microsoft's mail-security layer. Tenant-native integration means no MX-record changes, no separate SSO, no relay infrastructure, policy authored in the same Defender portal as endpoint/identity/cloud-apps. Against pure-play email-security vendors this is the **operational simplification** pitch; against a do-nothing baseline it's **"EOP stops volume; MDO stops targeted attacks — and your M365 E3 customers are currently one MDO P1 or P2 away from the protection that matches their breach risk."**
- **P1 vs P2 is the most common MDO quoting question.** Rule: if the customer investigates incidents, runs phishing simulations, or has a SOC/MSSP workflow → P2. Otherwise P1. A surprisingly common pattern is **E3 customers who want email-security upgrade without the full E5 Security stack** — they quote E3 + MDO P2 at $36 + $5 = $41/user/month. Worth modeling against E3 + E5 Security at $36 + $12 = $48/user/month, because the $7 delta buys MDE P2 + MDI + MDCA + Entra ID P2 on top of MDO P2. **If the customer's threat profile is endpoint-or-identity-driven at all, E5 Security is dramatically better value.**
- **Attack Simulation Training is the #1 reason customers buy MDO P2 over P1 — and the most misunderstood capability.** It's often confused with KnowBe4 / Hoxhunt / Proofpoint Security Awareness — dedicated security-training platforms with much deeper content libraries. **Honest framing:** MDO's simulation is **tenant-native** (no separate SSO, runs inside M365 admin, delivers training inside Outlook) and lighter on content depth. For customers whose primary need is a *phishing-training program* (not *email threat protection with simulation as a bonus*), third-party platforms still win on curriculum. Sell MDO P2 for the **combination** — detonation + impersonation + investigation + tenant-native simulation — not for simulation alone.
- **Already-bundled check.** Office 365 E5, M365 E5, M365 E5 Security, M365 E7 all include MDO P2. Don't double-quote. The most common double-quote error is quoting standalone MDO P2 on top of an E5 customer who already has it.
- **Teams coverage is a specific talk track.** Many customers don't realize MDO covers Teams — they assume email security stops at Exchange. Highlight: Safe Links in Teams chat, Safe Attachments for shared files, ZAP for Teams, user-reported Teams items, advanced hunting on Teams messages (P2). For customers heavy on Teams-based collaboration, this expands MDO's apparent value meaningfully.
- **Don't try to displace Proofpoint mid-contract.** Proofpoint is the incumbent at most large enterprises. Displacing requires MX redirection, SPF/DKIM reconfiguration, operational training. Customers in mid-contract rarely switch. The MDO play against Proofpoint is often **"layered deployment at renewal"** — MDO active in the tenant for Teams/SharePoint coverage and XDR correlation, Proofpoint still in front of MX. At Proofpoint renewal, evaluate displacement. Forcing it mid-contract burns political capital.
- **Competitive landscape:**
  - **Proofpoint Email Protection + TAP** — the market share leader at large enterprises, strong in regulated verticals (financial services, healthcare). Wins on **brand recognition + mature incumbent relationships**. Loses on **tenant-native integration** and **total-stack economics** vs. M365 E5.
  - **Abnormal Security** — rising fast, AI-led BEC detection, strong marketing motion. Wins in accounts where **BEC is the primary stated concern** and customer wants a specialized tool. Loses where customer values bundled-stack economics.
  - **Mimecast** — strong SMB + mid-market presence, archive/compliance story. Wins where customer needs **email archive + security in one** (Mimecast's compliance story is a real differentiator). Loses on Microsoft tenant-native integration.
  - **Barracuda Email Security Gateway + Impersonation Protection** — mid-market focus, MSP channel strength. Wins in MSP-led deals and mid-market accounts.
  - **Cisco Secure Email** — legacy IronPort footprint; rarely wins net-new, blocks displacement at incumbents.
  - **Avanan (Check Point)** — API-based email security, Microsoft-tenant integration. Competes directly with MDO on architectural similarity. Wins in Check Point-shop accounts.
  - **Material Security** — post-delivery email security (protects against compromise after email lands). Niche but growing.
- **Positioning vs those competitors:** Microsoft's differentiator is **already-in-the-tenant + XDR correlation**. Third-party email security stops at the email layer; MDO alerts flow into the same Defender XDR portal as endpoint / identity / SaaS / cloud alerts. For a Microsoft-shop customer, the **attack-disruption demo** (phish → endpoint detection → XDR-orchestrated tenant-wide purge) requires MDO; no third-party email product can deliver it. **Where Microsoft loses:** customers deeply committed to third-party email-security incumbents, customers who weigh specialized AI/BEC detection (Abnormal) above bundled-stack value, customers with dedicated compliance-archive needs (Mimecast). Honest positioning preserves the relationship when the customer is already leaning a specific competitor.
- **DMARC posture matters.** MDO's anti-phishing features assume inbound DMARC/DKIM/SPF validation is meaningful. Customers who haven't published DMARC records — or worse, who have `p=none` with no monitoring — leave impersonation detection at half-effectiveness. Include a **DMARC hygiene audit** in every MDO quote; the tenant-readiness gap is real.

## Related

- [[Microsoft Defender for Office 365 Plan 1]] — standalone license note (separately quoted SKU)
- [[Microsoft Defender for Office 365 Plan 2]] — standalone license note (separately quoted SKU)
- [[Exchange Online Protection]] — the free baseline layer MDO builds on
- [[Microsoft Defender XDR]] — SOC portal destination for MDO alerts
- [[Microsoft Defender for Endpoint]] — endpoint-plane peer in the attack-disruption flow
- [[Safe Links]] — URL detonation feature (P1+)
- [[Safe Attachments]] — file sandboxing feature (P1+)
- [[Attack Simulation Training]] — tenant-native phishing simulation (P2 only)
- [[Threat Explorer]] — interactive hunting surface (P2 only)
- [[Automated Investigation and Response]] — AIR (P2 only)

## External links

- [Defender for Office 365 overview (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/mdo-about)
- [MDO P1 vs P2 comparison (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/mdo-security-comparison)
- [Defender for Office 365 support for Microsoft Teams (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/mdo-support-teams-about)
- [MDO product page](https://www.microsoft.com/en-us/security/business/siem-and-xdr/microsoft-defender-office-365)
- [Try MDO P2 free for 90 days](https://security.microsoft.com/trialHorizontalHub?sku=MDO)
