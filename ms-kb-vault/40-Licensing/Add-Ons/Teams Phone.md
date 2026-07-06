---
type: license
suite: M365
sku-family: Voice
price-usd: 10.00
billing: per-user-per-month
aliases: [Teams Phone Standard, Teams Phone license]
prerequisites:
  - "[[Office 365 E1]]"
  - "[[Office 365 E3]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 Business Standard]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 F1]]"
  - "[[Microsoft 365 F3]]"
includes-features:
  - "[[Auto Attendants]]"
  - "[[Call Queues]]"
  - "[[Voicemail with transcription]]"
  - "[[Direct Routing]]"
  - "[[Operator Connect]]"
compatible-addons:
  - "[[Teams Premium]]"
step-up:
  - "[[Office 365 E5]]"
  - "[[Microsoft 365 E5]]"
tags: [license, addon, teams, voice]
url: https://www.microsoft.com/en-us/microsoft-teams/microsoft-teams-phone
---

# Teams Phone (license)

> Cloud PBX inside [[Microsoft Teams]] for $10/user/month. Bring-your-own-carrier ([[Direct Routing]] / [[Operator Connect]]) or attach a Calling Plan. Bundled in [[Microsoft 365 E5]] and [[Office 365 E5]].

**Price:** $10.00 /user/month (Phone Standard) — raised from $8 on **April 1, 2025** for commercial customers. **Unchanged in the July 2026 update** (the July 2026 M365 suite increase did not apply to standalone Teams SKUs). Government / EDU / Nonprofit customers saw a separate +10% increase on July 1, 2025.
**Prerequisites:** Any paid [[Microsoft Teams]] entitlement that doesn't already bundle Teams Phone — Teams Essentials with Microsoft Entra ID, [[Microsoft 365 Business Basic|Business Basic]] / Standard / Premium, [[Microsoft 365 E3|M365 E3]] (with or without Teams + Teams Enterprise), [[Office 365 E1|O365 E1]] / E3 (with or without Teams + Teams Enterprise), [[Microsoft 365 F1|F1]] / [[Microsoft 365 F3|F3]] / Office 365 F3, M365 A3, M365 G3. **M365 E5 / O365 E5 / M365 E7 already include Teams Phone Standard** — no separate attach needed (those customers only need to quote Microsoft Calling Plans for PSTN dial tone).
**Channels:** CSP/NCE, MPSA, EA (+EAS, SCE), MCA-E, OVOVS (Non-Organization Wide), EES (academic — Student Offering), Web Direct. **Full breadth across all five Product Terms agreement families** in the April 13, 2026 publish — one of the few add-on SKUs with universal channel coverage.
**Cross-agreement notes:** Tagged "Additional Product" in EAEASSCE / MCA, USGCC-tagged variant available; "Non-Organization Wide" in OVOVS (Open Value / Open Value Subscription); "Student Offering" in EES (academic). **Frontline variant** — "Microsoft Teams Phone Standard for Frontline Workers (User SL)" — published as a separate SKU across CSP/NCE, MPSA, EAEASSCE, MCA, OVOVS, EES for customers attaching to M365 F1 / F3 or Office 365 F3 (10.9" device or shared primary work device eligibility test). **Bundle variant** — "Microsoft Teams Phone with Calling Plan (User SL)" — published across the same channel breadth as a single-SKU bundle of Teams Phone Standard + a Microsoft Calling Plan. **Bundled-in detection:** Office 365 E5 and Microsoft 365 E5 both include Teams Phone Standard at no additional cost; Microsoft 365 E7 inherits via M365 E5.

## VAR positioning

- **Step-up motion:** customers on [[Microsoft 365 E3|E3]] or below who add Teams Phone often eventually consolidate to [[Microsoft 365 E5]] (bundles Teams Phone + Power BI Pro + Defender XDR + Purview). Once Teams Phone is established as the PBX, the E5 step-up is easier — the voice migration risk has already been absorbed.
- **Common misconception:** Teams Phone Standard ($10) is **cloud PBX only** — no actual PSTN dial tone. Customers need either (a) [[Direct Routing]] via existing SIP carrier, (b) [[Operator Connect]] partner (Verizon, AT&T, BT, etc.), or (c) Microsoft Calling Plan add-on (~$7-24/u/mo depending on region; PAYG starts at ~$2-3 + per-minute charges). Quoting Teams Phone alone without a PSTN strategy is a common deal-breaker discovered in deployment.
- **Competitive vs RingCentral / Zoom Phone / 8x8:** the strongest Teams Phone displacement story is **carrier consolidation + PBX retirement** — replace on-prem (Cisco UCM, Avaya, Mitel) AND existing SIP/SBC infrastructure with Operator Connect. Native Teams integration (presence, escalation from chat, meeting voice handoff) is the second pillar. Don't lead with price; lead with workflow integration.
- **Already-bundled check:** [[Office 365 E5]] and [[Microsoft 365 E5]] both include Teams Phone (no Calling Plan). [[Microsoft 365 E7]] also includes it via E5. For E5 customers asking about Teams Phone, only quote Calling Plans.

## Step-up paths

- ⬆ [[Office 365 E5]] — bundles Teams Phone + premium Purview + Defender for O365 P2
- ⬆ [[Microsoft 365 E5]] — adds EMS E5 + Windows + full Defender XDR on top

## Compatible add-ons

- 🎫 Microsoft Calling Plan (Domestic / International) — per-user PSTN dial-tone via Microsoft as carrier
- 🎫 [[Teams Premium]] — webinar / meeting features (separate motion from voice)

## Bundled in

- ✅ [[Office 365 E5]]
- ✅ [[Microsoft 365 E5]]
- ✅ [[Microsoft 365 E7]] (via M365 E5)

## Includes (key features)

- Cloud PBX core — extension dialing, presence-aware call routing
- [[Auto Attendants]] (IVR menus, multi-level)
- [[Call Queues]] (agent groups, hunt patterns)
- [[Voicemail with transcription]]
- [[Direct Routing]] support (BYO SIP/SBC)
- [[Operator Connect]] support (managed-carrier program)
- Caller ID + e911 emergency routing
- Audio Conferencing dial-in (in countries where included)

## Best for

- Customers replacing legacy on-prem PBX (Cisco UCM, Avaya, Mitel)
- Carrier consolidation projects (combine multi-vendor SIP into Operator Connect)
- Hybrid-work organizations standardizing on Teams as the unified communications surface

## External links

- [Teams Phone product page](https://www.microsoft.com/en-us/microsoft-teams/microsoft-teams-phone)
- [Teams Phone licensing (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/teams-add-on-licensing/microsoft-teams-add-on-licensing)
- [Calling Plan availability by country](https://learn.microsoft.com/en-us/microsoftteams/country-and-region-availability-for-audio-conferencing-and-calling-plans/country-and-region-availability-for-audio-conferencing-and-calling-plans)
