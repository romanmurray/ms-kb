---
type: product
suite: Security
category: identity
status: ga
pillars: [EMS, Security]
deployment-model: [cloud]
aliases: [Entra ID Protection, EIDP, Identity Protection, Azure AD Identity Protection, AAD Identity Protection]
part-of:
  - "[[Microsoft Entra ID]]"
related:
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Entra ID P2]]"
  - "[[Identity Protection]]"
  - "[[Conditional Access]]"
  - "[[Microsoft Defender for Identity]]"
  - "[[Microsoft Defender XDR]]"
tags: [product, security, identity]
url: https://learn.microsoft.com/en-us/entra/id-protection/overview-identity-protection
---

# Microsoft Entra ID Protection

> **The risk-signals tier of [[Microsoft Entra ID]] P2** — machine-learning detections that score every sign-in and every user for compromise risk, feeding [[Conditional Access]] with risk-based policy inputs. Not a standalone product: EIDP is the set of risk-detection + risk-response capabilities bundled into [[Microsoft Entra ID P2]] (and therefore into M365 E5 / EMS E5). The separate note exists because EIDP has a strong brand identity in partner conversations and is the dominant source of confusion with [[Microsoft Defender for Identity]] — see the disambiguation below.

## What it provides

EIDP runs two continuous risk scores for every Entra identity:

- **Sign-in risk** — probability that a specific sign-in attempt was not from the legitimate user (evaluated in real time per sign-in)
- **User risk** — cumulative probability that a user account is compromised (aggregates risk events over time)

### Risk detections (signals feeding the scores)

- **Leaked credentials** — Microsoft correlates leaked-credential feeds (paste sites, breach databases, dark-web telemetry) against tenant passwords
- **Anomalous sign-in** — deviation from the user's sign-in behavioral baseline (location, device, app, time)
- **Impossible travel** — geographically infeasible sign-in sequence
- **Unfamiliar sign-in properties** — device + location + app combination the user has never used
- **Malware-linked IP address** — sign-in from an IP correlated with botnet / infostealer / commodity malware telemetry
- **Password spray detection** — pattern of low-and-slow password attempts across many accounts
- **Suspicious inbox manipulation rules** — new rules that auto-delete or redirect mail (common post-compromise pattern)
- **Anonymous IP (Tor / VPN)** — sign-in from known-anonymizing networks
- **Microsoft Entra threat intelligence** — detections from Microsoft's internal threat research

### Risk response (enforcement)

EIDP doesn't act on risk scores directly — it feeds them to [[Conditional Access]], which enforces policy. Typical policies:

- Sign-in risk ≥ medium → require MFA
- Sign-in risk = high → block
- User risk ≥ high → require secure password change before next sign-in

The tight coupling is the point: **EIDP scores, Conditional Access acts.** Without a Conditional Access policy consuming the risk, EIDP is dashboard-only.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Entra ID Protection** (this note) | **Cloud identity risk** — scores sign-ins + users in [[Microsoft Entra ID]] | [[Microsoft Defender for Identity]] | **The single most common Microsoft identity-security confusion.** EIDP scores **user risk in Entra** ("this sign-in looks suspicious — enforce MFA or block"). MDI detects **attack behavior on identity systems** ("this attacker is Kerberoasting your DC right now"). Different signal types, different response mechanisms, different licenses (EIDP ships in Entra ID P2 / E5; MDI ships in M365 E5 / E5 Security / EMS E5). Both are needed for full identity coverage. |
| **[[Microsoft Defender for Identity]]** | ITDR across on-prem AD + Entra + Okta — behavioral attack detection | EIDP | See above row. |
| **[[Identity Protection]]** (feature note) | Feature-level anchor referenced by M365 E5 / EMS E5 | EIDP | Same capability, different note type. The feature note exists for the license-graph rollups (what's bundled in which SKU); this product note exists for brand-level disambiguation and VAR framing. Both notes can coexist. |
| **[[Microsoft Entra ID P2]]** | The license tier that delivers EIDP | EIDP | P2 is the licensing wrapper. Buying P2 is how you get EIDP. If you just want "Identity Protection capability," quote P2. |
| **Conditional Access** | The enforcement surface that consumes EIDP risk scores | EIDP | [[Conditional Access]] is the policy engine. EIDP provides signals. They are different features within [[Microsoft Entra ID]]. |

**Rule of thumb:** if the customer's question is "how do I respond to a leaked password or impossible-travel sign-in?" they want EIDP. If the question is "how do I detect an attacker moving laterally in my directory?" they want [[Microsoft Defender for Identity|MDI]]. Both answers end in "upgrade to E5" for full coverage.

## Where it surfaces

- **Microsoft Entra admin center → Protection → Identity Protection** — Risky users, Risky sign-ins, Risk detections reports; risk-based Conditional Access policy configuration
- **[[Conditional Access]]** — consumes sign-in risk + user risk as policy conditions (P2 feature)
- **Microsoft Graph API** — risk events available for SIEM ingestion and custom automation
- **[[Microsoft Defender XDR]]** — Entra risk events correlate with endpoint + email + cloud-app alerts in XDR incidents
- **[[Microsoft Sentinel]]** — native Entra ID Protection connector; common custom-detection surface

## Licensing

- **Included in** [[Microsoft Entra ID P2]] — so included in **[[Microsoft 365 E5]]**, **[[Microsoft 365 E7]]**, **[[Enterprise Mobility + Security E5]]**, and **[[Microsoft Defender Suite]]** (when stacked on E3)
- **Not a standalone SKU.** Customers cannot buy EIDP separately; the license path is always via P2 (or a bundle containing P2). Typical E3 customers step up to E5 or add Defender Suite to get EIDP alongside the rest of P2.
- **Limited visibility on P1** — P1 shows Risky Users / Risky Sign-ins reports with **limited information only** (no full risk-event details, no risk-based Conditional Access enforcement). The full feature set requires P2.

## VAR positioning

- **Leading pitch for the Entra ID P1 → P2 step-up.** EIDP is one of three things P2 buys (alongside [[Privileged Identity Management|PIM]] and Access Reviews). The risk-based Conditional Access capability — "block high-risk sign-ins automatically, force password reset on high-risk users" — is the most concrete security story for the $3/user/month P1→P2 delta. Customers who understand the capability usually approve the upgrade; the barrier is explanation, not cost.
- **Don't confuse EIDP and MDI in quotes.** If the customer's identity-security RFP says "behavioral attack detection," they want MDI. If it says "risk-based Conditional Access" or "compromised credential detection," they want EIDP. Quoting the wrong one — or treating them as interchangeable — gets noticed on technical review. Both ship in M365 E5, so E5 customers get both automatically; E3 customers need to understand they're separate purchases on the step-up path.
- **Coverage gap on P1.** Customers who bought Entra ID P1 (or M365 E3 / EMS E3) see Risky Users / Risky Sign-ins dashboards and assume they have EIDP. They don't — P1 shows the dashboards with limited information and can't enforce risk-based Conditional Access. This is a common misread; make it explicit when scoping security posture.
- **The leaked-credentials signal is the highest-value detection.** Microsoft continuously correlates tenant passwords against leaked-credential feeds from breach corpuses, paste sites, and threat intel. When a user's password leaks, EIDP flags the account as high-risk and (with Conditional Access) can force a password reset before the next sign-in. This one detection justifies most EIDP deployments on its own — it catches credential stuffing before Microsoft's login page does.
- **Risk scores fade; plan for it.** Both sign-in and user risk scores decay over time if no new risk events fire. This is deliberate (avoids false-positive persistence) but means "remediate once and forget" doesn't work — customers need documented workflows for when risky users are confirmed compromised vs. dismissed.

## Related

- [[Microsoft Entra ID]] — parent product; EIDP is a capability layer within the P2 tier
- [[Microsoft Entra ID P2]] — the license tier that delivers EIDP
- [[Identity Protection]] — feature-level anchor (used for license-graph rollups)
- [[Conditional Access]] — the enforcement surface consuming EIDP risk scores
- [[Microsoft Defender for Identity]] — on-prem + hybrid identity-threat complement (behavioral attack detection vs EIDP's user-risk scoring)
- [[Microsoft Defender XDR]] — SOC surface where EIDP risk events correlate with endpoint + email + cloud-app alerts

## External links

- [Identity Protection overview (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/id-protection/overview-identity-protection)
- [Risk-based Conditional Access policies (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/id-protection/howto-identity-protection-configure-risk-policies)
- [Identity Protection risk detections reference (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/id-protection/concept-identity-protection-risks)
- [Microsoft Entra plans and pricing](https://www.microsoft.com/security/business/microsoft-entra-pricing)
