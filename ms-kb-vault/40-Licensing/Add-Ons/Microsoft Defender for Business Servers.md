---
type: license
suite: Security
sku-family: Defender for Business
price-usd: 3.00
billing: per-server-per-month
seat-cap: 60
aliases: [MDB Servers, Defender for Business Servers]
prerequisites:
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft Defender for Business]]"
includes-products:
  - "[[Microsoft Defender for Endpoint]]"
compatible-addons:
  - "[[Microsoft Defender for Office 365 Plan 1]]"
  - "[[Microsoft Defender for Office 365 Plan 2|P2]]"
step-up:
  - "[[Microsoft Defender for Endpoint]]"
tags: [license, addon, defender, smb, servers]
url: https://learn.microsoft.com/en-us/defender-business/get-defender-business-servers
---

# Microsoft Defender for Business Servers

> $3 **per server instance** add-on extending [[Microsoft Defender for Business]] / [[Microsoft 365 Business Premium]] coverage to Windows / Linux servers. **Hard cap: 60 server licenses per qualifying tenant.**

**Price:** $3.00 /server/month (billed per OS instance, not per user) — **unchanged in the July 2026 update** (standalone SKU, not part of the M365 suite increase).
**Seat cap:** maximum **60 server licenses** per subscription (Microsoft 365 Business Premium or Defender for Business standalone).
**Prerequisites (any one of):**
- [[Microsoft 365 Business Premium]]
- [[Microsoft Defender for Business]] standalone

**Channels:** CSP/NCE, Web Direct.
**Cross-agreement notes:**
- **Not in Microsoft Product Terms (April 13, 2026)** — Defender for Business Servers is an SMB-tier add-on published only via CSP and Web Direct. Not in EAEASSCE, MPSA, OVOVS, or EES Availability tables. The parent SKUs ([[Microsoft 365 Business Premium]], [[Microsoft Defender for Business]] standalone) are themselves CSP/Web-Direct only.
- **Cross-tenant 300-seat ceiling** on the parent BP/MDB tenant carries through — combined with the 60-server cap on this add-on, the total endpoint count any single SMB tenant can carry under MDB+Servers is capped well below mid-market scale.
**Above 60 servers:** customer must move to enterprise [[Microsoft Defender for Endpoint]] Plan 1 / Plan 2 (per-server pricing model differs).

## VAR positioning

- **Step-up motion:** the **60-server cap is the forcing function**. SMB customers approaching that ceiling on Defender for Business + Servers should be moved to enterprise [[Microsoft Defender for Endpoint]] Plan 2 (no cap, full investigation surface). Watch for customers crossing 40-50 servers — that's the early-warning quote.
- **Common misconception:** customers assume Defender for Business *covers* their servers natively. It does not — Defender for Business protects user endpoints (Windows / Mac / iOS / Android) only. Servers require this separate $3/server/month add-on. Audit any [[Microsoft 365 Business Premium]] deployment for unprotected file servers, RDS hosts, Linux web servers, etc.
- **Competitive vs CrowdStrike Falcon Go / Sophos Intercept X:** for SMBs already on [[Microsoft 365 Business Premium]], Defender for Business + Servers is **integrated** (single Defender admin portal, single tenant identity, included reporting). Per-seat pricing competes with the lowest CrowdStrike SMB tiers; the integration story wins on operational simplicity, not feature depth.
- **Quoting hygiene:** always count *all* server OS instances (including VMs, dev/test, hypervisor management OS — anything running Windows Server or Linux that has a network presence). Customers consistently undercount their server estate.

## Step-up paths

- ⬆ [[Microsoft Defender for Endpoint]] Plan 1 — when customer exceeds 60-server cap or moves off SMB tier
- ⬆ [[Microsoft Defender for Endpoint]] Plan 2 — full investigation surface ([[Automated Investigation and Response|AIR]], advanced hunting, Threat & Vulnerability Management)

## Compatible add-ons

- 🎫 [[Microsoft Defender for Office 365 Plan 1]] / [[Microsoft Defender for Office 365 Plan 2|P2]] — pair email security with endpoint+server coverage

## Bundled in

- ❌ Not bundled in any larger SKU. Always a separate per-server attach.
- (Enterprise customers get equivalent server coverage via [[Microsoft Defender for Endpoint]] Plan 1 / P2 included in [[Microsoft 365 E3|E3]] / [[Microsoft 365 E5|E5]] / [[Microsoft Defender Suite|E5 Security]] — different SKU mechanics.)

## Includes (products)

- [[Microsoft Defender for Endpoint]] capabilities scoped to Windows Server (2012 R2+) and Linux Server (RHEL, Ubuntu, SLES, Debian, CentOS, Oracle, Amazon Linux 2)

## Includes (key features)

- Next-gen antivirus + EDR for server OS
- Attack surface reduction rules for servers
- Network protection / web threat protection
- Centralized management via Defender XDR portal
- Integration with Defender for Business tenant security policies

## Best for

- [[Microsoft 365 Business Premium]] customers with 1-60 file servers, Windows Server file/print, RDS hosts, or small Linux server estates
- SMBs replacing legacy SMB-grade endpoint AV (Symantec, McAfee, Webroot) with a Microsoft-integrated stack

## External links

- [Get Defender for Business Servers (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-business/get-defender-business-servers)
- [Defender for Business FAQ (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-business/mdb-faq)
- [M365 security pricing for SMB (Microsoft)](https://www.microsoft.com/en-us/security/pricing/small-medium-business)
