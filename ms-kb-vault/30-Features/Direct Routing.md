---
type: feature
category: voice
in-skus: [Teams-Phone]
aliases: [Teams Direct Routing, Microsoft Teams Direct Routing, BYO carrier, BYOC, SBC routing]
provided-by:
  - "[[Teams Phone]]"
included-in:
  - "[[Teams Phone]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Office 365 E5]]"
related-features:
  - "[[Auto Attendants]]"
  - "[[Call Queues]]"
  - "[[Voicemail with transcription]]"
  - "[[Microsoft Calling Plan]]"
  - "[[Operator Connect]]"
tags: [feature, teams, voice, pstn]
url: https://learn.microsoft.com/en-us/microsoftteams/direct-routing-landing-page
---

# Direct Routing

> Bring-your-own-carrier PSTN path for [[Teams Phone]] — customer (or partner) operates a Microsoft-certified Session Border Controller (SBC) that connects Teams Phone to any approved SIP carrier. One of three substitutable PSTN delivery paths alongside [[Operator Connect]] and [[Microsoft Calling Plan]]; the cloud-PBX layer ([[Auto Attendants]], [[Call Queues]], [[Voicemail with transcription]]) is identical above the dial tone regardless of which path is chosen.

## Provided by

- [[Teams Phone]] — the universal license gate for Direct Routing. The DR connectivity itself is delivered by customer-managed SBC infrastructure plus a carrier SIP trunk; Microsoft's contribution is the Teams Phone integration that accepts SBC-routed traffic. No additional Microsoft fee for the path itself — cost is SBC (hardware or cloud) plus carrier trunk pricing.

## Related features

- [[Auto Attendants]] / [[Call Queues]] — cloud-PBX features that consume DR-delivered inbound calls. Same configuration regardless of PSTN path.
- [[Voicemail with transcription]] — terminal route for unanswered DR-delivered calls.
- [[Microsoft Calling Plan]] — Microsoft-as-carrier sibling path; the simplest answer when Calling Plan is available in-country and the customer doesn't want a carrier or SBC project.
- [[Operator Connect]] — sibling PSTN path. OC is "Direct Routing without the SBC" when your carrier participates in the OC program.

## Included in licenses

Direct Routing is enabled by any license that delivers [[Teams Phone]] — there is no separate Microsoft SKU for DR.

- 🎫 [[Teams Phone]] — standalone add-on, $10/user/month
- 🎫 [[Microsoft 365 E5]] — Teams Phone bundled
- 🎫 [[Microsoft 365 E7]] — Teams Phone bundled (via M365 E5)
- 🎫 [[Office 365 E5]] — Teams Phone bundled

⚠ **Customer-side infrastructure is the real cost.** Direct Routing requires a Microsoft-certified SBC, deployed on-prem, in a customer's cloud subscription, or as a managed service through a partner. The SBC handles SIP signaling, media transcoding, and security between Teams and the carrier. Plus a SIP trunk from a carrier of the customer's choice (any SIP-capable carrier — DR is carrier-agnostic). Total monthly cost depends on call volume and SBC sizing; for mid-market deployments, expect $500–5,000/month for SBC + trunk on top of Teams Phone licensing.

⚠ **Certified SBC vendor list (verify at quote time).** Microsoft's `direct-routing-border-controllers` page (updated Feb 2026) lists ~25 certified vendors; the list shifts as firmware versions are revalidated. Major enterprise vendors: **AudioCodes** (Mediant series), **Ribbon Communications** (SBC 1000/2000/5400/7000, SWe, Edge 8000), **Oracle** (Acme Packet AP series, VME), **Cisco** (CUBE on ISR/ASR/Catalyst 8000), **Avaya** (ASBCE), **TE-SYSTEMS** (anynode), **Mitel** (Unify OpenScape SBC), **Nokia**, **Italtel**, **Ericsson** (vSBC), **Metaswitch** (Perimeta). Smaller specialist vendors include Thinktel, ULTATEL, Sansay, Enghouse (Dialogic BorderNet), Patton, M5 Technologies, Ekinops, Frafos, Telnyx, Vodia, Brekeke, Nextgen, Cataleya, 46 Labs, Nuera. **Microsoft is not currently accepting new certification nominations** — the certified list is closed to new vendors at this writing. Always verify the customer's exact SBC model + firmware against the live list before quoting; non-certified SBCs make the deployment unsupported by Microsoft.

⚠ **Operational complexity vs Operator Connect.** DR requires telecom expertise — SBC config, dial-plan management, codec selection, failover design. Organizations without in-house telecom skill often outsource SBC operations to a partner managed service. Operator Connect collapses most of this into a portal-driven setup if the customer's carrier is in the OC program; DR remains the right answer when the carrier isn't an OC participant or when complex routing requirements (cross-PBX coexistence, custom DID handling, media bypass needs) outrun OC's capabilities.

⚠ **Local Media Optimization and media bypass.** For multi-site deployments with local SBCs, DR supports Media Bypass (media flows directly between Teams client and SBC, skipping Microsoft's media processors) and Local Media Optimization (regional routing for branch offices). Both reduce latency and bandwidth on inter-site calls but require careful network design. Don't promise these features in scoping conversations without an SBC architect's review.

## VAR positioning

- **When DR is the right answer.** Existing carrier contracts the customer wants to preserve, regions where Calling Plan and OC aren't available, complex dial-plan or routing requirements (legacy PBX coexistence, contact-center handoff, branch-office routing), and customers with mature telecom operations teams. DR is also the migration bridge for cutover from legacy PBX where the org wants to keep the SBC layer they already own.
- **When DR is NOT the right answer.** Organizations without telecom expertise should look at OC first — DR's operational overhead is a real cost. Small/mid-market customers in countries with broad Calling Plan coverage often find Calling Plan simpler at low call volume even at higher per-minute pricing. Don't quote DR as a default for "we want PSTN on Teams" without surfacing the SBC operational ask.
- **Carrier consolidation play.** DR is the lever for the "rip out the old PBX AND consolidate carriers" pitch — replace on-prem PBX with Teams Phone, replace per-site SIP trunks with a centralized SBC + national carrier trunk. The deal-size ramp is substantial. Lead with the consolidation story, not the per-minute math.

## External links

- [Direct Routing landing page (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/direct-routing-landing-page)
- [Plan Direct Routing (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/direct-routing-plan)
- [Certified SBCs for Direct Routing (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/direct-routing-border-controllers)
- [Local Media Optimization (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/direct-routing-media-optimization)
