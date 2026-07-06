---
type: feature
category: voice
aliases: [Calling Plan, Teams Calling Plan, Microsoft Teams Calling Plan, Microsoft as carrier, MCP]
provided-by:
  - "[[Teams Phone]]"
included-in:
  - "[[Teams Phone]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Office 365 E5]]"
related-features:
  - "[[Operator Connect]]"
  - "[[Direct Routing]]"
  - "[[Teams Phone Mobile]]"
  - "[[Auto Attendants]]"
  - "[[Call Queues]]"
  - "[[Voicemail with transcription]]"
tags: [feature, teams, voice, pstn]
url: https://learn.microsoft.com/en-us/microsoftteams/calling-plans-for-office-365
---

# Microsoft Calling Plan

> Microsoft-as-carrier PSTN path for [[Teams Phone]] — Microsoft sources the dial tone, owns the carrier relationship, and delivers minutes as a per-user add-on. One of three substitutable PSTN delivery paths alongside [[Operator Connect]] (partner carrier) and [[Direct Routing]] (BYO carrier + customer SBC); cloud-PBX features ([[Auto Attendants]], [[Call Queues]], [[Voicemail with transcription]]) behave identically above the dial tone regardless of which path is chosen. The simplest of the three paths to deploy — no carrier procurement, no SBC — but constrained to the countries where Microsoft directly sells minutes.

## Provided by

- [[Teams Phone]] — the universal license gate. Calling Plan is purchased on top of Teams Phone (or as a Teams-Phone-with-Calling-Plan bundle SKU); Teams Phone alone provides cloud-PBX features but no PSTN dial tone. Microsoft is the carrier and bills the customer directly for minutes.

## Related features

- [[Operator Connect]] — partner-carrier sibling. OC is the better answer when the customer wants to keep an existing carrier relationship and that carrier is in the OC program.
- [[Direct Routing]] — BYO-SBC sibling. DR is the answer for countries where Calling Plan isn't available, for complex routing, or for customers wanting a non-Microsoft carrier with custom SBC.
- [[Teams Phone Mobile]] — sibling for the mobile-SIM-as-Teams-number scenario; carrier-delivered, parallel to MCP rather than substitutable.
- [[Auto Attendants]] / [[Call Queues]] / [[Voicemail with transcription]] — cloud-PBX features that consume Calling Plan service numbers identically to OC/DR delivery paths.

## Included in licenses

Calling Plan is enabled by any license that delivers [[Teams Phone]], **plus** an attached Calling Plan SKU (or a bundled Teams-Phone-with-Calling-Plan SKU). Teams Phone alone is necessary but not sufficient — the customer must also purchase the calling-minutes layer.

- 🎫 [[Teams Phone]] + standalone Calling Plan add-on (Domestic, International, or Pay-As-You-Go)
- 🎫 **Teams Phone with Calling Plan (Domestic)** — bundle SKU, $17/user/month
- 🎫 **Teams Phone with Calling Plan (Domestic and International)** — bundle SKU, $34/user/month
- 🎫 **Teams Phone with Pay-As-You-Go Calling** — bundle SKU, $13/user/month + per-minute charges
- 🎫 [[Microsoft 365 E5]] / [[Microsoft 365 E7]] / [[Office 365 E5]] — Teams Phone bundled, but Calling Plan is **not** included; attach a Calling Plan add-on or step up to a Teams-Phone-with-Calling-Plan bundle

⚠ **Country availability is the gate — verify per user location.** Microsoft Calling Plan service is only available in a specific list of countries; coverage varies by SKU type (Domestic / International / PAYG) and by country. The Domestic Calling Plan splits into a US/UK/CA-billed version and a non-US/UK/CA version (with separate plans for Mexico). Always confirm Calling Plan availability for each user location at the time the deal is being quoted via [Country and region availability for Audio Conferencing and Calling Plans](https://learn.microsoft.com/en-us/microsoftteams/country-and-region-availability-for-audio-conferencing-and-calling-plans/country-and-region-availability-for-audio-conferencing-and-calling-plans). Calling Plan is the **only** PSTN path that is not globally available — when the country isn't covered, the deal moves to OC or DR.

⚠ **Three plan options.**
- **Domestic Calling Plan** — outbound calls to numbers in the country where the user's Microsoft 365 license is assigned; unlimited inbound minutes; a per-user minute pool that's shared across all users in the same country with the same Calling Plan (e.g., 100 US users with Domestic Plan share 100 × 3,000 = 300,000 outbound minutes/month).
- **International Calling Plan** — domestic + outbound calls to ~196 countries; unlimited inbound; pooled minutes by country, same as Domestic.
- **Pay-As-You-Go Calling Plan** — unlimited inbound; **no included outbound minutes** — every outbound minute is billed via Communication Credits (MOSA) or post-usage billing (MCA / new commerce experience). Three zones: US/PR/UK/CA, EMEA + APAC + ZA + NZ, and Mexico.

⚠ **Pooled-minutes mechanic.** All users in the same country with the same Calling Plan share a country-level minute pool. Pooling is **only available on identical Calling Plans** — Domestic and International plans don't pool together, and zones don't pool across countries. Calls beyond the pool are billed per minute. Practical implication: customers with mixed light + heavy callers in one country see better economics from a uniform Domestic plan + Communication Credits for overage than from mixing PAYG and Domestic.

⚠ **Communication Credits for overage and PAYG (MOSA).** Customers on legacy MOSA agreements need Communication Credits to fund Pay-As-You-Go usage and overage minutes; new-commerce MCA customers can use post-usage billing instead. Provisioning a PAYG plan **without funding** results in users being unable to make outbound calls.

## VAR positioning

- **When MCP is the right answer.** Customer is in a Calling-Plan-supported country, doesn't have a strong existing carrier relationship to preserve, and wants the simplest possible deployment. Lead here for SMB and mid-market customers in NA / UK / EU / ANZ / single-country deployments — the operational simplicity (no carrier contract, no SBC, single Microsoft bill) is real value.
- **When MCP is NOT the right answer.** Country isn't covered → DR (or OC where carrier participates). Customer has a preferred carrier with strong rates → OC if the carrier participates, DR otherwise. Very high call volumes where per-minute rates outrun bundled-minute pricing → DR with a wholesale SIP carrier wins on per-minute economics. Compliance / regulatory mandates that require a specific national carrier → DR.
- **Bundle vs standalone framing.** The Teams-Phone-with-Calling-Plan bundle ($17 Domestic, $34 International, $13 PAYG) is typically simpler to quote than splitting Teams Phone ($10) + standalone Calling Plan attach. Quote the bundle unless the customer already owns Teams Phone seats from a prior M365 E5 deal — then attach standalone Calling Plan to the existing entitlement.
- **Pooling is the cost-efficiency lever for medium-call-volume orgs.** A 100-user customer in the US doesn't need each user to have a 3,000-minute Domestic plan if the org-wide call volume is, say, 80,000 minutes/month — but pooling math means the 300,000-minute pool comfortably covers that without overage. For very-light-calling user populations, PAYG often pencils better; for heavy callers, International. Most mid-market sits firmly in Domestic + Communication Credits territory.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Calling Plan** (this note) | Microsoft as the customer's PSTN carrier; minutes purchased per user | [[Operator Connect]] | OC: customer's chosen partner carrier delivers minutes through MS portal integration. MCP: Microsoft is the carrier directly. Different bills, different provisioning, different country coverage. |
| | | [[Direct Routing]] | DR: customer manages SBC + chooses any SIP carrier; Microsoft only provides the integration. MCP: zero carrier procurement, zero SBC. |
| | | [[Teams Phone Mobile]] | TPM: mobile carrier provisions the user's SIM number into Teams. MCP: Microsoft assigns Calling Plan service numbers to users; the user's existing mobile number is unrelated. |
| | | "Teams Phone" alone | Teams Phone is the cloud-PBX **license**; MCP (or OC, or DR) is the **PSTN dial tone** layered on top. Teams Phone alone gives the customer cloud-PBX without a PSTN connection — internal Teams calls only. |

## External links

- [Microsoft Teams Calling Plans (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/calling-plans-for-office-365)
- [Country and region availability for Audio Conferencing and Calling Plans (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/country-and-region-availability-for-audio-conferencing-and-calling-plans/country-and-region-availability-for-audio-conferencing-and-calling-plans)
- [Set up Microsoft Calling Plans (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/set-up-calling-plans)
- [Communication Credits (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/set-up-communications-credits-for-your-organization)
- [Teams Phone + Calling Plan pricing (Microsoft)](https://www.microsoft.com/microsoft-365/microsoft-teams/voice-calling)
