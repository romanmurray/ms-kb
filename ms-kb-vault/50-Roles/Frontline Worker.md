---
type: role
aliases: [Deskless Worker, Shift Worker, FLW]
typical-licenses:
  - "[[Microsoft 365 F1]]"
  - "[[Microsoft 365 F3]]"
  - "[[Microsoft 365 Copilot Chat]]"
typical-products:
  - "[[Microsoft Teams]]"
  - "[[Viva Connections]]"
  - "[[SharePoint Online]]"
  - "[[Microsoft Intune]]"
tags: [role, persona, frontline]
url: https://www.microsoft.com/en-us/microsoft-365/enterprise/frontline
---

# Frontline Worker

> Shift-based, customer- or product-facing, often deskless. Store associate, factory operator, nurse, field tech, hospitality staff, warehouse picker. Shared devices (iPads, ruggedized handhelds), little desk time, minimal email, heavy on chat + schedule + checklists.

## Core needs

- Shift schedule + swap requests
- Team chat + broadcast channels
- Task / checklist execution
- Shared-device sign-in with fast user switching
- Company intranet and policy lookup

## Typical license stack

- 🎫 [[Microsoft 365 F1]] — Teams + SharePoint (read-only for most sites); no mailbox, no OneDrive
- 🎫 [[Microsoft 365 F3]] — F1 + 2GB mailbox + 2GB OneDrive + Office web; the default FLW SKU when email matters
- 🎫 [[Microsoft 365 Copilot Chat]] — PAYG per-message; rarely quoted for FLW unless agent-backed workflows (kiosk-style) are in scope

## Key products

- [[Microsoft Teams]] — Walkie Talkie, Shifts, Tasks by Planner, Approvals
- [[Viva Connections]] — company news feed surfaced in the Teams mobile app
- [[SharePoint Online]] — policy library (read-only for F1)
- [[Microsoft Intune]] — shared-device mode, managed home screen, app protection

## Common gotchas

- F1 has NO mailbox. Users sign in with a UPN but cannot send/receive email. Distribution-list membership still routes into Teams, so comms don't break — but expectations around "email to everyone" must be reset.
- F1 and F3 are qualification-gated — Microsoft limits them to users whose job is frontline by definition. Mixing F1 on shared devices with E3 on an office-worker account needs careful Intune app-protection scoping.
- Teams shared-device mode requires Android Enterprise dedicated mode or iOS Supervised enrollment through [[Microsoft Intune]] — BYOD flows don't work cleanly.
- [[Microsoft 365 Copilot]] ($30/u/mo add-on) is NOT licensable on F1/F3 — only [[Microsoft 365 Copilot Chat]] PAYG is available.
- F3 OneDrive quota is 2GB, not 1TB. Users cannot treat it as a document backup.

## Typical industries

- [[Retail]] / [[Manufacturing]] / [[Healthcare]] (deskless clinical) / hospitality / field service

## External links

- [Microsoft 365 for frontline workers](https://www.microsoft.com/en-us/microsoft-365/enterprise/frontline)
- [Frontline service plan comparison](https://learn.microsoft.com/en-us/microsoft-365/frontline/flw-licensing-options)
- [Teams shared-device mode](https://learn.microsoft.com/en-us/microsoftteams/platform/concepts/shared-device-mode)
