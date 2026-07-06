---
type: product
suite: M365
category: voice
pillars: [Office-365]
deployment-model: [cloud]
in-skus: [M365-A5]
aliases: [Phone System, Teams Phone System, Teams calling, Microsoft Teams calling]
part-of:
  - "[[Microsoft Teams]]"
provides:
  - "[[Auto Attendants]]"
  - "[[Call Queues]]"
  - "[[Voicemail with transcription]]"
  - "[[Direct Routing]]"
  - "[[Operator Connect]]"
included-in:
  - "[[Teams Phone]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Office 365 E5]]"
related:
  - "[[Teams Premium]]"
  - "[[Microsoft Teams Rooms Pro]]"
  - "[[Microsoft Teams]]"
  - "[[Microsoft Teams Rooms Basic]]"
  - "[[Dynamics 365 Contact Center]]"
tags: [product, m365, voice, teams]
url: https://learn.microsoft.com/en-us/microsoftteams/what-is-phone-system-in-office-365
---

# Microsoft Teams Phone

> Microsoft's cloud PBX delivered through [[Microsoft Teams]] — provides extension dialing, presence-aware call routing, [[Auto Attendants]], [[Call Queues]], [[Voicemail with transcription]], caller ID, and emergency (e911) routing. PSTN connectivity is decoupled into three substitutable delivery paths: Microsoft Calling Plan (Microsoft as carrier), [[Operator Connect]] (partner carrier via portal), and [[Direct Routing]] (BYO carrier via SBC).

## What it is

Cloud PBX inside Teams. Replaces traditional on-prem PBX systems (Cisco UCM, Avaya Aura, Mitel MiVoice) with a Microsoft-hosted call control plane. Phone numbers, dial plans, and call routing are configured in the Teams admin center and applied to users with a Teams Phone license. PSTN dial tone is a separate purchase — Teams Phone alone is **cloud PBX without dial tone**, which is the most common quoting mistake on Teams Phone deals.

The product was branded **Phone System** prior to 2022, when Microsoft consolidated naming under Teams Phone. Both terms still appear in older documentation and customer artifacts.

## Part of

- ⬆ Surface: [[Microsoft Teams]] — Teams Phone is delivered through the Teams app on desktop, mobile, and certified room/desk hardware.

## Provides these features

- [[Auto Attendants]] — multi-level IVR menus with business-hours routing
- [[Call Queues]] — agent-group call distribution with conference-mode connect
- [[Voicemail with transcription]] — Cloud Voicemail with multi-language transcription
- [[Direct Routing]] — BYO carrier PSTN path via customer-managed SBC
- [[Operator Connect]] — partner-carrier PSTN path via Microsoft portal integration
- Cloud PBX core: extension dialing, presence-aware routing, caller ID, emergency (e911) routing, busy-on-busy, simultaneous ring
- Native PSTN integration with Calling Plans (Microsoft as carrier) where available

## Included in licenses

- 🎫 [[Teams Phone]] — standalone add-on license, $10/user/month
- 🎫 [[Microsoft 365 E5]] — Teams Phone bundled in the suite
- 🎫 [[Microsoft 365 E7]] — Teams Phone bundled (via M365 E5)
- 🎫 [[Office 365 E5]] — Teams Phone bundled in the suite

## Common add-ons

- 🎫 Microsoft Calling Plan (Domestic / International) — Microsoft as the PSTN carrier in supported countries
- 🎫 [[Teams Premium]] — required for Queues app supervisor capabilities (monitor / whisper / barge / takeover)
- 🎫 [[Microsoft Teams Rooms Pro]] — bundles Teams Phone Standard for the room device, enabling room-as-a-phone scenarios

## Integrates with

- [[Microsoft Teams]] — Teams Phone surfaces in the Teams calling tab on desktop, mobile, and certified hardware
- [[Microsoft Teams Rooms Pro]] — certified Pro room devices bundle [[Teams Phone]], letting the room place and answer PSTN calls as a full phone endpoint
- [[Microsoft Teams Rooms Basic]] — Basic room devices do not include Teams Phone; PSTN calling from the room requires an MTR Pro upgrade or a separately-licensed Teams Phone room account
- [[Teams Premium]] — gates the Queues app supervisor capabilities (monitor / whisper / barge / takeover) that ride on top of baseline Call Queues
- Exchange Online — voicemail messages route to the user's mailbox; calendar integration drives presence-aware call routing
- Microsoft Entra ID — user identity and admin scoping for Teams admin center
- [[Dynamics 365 Contact Center]] — for orgs needing contact-center-grade routing beyond Call Queues' receptionist-tier capability

## Talking points

- **Teams Phone Standard is cloud PBX only — no dial tone.** Customers need Calling Plan, Operator Connect, OR Direct Routing in addition. This is the most common deal-shaping mistake.
- **Three PSTN paths are mutually substitutable.** Call routing logic, Auto Attendants, Call Queues, and Voicemail behave identically across paths. Path choice is operational (carrier preference, region availability, in-house telecom skill), not feature-driven.
- **Phone System is the legacy name.** Older procurement artifacts and Microsoft documentation may still reference "Phone System" — same product. Aliases on this note resolve back-references to either name.
- **E5 customers already have Teams Phone.** When E5 customers ask about Teams Phone, the entitlement is already there — only quote PSTN connectivity (Calling Plan, OC, or DR).
- **Resource Accounts gate Auto Attendants and Call Queues.** Free SKU but admin-provisioned. Scope Resource Account headroom in deployment plans (see [[Auto Attendants]] and [[Call Queues]] for detail).

## External links

- [What is Teams Phone? (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/what-is-phone-system-in-office-365)
- [Teams Phone licensing (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/teams-add-on-licensing/microsoft-teams-add-on-licensing)
- [Teams Phone product page](https://www.microsoft.com/en-us/microsoft-teams/microsoft-teams-phone)
- [Plan Teams Phone deployment (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/cloud-voice-landing-page)
