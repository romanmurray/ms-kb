---
type: product
suite: Security
category: endpoint-security
pillars: [Security]
deployment-model: [cloud]
in-skus: [M365-Business-Premium]
aliases: [Defender for Business, MDB, Defender Business]
part-of:
  - "[[Microsoft 365 Business Premium]]"
related:
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft Defender for Endpoint]]"
  - "[[Microsoft Defender XDR]]"
  - "[[Microsoft Defender Vulnerability Management]]"
  - "[[Microsoft Intune]]"
  - "[[Microsoft Entra ID]]"
prerequisites:
  - "[[Microsoft Entra ID]]"
tags: [product, security, endpoint, smb]
url: https://www.microsoft.com/en-us/security/business/endpoint-security/microsoft-defender-business
---

# Microsoft Defender for Business

> **SMB endpoint protection: AV + EDR for organizations up to 300 users.** The small-business sibling of [[Microsoft Defender for Endpoint]] — same detection engine, smaller feature set, much simpler management, dramatically lower price. **$3 /user/month standalone**, bundled free in [[Microsoft 365 Business Premium]]. The 300-user limit is a hard gate: above that count customers must move to [[Microsoft Defender for Endpoint]] P1 or P2.

## What it is

Microsoft Defender for Business is a **purpose-built SMB endpoint security product**, not a stripped-down version of Defender for Endpoint. It packages the capabilities most small businesses actually need — next-gen AV, EDR (endpoint detection and response), automated investigation and remediation, basic vulnerability signals — with a simplified admin experience that doesn't require a SOC team.

Coverage: Windows 10/11, Windows Server (via Defender for Business Servers add-on), macOS, iOS, Android.

### What's included

- **Next-gen antivirus** — Microsoft Defender Antivirus with cloud-delivered protection, ML-based blocking
- **EDR** — endpoint detection and response with auto-investigation
- **Automated investigation and remediation (AIR)** — self-healing for common threats
- **Attack Surface Reduction (ASR) rules** — hardening controls (block script interpreters, block Office macros from internet, etc.)
- **Threat and vulnerability management (basic)** — software inventory + CVE exposure scoring
- **Web content filtering** — category-based URL blocking
- **Simplified configuration** — guided onboarding, recommended default policies, minimal tuning required

### What's NOT included (vs Defender for Endpoint P2)

- Advanced threat hunting (KQL queries over historical endpoint data)
- Deep Analysis / sandbox detonation
- Endpoint attack notifications (human-led MDE Experts threat-hunting service)
- Defender XDR cross-workload correlation (email + endpoint + identity + cloud app)
- Microsoft Secure Score for Devices at enterprise depth
- Full [[Microsoft Defender Vulnerability Management]] add-on features (DVM adds advanced posture, firmware, baselines, browser extensions)

For customers who need those, the path is Defender for Endpoint P1 ($3 /user/month, similar scope but on the enterprise product line) or P2 ($5.20 /user/month, the full-fat version).

## Cost model

- **Standalone: $3 /user/month** (per licensed user, covers up to 5 devices per user)
- **Bundled in [[Microsoft 365 Business Premium]]** ($22 /user/month) — MDB is included at no incremental cost; Business Premium is the usual path unless the customer specifically wants endpoint protection only
- **Defender for Business Servers** — separate add-on for Windows Server coverage (~$3 /server/month; check current partner catalog)
- **User cap: 300 users per tenant.** Above 300, tenants must migrate to Defender for Endpoint P1 or P2 — no grandfathering at renewal
- **No consumption pricing** — pure per-user seat licensing

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Defender for Business** (this note) | SMB endpoint security (≤300 users) | Defender for Endpoint | MDB is the SMB product: simpler, cheaper, capability-capped at 300 users |
| **[[Microsoft Defender for Endpoint]] P1** | Enterprise endpoint NGAV + basic EDR | MDB | MDE P1 has similar capability scope to MDB but no 300-user cap and slightly different feature mix; it's the "enterprise NGAV tier" |
| **[[Microsoft Defender for Endpoint]] P2** | Full enterprise endpoint protection | MDB | MDE P2 adds advanced hunting, Deep Analysis, Defender Experts access, full XDR correlation — the real enterprise SOC product |
| **[[Microsoft Defender XDR]]** | Cross-workload threat correlation platform | Defender for Business | MDB feeds basic signals to the Defender portal; cross-workload XDR correlation + MITRE ATT&CK mapping require MDE P2 + E5 Security context |
| **[[Microsoft Defender Antivirus]]** (Windows-built-in) | OS-level AV shipped in Windows | MDB | The built-in Defender AV is the detection engine MDB uses. MDB adds cloud management, EDR, AIR, ASR, reporting |
| **[[Microsoft Defender Vulnerability Management]]** | Advanced vulnerability + posture management | MDB's basic TVM | MDB includes **basic** TVM; the full DVM add-on adds advanced posture, baselines, browser extensions, firmware, certificate exposure |

**Rule of thumb:** MDB is for **Business Premium shops under 300 users**. Above 300 or needs SOC-grade features → Defender for Endpoint P1/P2. Pure Windows AV without cloud management → built-in Defender Antivirus.

## Where it surfaces

- **Microsoft Defender portal** — `security.microsoft.com` (shared UI with the enterprise Defender products; MDB sees a simplified version)
- **Microsoft 365 admin center** — license assignment, device onboarding
- **[[Microsoft Intune]]** — endpoint management + device-compliance integration (Intune is the recommended management plane for MDB-onboarded devices; Business Premium includes Intune)
- **End-user surfaces** — the Windows Security app on endpoints, same UX as consumer / built-in Defender

## Prerequisites

- [[Microsoft Entra ID]] tenant
- Up to 300 users (hard cap — renewal will fail above 300)
- Windows 10/11 Business or Pro; Server 2012 R2+ (for Server add-on); macOS 10.14+; iOS 13+; Android 8+

## Recommended companions

Not licensing prerequisites — but MDB lands better with them:

- For best experience: Business Premium bundle via [[Microsoft 365 Business Premium]] — includes MDB + Intune + Entra ID P1 + the rest of the SMB security stack (Business Premium is a bundle containing MDB, not a prerequisite to using MDB standalone)
- Device onboarding via Intune, Group Policy, local script, or Configuration Manager

## VAR positioning

- **The core SMB security pitch.** Defender for Business is the **anchor** of the Microsoft SMB security story. For customers sizing from 1 to 300 users, there is no better-priced enterprise-grade EDR bundled into a broader productivity + security suite. The pitch is almost never "just MDB" — it's **Business Premium**, with MDB as one of the bundled-value pieces (alongside Intune + Entra ID P1 + Exchange Online + the rest).
- **Don't quote MDB standalone unless the customer explicitly needs endpoint-only.** The $3 standalone price is real but the value proposition at $22 Business Premium is overwhelmingly better — customers almost always need Intune and Entra ID P1 alongside endpoint protection, and Business Premium bundles them at a lower combined price than the sum of standalone SKUs.
- **300-user cap is the single biggest upgrade trigger.** Growing SMBs hit the 300-user ceiling and need a migration path. At 250 users, proactively model the MDE P1 / E5 Security / Business Premium-to-E3+E5 Security step-up. Left unaddressed, the 300-user cap surfaces as a renewal crisis.
- **MDE P1 vs MDB — a frequent customer question.** Both are $3 /user/month. MDE P1 has no user cap and ships inside E3 (as "Defender for Endpoint Plan 1") — so customers with E3 already have it. MDB has a 300-user cap but sits inside Business Premium, which is the right SKU for most SMBs. **Rule for positioning:** if the customer is on Business Premium or sizing into it, lead with MDB. If the customer is on E3 or sizing into it (usually 300+ users or enterprise-grade workflows), lead with MDE P1. Don't mix: both together is double-licensing.
- **Defender for Business Servers is a frequent miss.** Customers often forget server endpoints (file servers, print servers, app servers) and quote MDB for user endpoints only. Servers need the separate Defender for Business Servers add-on. Include server count in every MDB quote.
- **Competitive landscape — SMB endpoint is a crowded, aggressive market:**
  - **CrowdStrike Falcon Go / Complete for SMB** — the brand premium competitor. Falcon Go (SMB-targeted) priced ~$5-7 /endpoint/month depending on bundle. Wins on **threat intelligence brand** (CrowdStrike has SOC-quality marketing); loses on **bundle value** (no productivity suite alongside) and **price** for Microsoft-shop SMBs.
  - **SentinelOne Singularity Control** — similar capability to MDB, similar pricing ($3-5). Wins on **agent technology reputation** and **Linux coverage depth**; loses on **M365 integration** and **simplified admin story**.
  - **Sophos Intercept X Essentials / Advanced** — long SMB heritage, MDR service option (Sophos MTR). Wins on **managed-service option** for SMBs without a security admin; loses on **M365-native integration** and **bundled productivity story**.
  - **Huntress Managed EDR** — the fast-growing SMB competitor. $7 /endpoint/month, sold primarily through MSPs, includes human-led threat hunting in the base price. Wins on **MSP-channel motion** and **human detection quality** for customers who want managed services; loses on **price** when customer wants tool-only.
  - **Bitdefender GravityZone Business Security** — strong SMB heritage, competitive pricing. Wins on **multi-platform depth** (Linux) and **established SMB brand**; loses on **M365 integration**.
- **Positioning vs those competitors:** Microsoft's wedge is **"it's already in your Business Premium."** Customers paying $22 for Business Premium get MDB as a bundled piece — the standalone cost of any of the alternatives is a net-new line item. For Microsoft-shop SMBs this collapses the deal to "upgrade to Business Premium" rather than "buy an endpoint product." **Where Microsoft loses:** customers who already run non-Microsoft productivity (Google Workspace) and are endpoint-shopping standalone — there the bundle doesn't help, and CrowdStrike / SentinelOne / Huntress can win on brand and channel relationships. Also loses where customers want **MDR** (managed detection and response as a human service) — Huntress and Sophos MTR are better fits than MDB's automated-only workflow.

## Related

- [[Microsoft 365 Business Premium]] — the SKU that includes MDB bundled
- [[Microsoft Defender for Endpoint]] — the enterprise sibling (no user cap, P1 ≈ MDB scope, P2 is full enterprise)
- [[Microsoft Defender XDR]] — the cross-workload correlation platform (not fully available on MDB alone)
- [[Microsoft Defender Vulnerability Management]] — the advanced vulnerability add-on (MDB includes only basic TVM)
- [[Microsoft Intune]] — recommended management plane for MDB devices; bundled into Business Premium
- [[Microsoft Entra ID]] — identity plane for user + device licensing

## External links

- [Microsoft Defender for Business product page](https://www.microsoft.com/en-us/security/business/endpoint-security/microsoft-defender-business)
- [Defender for Business docs (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-business/)
- [MDB vs Defender for Endpoint comparison](https://learn.microsoft.com/en-us/defender-business/compare-mdb-m365-plans)
