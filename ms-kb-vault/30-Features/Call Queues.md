---
type: feature
category: voice
in-skus: [Teams-Phone]
aliases: [Teams Call Queue, Microsoft Teams Call Queue, CQ, Hunt group]
provided-by:
  - "[[Teams Phone]]"
included-in:
  - "[[Teams Phone]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Office 365 E5]]"
related-features:
  - "[[Auto Attendants]]"
  - "[[Voicemail with transcription]]"
  - "[[Microsoft Calling Plan]]"
  - "[[Operator Connect]]"
  - "[[Direct Routing]]"
tags: [feature, teams, voice]
url: https://learn.microsoft.com/en-us/microsoftteams/create-a-phone-system-call-queue
---

# Call Queues

> Cloud-hosted inbound call distribution inside [[Teams Phone]] — agent groups, hunt patterns (attendant, serial, round-robin, longest idle), music on hold, overflow and timeout actions, conference-mode connect, and per-agent opt-in/opt-out. Like [[Auto Attendants]], the queue logic lives entirely in the Teams cloud and behaves identically across all three PSTN paths — the queue is provider-agnostic above the dial tone.

## Provided by

- [[Teams Phone]] — the universal provider. Call Queue logic is delivered by the Teams Phone cloud-PBX layer regardless of which PSTN connectivity path delivers the inbound call. PSTN paths (Microsoft Calling Plan / Operator Connect / Direct Routing — see Related features below) are dial-tone delivery, not queue delivery; each is one of three substitutable paths and none is universally required.

## Related features

- [[Auto Attendants]] — the menu primitive that most often fronts a queue. AA menu choice → Call Queue → agent group is the canonical receptionist + department-routing pattern.
- [[Voicemail with transcription]] — common timeout/overflow destination when no agent is available within the wait threshold.
- [[Microsoft Calling Plan]] — Microsoft-as-carrier PSTN path; queues reachable via Calling Plan service numbers.
- [[Operator Connect]] — partner-carrier PSTN via native Teams integration; queues reachable via numbers provisioned by the carrier portal.
- [[Direct Routing]] — customer-managed-SBC PSTN path; queues reachable via numbers routed in through the SBC.

## Included in licenses

Any license that delivers [[Teams Phone]] delivers Call Queues. **Agents in the queue must each hold a Teams Phone entitlement** — see ⚠ Per-agent licensing below.

- 🎫 [[Teams Phone]] — standalone add-on, $10/user/month (per agent + per Resource Account)
- 🎫 [[Microsoft 365 E5]] — Teams Phone bundled
- 🎫 [[Microsoft 365 E7]] — Teams Phone bundled (via M365 E5)
- 🎫 [[Office 365 E5]] — Teams Phone bundled

⚠ **Resource Account licensing.** Every Call Queue must be associated with a **Microsoft Teams Phone Resource Account** license — same as Auto Attendants. Tenants with Teams Phone subscriptions receive a **zero-cost allocation** of Resource Account licenses; **additional Resource Accounts beyond the allocation can be purchased at cost** as paid Resource Account licenses. Microsoft no longer publishes a fixed free-pool ratio in current docs (`learn.microsoft.com/en-us/microsoftteams/manage-resource-accounts`, updated March 2026, frames the allotment as "zero-cost" without specifying a per-seat formula). **Nested flows are exempt:** Call Queues (or AAs) that receive calls from another AA/CQ that already answered the call don't consume an additional Resource Account — only the **entry-point** AA/CQ (the one answering the inbound call directly) does. A receptionist deployment with one AA fronting five queues consumes 6 Resource Accounts; nested overflow queues downstream are free.

⚠ **Per-agent Teams Phone licensing.** Agents who answer queue calls each need their own [[Teams Phone]] entitlement (standalone or bundled via E5). Adding a Teams user to a Call Queue without a Teams Phone license doesn't error at configuration time — the agent is silently skipped by the router and calls never ring through to them. This makes the failure mode genuinely sneaky: queues appear configured, supervisors think coverage is in place, and only call-volume analysis surfaces the gap. Run a license audit on the proposed agent list during scoping; cheap to fix in design, embarrassing to discover in cutover testing.

⚠ **Conference mode is the operationally correct default.** Microsoft offers two queue connect modes — transfer mode (legacy) and conference mode. Conference mode significantly reduces connect time on inbound calls and is **required** if agents need to consult or transfer queue calls (a common operational need). **Transfer mode is on the deprecation runway:** Microsoft has stated transfer mode will be deprecated in the second half of 2026, with the exact retirement date confirmed at least three months in advance. Default to conference mode for all new deployments and migrate any inherited transfer-mode queues; the deprecation makes this guidance time-bound rather than purely preference.

## VAR positioning

- **Cloud-PBX replacement headline.** [[Auto Attendants]] + Call Queues together are the migration story off legacy on-prem hunt groups (Cisco UCM hunt pilots, Avaya Aura skill-based vector directory numbers, Mitel ring groups). When customers describe "we have a sales line that rings four people in order" or "support routes by region with a 60-second timeout," the AA + Queue pair maps directly. Lead with the workflow, not per-minute pricing.
- **Where Call Queues are NOT the right tool.** Call Queues are receptionist + small-team distribution — round-robin, longest-idle, attendant. They are **not a contact center** — no skill-based routing, no agent state management, no quality monitoring, no recorded supervisor coaching, no CRM screen-pop, no real-time supervisor barge/whisper at the platform level, no historical reporting beyond Teams admin center call analytics. Customers running 20+ agents with SLA-bound metrics go to [[Dynamics 365 Contact Center]] or third-party (Genesys, Five9, NICE CXone). The line is roughly "if the customer says ACD or WFM, it's contact center; if they say hunt group, it's Call Queue."
- **Supervisor capabilities require Teams Premium.** The Queues app in Microsoft Teams — which surfaces supervisor monitor / whisper / barge / takeover for Call Queues — is gated behind an additional [[Teams Premium]] license per authorized user, on top of Teams Phone. If the deployment includes supervisors with live-monitoring needs, scope a Teams Premium attach for those seats. Without Teams Premium, supervisors can configure queues and view post-call analytics but can't intervene on live calls.
- **Agent license sweep.** When scoping a Call Queue deployment, run a license audit on the proposed agent list — any agent on E3 without Teams Phone needs the add-on attached or a step-up to E5. The silent-skip behavior makes this audit non-optional.

## External links

- [Plan for Teams Auto Attendants and Call Queues (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/plan-auto-attendant-call-queue)
- [Create a Call Queue (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/create-a-phone-system-call-queue)
- [Resource accounts for Auto Attendants and Call Queues (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/manage-resource-accounts)
- [Conference mode for Call Queues (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/here-s-what-you-need-to-know-about-teams-call-queues)
- [Queues app in Microsoft Teams (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/queues-app)
