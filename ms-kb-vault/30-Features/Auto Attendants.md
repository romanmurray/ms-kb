---
type: feature
category: voice
in-skus: [Teams-Phone]
aliases: [Teams Auto Attendant, Microsoft Teams Auto Attendant, AA, IVR menu]
provided-by:
  - "[[Teams Phone]]"
included-in:
  - "[[Teams Phone]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Office 365 E5]]"
related-features:
  - "[[Call Queues]]"
  - "[[Voicemail with transcription]]"
  - "[[Microsoft Calling Plan]]"
  - "[[Operator Connect]]"
  - "[[Direct Routing]]"
tags: [feature, teams, voice]
url: https://learn.microsoft.com/en-us/microsoftteams/create-a-phone-system-auto-attendant
---

# Auto Attendants

> Cloud-hosted IVR menus inside [[Teams Phone]] — multi-level greeting trees, business-hours routing, dial-by-name lookups, and transfer to users, [[Call Queues]], external numbers, or [[Voicemail with transcription]]. Logic lives entirely in the Teams cloud and behaves identically whether the inbound PSTN call arrives via [[Microsoft Calling Plan]], [[Operator Connect]], or [[Direct Routing]] — the AA is provider-agnostic above the dial tone.

## Provided by

- [[Teams Phone]] — the universal provider. Auto Attendant logic is delivered by the Teams Phone cloud-PBX layer regardless of which PSTN connectivity path delivers the inbound call. PSTN paths (Microsoft Calling Plan / Operator Connect / Direct Routing — see Related features below) are dial-tone delivery, not AA delivery; each is one of three substitutable paths and none is universally required.

## Related features

- [[Call Queues]] — sibling routing primitive; AAs commonly hand off to a Call Queue at a menu choice ("press 2 for sales").
- [[Voicemail with transcription]] — common terminal route for after-hours menu paths or unattended options.
- [[Microsoft Calling Plan]] — Microsoft-as-carrier PSTN path; AAs reachable via Calling Plan service numbers.
- [[Operator Connect]] — partner-carrier PSTN via native Teams integration; AAs reachable via numbers provisioned by the carrier portal.
- [[Direct Routing]] — customer-managed-SBC PSTN path; AAs reachable via numbers routed in through the SBC.

## Included in licenses

Any license that delivers [[Teams Phone]] delivers AAs. **Phone numbers and PSTN connectivity are separate purchases** (see Related features above).

- 🎫 [[Teams Phone]] — standalone add-on, $10/user/month
- 🎫 [[Microsoft 365 E5]] — Teams Phone bundled
- 🎫 [[Microsoft 365 E7]] — Teams Phone bundled (via M365 E5)
- 🎫 [[Office 365 E5]] — Teams Phone bundled

⚠ **Resource Account licensing.** Every AA must be associated with a **Microsoft Teams Phone Resource Account** license — the licensing object that holds the AA's phone number and call-flow configuration. Tenants with Teams Phone subscriptions receive a **zero-cost allocation** of Resource Account licenses; if more are needed, **additional Resource Account licenses can be purchased at cost** as paid Resource Account licenses (Microsoft no longer publishes a fixed free-pool ratio in current docs — `learn.microsoft.com/en-us/microsoftteams/manage-resource-accounts`, updated March 2026, frames the allotment as "zero-cost" without specifying a per-seat formula). For typical multi-AA/CQ deployments the zero-cost allocation is sufficient; budget paid Resource Accounts only for very large receptionist trees. **Nested flows are exempt:** AAs or Call Queues that receive calls from another AA/CQ that already answered the call don't consume an additional Resource Account — only the **entry-point** AA/CQ (the one that answers the inbound call directly) does. Relevant when scoping large receptionist trees.

⚠ **Phone number requirement.** A public-facing AA needs at least one phone number to be reachable from the PSTN. Numbers come from a Microsoft Calling Plan service number, an Operator Connect partner, or Direct Routing inbound trunks (see Related features above). AAs without a phone number are valid as internal-only menu trees that other AAs or Call Queues route to — but the receptionist / main-line use case requires PSTN attachment.

⚠ **Agent licensing applies separately downstream.** When an AA hands off to a Call Queue (the canonical pattern), each agent receiving queue calls needs their own Teams Phone entitlement — see Call Queues (related feature) for the agent-license sweep guidance.

## VAR positioning

- **Cloud-PBX replacement headline.** AAs + [[Call Queues]] together are the migration story off legacy on-prem IVR (Cisco UCM IVR, Avaya Aura, Mitel MiVoice). When customers ask "what does Teams Phone replace?" the AA + Queue pair is the concrete answer for receptionist trees, department routing, after-hours handling, and main-line menus. Lead with this in cloud-PBX evaluation conversations, not with raw per-minute pricing.
- **Where AAs are NOT the right tool.** AAs are receptionist-tier IVR — multi-level menus, business hours, transfer-and-route. They are **not a contact center** — no skill-based routing, no agent state management, no quality monitoring, no recorded supervisor coaching, no CRM screen-pop. Customers needing that depth go to [[Dynamics 365 Contact Center]] or third-party (Genesys, Five9, NICE CXone). Misframing AA capability as contact center scope is the most common deal-shaping mistake on Teams Phone calls.
- **Resource Account scoping.** Tenants migrating off legacy with 30+ AAs across departments may outrun the zero-cost allocation, since Microsoft no longer publishes a per-seat ratio for the free pool — paid Resource Accounts are now a real (small) line item for very large receptionist trees. Confirm allotment in M365 admin center early in scoping; nested flows don't multiply the count.

## External links

- [Plan for Teams Auto Attendants and Call Queues (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/plan-auto-attendant-call-queue)
- [Set up an Auto Attendant (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/create-a-phone-system-auto-attendant)
- [Resource accounts for Auto Attendants and Call Queues (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/manage-resource-accounts)
- [Phone number management for Teams Phone (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/manage-phone-numbers-for-your-organization)
