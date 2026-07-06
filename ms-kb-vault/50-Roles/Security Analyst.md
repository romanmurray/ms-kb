---
type: role
aliases: [SOC Analyst]
typical-licenses:
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft Sentinel]]"
  - "[[Microsoft Security Copilot]]"
  - "[[Microsoft Defender XDR]]"
  - "[[Microsoft Agent 365]]"
typical-products:
  - "[[Microsoft Defender XDR]]"
  - "[[Microsoft Sentinel]]"
  - "[[Microsoft Security Copilot]]"
  - "[[Microsoft Defender for AI]]"
  - "[[Microsoft Agent 365]]"
  - "[[Microsoft Defender for Endpoint]]"
  - "[[Microsoft Defender for Office 365]]"
  - "[[Microsoft Defender for Cloud Apps]]"
  - "[[Microsoft Entra Agent ID]]"
tags: [role, persona, security]
url: https://learn.microsoft.com/en-us/defender-xdr/
---

# Security Analyst

> SOC tier-1/2/3 analyst or dedicated threat hunter. Triages alerts, correlates across email/endpoint/identity/cloud, runs investigations, responds to incidents, builds detections. Works shift rotations in larger SOCs; in smaller orgs shares duties with [[IT Administrator]].

## Core needs

- Unified alert queue (XDR)
- SIEM (log retention, correlation, long-range hunting)
- Threat intel + IOC lookup
- AI investigation assistant
- Incident response playbooks + SOAR

## Typical license stack

- 🎫 [[Microsoft 365 E5]] — full [[Microsoft Defender XDR]] (email, endpoint, identity, cloud apps)
- 🎫 [[Microsoft Sentinel]] — consumption-billed per GB ingest (set up data tiering before turning on verbose sources)
- 🎫 [[Microsoft Security Copilot]] — SCU capacity committed in 1-hour increments
- 🎫 [[Microsoft Agent 365]] — when agent identities / agent DLP are in scope (GA'd May 1, 2026)

## Key products

- [[Microsoft Defender XDR]] — correlated incidents across [[Microsoft Defender for Endpoint]], [[Microsoft Defender for Office 365]], Defender for Identity, [[Microsoft Defender for Cloud Apps]]
- [[Microsoft Sentinel]] — SIEM + SOAR, unified with Defender XDR in the Defender portal
- [[Microsoft Security Copilot]] — embedded in Defender, Sentinel, Intune, Entra, Purview for AI-assisted investigation and policy authoring
- [[Microsoft Defender for AI]] — runtime posture + threat detection for AI apps and agents (verify GA scope at quote time)
- [[Microsoft Agent 365]] — secures agent identities ([[Microsoft Entra Agent ID]]), DLP, and compliance for autonomous agents

## Common gotchas

- [[Microsoft Defender for Endpoint]] P2 (not P1) is required for Advanced Hunting across the full dataset. P1 gives reduced telemetry and shorter raw-data retention. E5 ships P2; Business Premium ships MDB (its own thing, NOT MDE P2).
- [[Microsoft Sentinel]] ingest cost is the #1 surprise on the bill. Use Basic Logs, Archive tier, and commitment tiers before enabling high-volume sources (DNS, firewall, Azure Activity).
- [[Microsoft Security Copilot]] SCUs are committed hourly; for bursty SOC workloads, size capacity against peak triage hours rather than average.
- [[Microsoft Defender for AI]] and [[Microsoft Agent 365]] GA posture is evolving — confirm current shipping scope before including in a proposal (Agent 365 + [[Microsoft Entra Agent ID]] both GA'd 2026-05-01; Defender for AI agent-protection surfaces in Defender XDR are preview as of April 2026).
- Defender for Servers (Azure / [[Microsoft Defender for Cloud]]) is separate from Microsoft Defender for Business Servers — different SKUs, different scope.

## Typical industries

- [[Financial Services]], [[Healthcare]], [[Government]], critical infrastructure, tech — anywhere compliance or incident posture drives headcount

## External links

- [Microsoft Defender XDR docs](https://learn.microsoft.com/en-us/defender-xdr/)
- [Microsoft Sentinel docs](https://learn.microsoft.com/en-us/azure/sentinel/)
- [Microsoft Security Copilot](https://learn.microsoft.com/en-us/security-copilot/)
