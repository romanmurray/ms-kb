---
type: architecture
deployment-model: [hybrid]
aliases: [Entra Connect, Azure AD Connect]
uses-products:
  - "[[Microsoft Entra ID]]"
  - "[[Active Directory]]"
  - "[[Microsoft Defender for Identity]]"
suggested-licenses:
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Enterprise Mobility + Security E5]]"
  - "[[Microsoft Defender for Identity]]"
tags: [architecture, identity]
url: https://learn.microsoft.com/en-us/entra/identity/hybrid/
---

# Hybrid Identity with Entra Connect

> Sync on-prem [[Active Directory]] to [[Microsoft Entra ID]]. Three sign-in options; pick by infrastructure constraints, then plan the path off federation.

## Sign-in options

- **Password Hash Sync (PHS):** Microsoft-recommended default. Hashes-of-hashes sync to Entra; sign-in fully cloud. Lowest operational footprint, survives on-prem outages.
- **Pass-through Authentication (PTA):** validates against on-prem in real time via lightweight agent. Use when policy forbids hash sync.
- **Federation (ADFS):** legacy. Migrate to PHS or PTA — every new ADFS deployment is technical debt.

## Components

- **Entra Connect Sync** — full-featured sync engine, single-forest default
- **Entra Cloud Sync** — lightweight agent, multi-forest support, no SQL dependency. Microsoft's go-forward sync product
- **Seamless SSO** — silent kerberos-style sign-in for domain-joined devices
- [[Microsoft Defender for Identity]] — sensor on domain controllers; detects on-prem identity attacks (Pass-the-Hash, Golden Ticket, etc.)

## Pillars

- **Sync:** Entra Connect Sync or Cloud Sync from on-prem AD
- **Authenticate:** PHS / PTA / federation
- **Protect on-prem:** [[Microsoft Defender for Identity]] sensors
- **Protect cloud:** [[Conditional Access]] + [[Identity Protection]] gating Entra sign-ins
- **Govern:** [[Privileged Identity Management]] for tier-0 admin accounts

## Suggested licensing

- 🎫 [[Microsoft 365 Business Premium]] (SMB, ≤300 seats) — includes Entra ID P1 + Defender for Business
- 🎫 [[Microsoft 365 E3]] + [[Enterprise Mobility + Security E5]] for [[Microsoft Defender for Identity]] add-on
- 🎫 [[Microsoft 365 E5]] — bundles MDI + Conditional Access + Identity Protection at the top tier

Entra Connect Sync and Cloud Sync are free with any Entra ID tenant; the licensing decision is about what you protect the hybrid identity *with*, not the sync itself.

## External links

- [Hybrid identity overview](https://learn.microsoft.com/en-us/entra/identity/hybrid/)
- [Choose the right authentication method](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/choose-ad-authn)
- [Entra Cloud Sync vs Connect Sync](https://learn.microsoft.com/en-us/entra/identity/hybrid/cloud-sync/what-is-cloud-sync)
