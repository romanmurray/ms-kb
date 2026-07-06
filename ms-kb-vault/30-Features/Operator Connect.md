---
type: feature
category: voice
in-skus: [Teams-Phone]
aliases: [OC, Microsoft Operator Connect]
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
  - "[[Direct Routing]]"
  - "[[Teams Phone Mobile]]"
tags: [feature, teams, voice, pstn]
url: https://learn.microsoft.com/en-us/microsoftteams/operator-connect-plan
---

# Operator Connect

> Partner-carrier PSTN path for [[Teams Phone]] — the customer's chosen carrier provisions and manages PSTN connectivity through the Microsoft Teams admin center, with no customer-managed SBC. One of three substitutable PSTN delivery paths alongside [[Direct Routing]] and [[Microsoft Calling Plan]]; cloud-PBX features ([[Auto Attendants]], [[Call Queues]], [[Voicemail with transcription]]) behave identically above the dial tone regardless of which path is chosen.

## Provided by

- [[Teams Phone]] — the universal license gate. OC connectivity is delivered by participating carriers through Microsoft's portal-managed integration; customers contract directly with the carrier for PSTN service. No additional Microsoft fee for the path itself.

## Related features

- [[Auto Attendants]] / [[Call Queues]] — cloud-PBX features that consume OC-delivered inbound calls. Configuration is path-agnostic.
- [[Voicemail with transcription]] — terminal route for unanswered OC-delivered calls.
- [[Microsoft Calling Plan]] — Microsoft-as-carrier sibling path; simpler than OC but only available in Microsoft's calling-plan country list.
- [[Direct Routing]] — sibling PSTN path for carriers not participating in the OC program.

## Included in licenses

Operator Connect is enabled by any license that delivers [[Teams Phone]] — there is no separate Microsoft SKU for OC.

- 🎫 [[Teams Phone]] — standalone add-on, $10/user/month
- 🎫 [[Microsoft 365 E5]] — Teams Phone bundled
- 🎫 [[Microsoft 365 E7]] — Teams Phone bundled (via M365 E5)
- 🎫 [[Office 365 E5]] — Teams Phone bundled

⚠ **Carrier participation is the gate — verify at quote time.** OC only works if the customer's carrier (or a carrier the customer is willing to engage) is in the Operator Connect program. The participating-carrier list spans most tier-1 global operators across North America, EMEA, APAC, and LATAM, but coverage varies significantly by country and by enterprise vs SMB segment. **Always confirm the customer's carrier participates in OC for the regions in scope at the time the deal is being quoted** — the directory is updated as carriers join or exit the program, and wrong assumptions about carrier participation are a common source of mid-deal redirects to Direct Routing. The current participating-carrier directory lives at the [Microsoft Cloud Partners Operator Connect page](https://cloudpartners.transform.microsoft.com/practices/microsoft-365-for-operators).

⚠ **Teams Phone Mobile (formerly Operator Connect Mobile) is a distinct sub-program.** Teams Phone Mobile lets a participating mobile carrier integrate the user's SIM-enabled mobile number directly with their Teams identity. **Only available where the customer's mobile carrier is in the Teams Phone Mobile program** — a smaller subset of OC carriers that varies significantly by country. Don't assume OC carrier participation implies Teams Phone Mobile participation; verify separately via the operator directory. See the Teams Phone Mobile feature note for the full scope.

⚠ **Faster deployment than Direct Routing.** OC eliminates the SBC procurement, configuration, and operational burden of DR. For customers whose carrier supports OC, deployment timelines collapse from weeks (DR) to days (OC). This is often the load-bearing reason mid-market organizations pick OC over DR even when their internal telecom team could run an SBC.

## VAR positioning

- **When OC is the right answer.** Customer wants to keep their existing carrier relationship, the carrier is in the OC program for the relevant regions, and the org wants the simplest possible deployment without SBC overhead. This describes most mid-market and many enterprise scenarios. OC is the default recommendation for "we have a carrier we like, we want PSTN on Teams" when carrier participation lines up.
- **When OC is NOT the right answer.** Carrier doesn't participate in OC, regions outside OC carrier coverage, complex routing requirements that exceed OC's portal-driven configuration (cross-PBX coexistence, custom dial-plan logic, media bypass needs). For those, [[Direct Routing]] is the answer.
- **Don't lead with carrier change.** A common misframing is "switch to one of our preferred OC carriers." Most customers won't move carriers just to get OC — they'll pick DR or stay on legacy. Lead with their existing carrier and check OC participation; only suggest carrier change if the customer's current carrier isn't in OC AND they're already considering switching.
- **[[Teams Phone Mobile]] is a tier-1 enterprise pitch.** Useful for orgs with significant mobile workforces in Teams Phone Mobile carrier territory. Don't surface it in mainstream OC conversations — it adds complexity to scoping calls that should stay focused on the desktop/desk-phone deployment. The single-business-number, mobile-and-desk-on-one-identity story is genuinely compelling for sales and field organizations when the carrier coverage exists.

## External links

- [Plan Operator Connect (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/operator-connect-plan)
- [Configure Operator Connect (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/operator-connect-configure)
- [Plan for Teams Phone Mobile (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/operator-connect-mobile-plan)
- [Operator Connect carrier directory (Microsoft Cloud Partners)](https://cloudpartners.transform.microsoft.com/practices/microsoft-365-for-operators)
