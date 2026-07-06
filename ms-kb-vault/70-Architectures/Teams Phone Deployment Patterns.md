---
type: architecture
deployment-model: [cloud, hybrid]
aliases: []
uses-products:
  - "[[Microsoft Teams Phone]]"
  - "[[Microsoft Teams Enterprise]]"
suggested-licenses:
  - "[[Teams Phone]]"
  - "[[Microsoft 365 E5]]"
  - "[[Office 365 E5]]"
tags: [architecture, teams, voice]
url: https://learn.microsoft.com/en-us/microsoftteams/cloud-voice-landing-page
---

# Teams Phone Deployment Patterns

> Four PSTN paths for connecting Teams to the public phone network. Pick by carrier preference, geography, and existing PBX state — then layer the right [[Teams Phone]] add-on or M365/O365 E5 SKU on top.

## Path A — Microsoft Calling Plans

- Microsoft is the carrier
- Best for: simple, all-cloud, Microsoft-supported countries

## Path B — Operator Connect

- Carrier provisions PSTN via Microsoft portal
- Best for: existing carrier relationships, global

## Path C — Direct Routing

- Customer/partner provides SBC + carrier trunk
- Best for: complex routing, legacy PBX coexistence, custom DR

## Path D — Teams Phone Mobile

- Carrier-integrated mobile number = Teams identity
- Best for: heavy mobile users in supported markets

## License building blocks

- 🎫 [[Teams Phone]] ($10/u/mo) — included in [[Microsoft 365 E5]] and [[Office 365 E5]]
- 🎫 Calling Plan (paths A/D)

## External links

- [Teams Phone product page](https://www.microsoft.com/en-us/microsoft-teams/microsoft-teams-phone)
- [Teams Phone licensing](https://learn.microsoft.com/en-us/microsoftteams/teams-add-on-licensing/microsoft-teams-add-on-licensing)
