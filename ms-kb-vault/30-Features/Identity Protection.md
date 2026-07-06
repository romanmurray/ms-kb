---
type: feature
category: identity
in-skus: [Entra-ID-P2, Entra-Suite, M365-E5, M365-E7]
aliases: [Risky Sign-ins, Risky Users, Entra ID Protection, IDP]
provided-by:
  - "[[Microsoft Entra ID]]"
included-in:
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Enterprise Mobility + Security E5]]"
  - "[[Microsoft Entra Suite]]"
related-features:
  - "[[Conditional Access]]"
  - "[[Privileged Identity Management]]"
tags: [feature, identity, security]
url: https://learn.microsoft.com/en-us/entra/id-protection/overview-identity-protection
---

# Identity Protection

> **Risk-signal source for Entra ID.** Detects risky users (impossible travel, leaked credentials, anomalous activity, threat-intelligence matches) and risky sign-ins (atypical location, unfamiliar properties, malware-linked IP, password spray). The signals feed [[Conditional Access]] policies that block, MFA-prompt, or password-reset on risk. Requires [[Microsoft Entra ID]] P2 — the most common reason customers step from P1 to P2.

## What it does

Identity Protection runs continuously against Entra ID sign-in and user telemetry, scoring **user-level risk** (cumulative — does this account look compromised?) and **sign-in-level risk** (per-event — does this specific sign-in look suspicious?). Signals are surfaced in three ways:

- **Conditional Access integration** — *risk-based* CA policies consume User risk + Sign-in risk as conditions. Most-common pattern: *high sign-in risk → require MFA; high user risk → require password change.* This is what closes the loop between detection and response.
- **Risky users / risky sign-ins reports** — admin views in `entra.microsoft.com` for triage, investigation, and manual remediation
- **Defender XDR + Sentinel signal flow** — Identity Protection alerts feed [[Microsoft Defender XDR]] incidents and [[Microsoft Sentinel]] hunting

### Risk signal types

- **Leaked credentials** — Microsoft's threat intelligence found this credential pair in a public dump
- **Password spray + brute force** — directory-wide patterns
- **Impossible travel + atypical location** — geo-improbability + unfamiliar geo
- **Anonymous IP / Tor / known malicious IPs** — threat-intel-tagged sources
- **Anomalous tokens / token theft indicators** — replay, suspicious mid-session activity
- **Microsoft Defender XDR signals** — cross-product correlation lifts XDR-side signals into IDP risk

## IDP vs Conditional Access vs PIM

The three Entra ID security primitives customers regularly conflate:

| | What it is | License |
|---|---|---|
| **Identity Protection** (this note) | The *risk signal source* — detects risky users + sign-ins | Entra ID P2 |
| **[[Conditional Access]]** | The *policy engine* — evaluates conditions and grants / blocks / MFAs access | Entra ID P1 (P2 to use risk signals) |
| **[[Privileged Identity Management]]** | *Just-in-time admin elevation* — different problem entirely (privileged-role activation) | Entra ID P2 |

Rule: IDP detects risk. CA acts on risk. PIM is about admin-role elevation, not risk.

## Talking points

- **Requires Entra ID P2** — the single most common reason customers step from P1 to P2. Half of P1-only customers are leaving the risk-based-CA capability on the table
- **Risk-based CA is the value lock-in** — IDP without CA integration is just a report; with CA it's automated response
- **Signals feed [[Microsoft Defender XDR]] + [[Microsoft Sentinel]]** — the SOC sees IDP risk alongside endpoint, email, and SaaS signals
- **In Entra Suite via P2 use rights** — [[Microsoft Entra Suite]] customers automatically have IDP via the bundled P2 entitlement

## Provided by

- [[Microsoft Entra ID]] P2

## Related features

- [[Conditional Access]] (risk-based CA consumes IDP signals)
- [[Privileged Identity Management]] (different problem — admin-role elevation, not risk detection)

## Included in licenses

- 🎫 [[Microsoft 365 E5]] (via Entra ID P2)
- 🎫 [[Microsoft 365 E7]]
- 🎫 [[Enterprise Mobility + Security E5]]
- 🎫 [[Microsoft Entra Suite]] (via bundled P2 use rights)

## External links

- [Identity Protection overview (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/id-protection/overview-identity-protection)
- [What is risk in Identity Protection (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/id-protection/concept-identity-protection-risks)
