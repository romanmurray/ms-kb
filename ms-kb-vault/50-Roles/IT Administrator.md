---
type: role
aliases: [IT Admin, Sysadmin]
typical-licenses:
  - "[[Microsoft 365 E5]]"
  - "[[Intune Suite]]"
  - "[[Entra Suite]]"
  - "[[Microsoft 365 Copilot]]"
  - "[[Microsoft Defender XDR]]"
  - "[[Microsoft Purview]]"
  - "[[Entra Internet Access]]"
  - "[[Entra Private Access]]"
  - "[[Microsoft Entra Verified ID]]"
typical-products:
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Intune]]"
  - "[[Microsoft Defender XDR]]"
  - "[[Microsoft Sentinel]]"
  - "[[Microsoft Security Copilot]]"
  - "[[Azure Arc]]"
tags: [role, persona, it]
url: https://learn.microsoft.com/en-us/microsoft-365/admin/
---

# IT Administrator

> Runs identity, endpoints, tenant configuration, and first-line incident response for the M365/Azure/Dynamics estate. Admin-portal power user; PowerShell + Graph fluent; manages Conditional Access, Intune policies, DLP, license assignment. In smaller orgs also wears the SOC hat.

## Core needs

- Centralized identity + MFA + Conditional Access
- Endpoint MDM/MAM across Windows/Mac/iOS/Android
- Threat detection and response (email, endpoint, identity)
- Licensing and cost visibility
- Automation (Graph, PowerShell, entitlement management)

## Typical license stack

- 🎫 [[Microsoft 365 E5]] — full [[Microsoft Defender XDR]] + [[Microsoft Purview]] + Entra ID P2
- 🎫 [[Intune Suite]] — Remote Help, Endpoint Privilege Management, Advanced Analytics, Enterprise App Management
- 🎫 [[Entra Suite]] — ID Governance + [[Entra Internet Access]] + [[Entra Private Access]] + [[Microsoft Entra Verified ID]]
- 🎫 [[Microsoft 365 Copilot]] — admin Copilots in Intune, Entra, Security, Teams portals

## Key products

- [[Microsoft Entra ID]] — identity, Conditional Access, Privileged Identity Management
- [[Microsoft Intune]] — device and app management
- [[Microsoft Defender XDR]] — unified email/endpoint/identity/cloud-app alert queue
- [[Microsoft Sentinel]] — SIEM and SOAR (now in the Defender portal)
- [[Microsoft Security Copilot]] — SCU-based AI for triage, investigation, policy authoring
- [[Azure Arc]] — hybrid / multi-cloud server and Kubernetes management

## Common gotchas

- Entra ID P2 (Privileged Identity Management, Identity Protection) ships in [[Microsoft 365 E5]] but NOT in E3 + [[Microsoft Defender Suite]]. Verify before promising PIM on a non-E5 path.
- [[Intune Suite]] is an ADD-ON to [[Microsoft Intune]] — E5 includes the base service, not Suite. Remote Help, EPM, Enterprise App Management all require the Suite add-on.
- [[Microsoft Security Copilot]] is consumption-billed via Security Compute Units (SCUs) committed in 1-hour increments — verify GA-current pricing before quoting.
- Defender for Servers (Plan 1/2) is an Azure / [[Microsoft Defender for Cloud]] SKU, separate from Microsoft Defender for Business Servers. Don't conflate on a quote.
- Conditional Access policies drive most access-control logic; exclusions must be granted via Entra groups, not per-user — otherwise Admin-center sprawl becomes unmanageable.

## Typical industries

- All (highest license density in [[Financial Services]], [[Healthcare]], [[Government]], regulated enterprises)

## External links

- [Microsoft 365 admin center docs](https://learn.microsoft.com/en-us/microsoft-365/admin/)
- [Microsoft Intune docs](https://learn.microsoft.com/en-us/mem/intune/)
- [Microsoft Entra docs](https://learn.microsoft.com/en-us/entra/)
