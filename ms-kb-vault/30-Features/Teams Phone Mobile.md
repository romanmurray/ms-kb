---
type: feature
category: voice
aliases: [TPM, Operator Connect Mobile, OC Mobile, Teams Phone Mobile program]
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
  - "[[Microsoft Calling Plan]]"
  - "[[Auto Attendants]]"
  - "[[Call Queues]]"
  - "[[Voicemail with transcription]]"
tags: [feature, teams, voice, pstn, mobile]
url: https://learn.microsoft.com/en-us/microsoftteams/operator-connect-mobile-plan
---

# Teams Phone Mobile

> Mobile-SIM-integrated PSTN path for [[Teams Phone]] — a participating mobile carrier provisions the user's SIM-enabled mobile number directly into the tenant, so that one business-owned number rings the native dialer and Teams endpoints simultaneously. Sibling program alongside [[Operator Connect]], [[Direct Routing]], and [[Microsoft Calling Plan]] under the universal Teams Phone license gate; delivery requires the user's mobile carrier to be in the Microsoft Teams Phone Mobile program — a smaller subset of OC carriers that varies significantly by country. Formerly **Operator Connect Mobile**.

## Provided by

- [[Teams Phone]] — the universal license gate. There is no separate Microsoft SKU for TPM; the same Teams Phone entitlement that enables OC, DR, and Calling Plan also enables TPM. Delivery beyond the Microsoft side is the **mobile carrier's** responsibility under the customer's carrier contract.

## Related features

- [[Operator Connect]] — fixed-line sibling. TPM's participating-carrier list is a subset of OC's; customers commonly mix OC (desk lines) with TPM (mobile users) in the same tenant.
- [[Direct Routing]] / [[Microsoft Calling Plan]] — other PSTN paths for the non-mobile user population in the same deployment.
- [[Auto Attendants]] / [[Call Queues]] / [[Voicemail with transcription]] — cloud-PBX features apply identically; mobile SIM numbers can be added into Call Queues just like desktop endpoints.

## Included in licenses

Teams Phone Mobile is enabled by any license that delivers [[Teams Phone]] — there is no separate Microsoft SKU. Carrier contract is the gate beyond the Microsoft license.

- 🎫 [[Teams Phone]] — standalone add-on, $10/user/month
- 🎫 [[Microsoft 365 E5]] — Teams Phone bundled
- 🎫 [[Microsoft 365 E7]] — Teams Phone bundled (via M365 E5)
- 🎫 [[Office 365 E5]] — Teams Phone bundled

⚠ **Carrier participation is the gate — verify at quote time.** TPM's participating-carrier list is materially narrower than Operator Connect's fixed-line carrier list (see Related features above). Don't assume that because the customer's OC carrier participates, their mobile carrier does too — TPM participation is tracked separately per operator, per country, and the directory shifts as carriers join or exit the program. The current TPM operator directory at [Microsoft Cloud Partners — Teams Phone Mobile](https://cloudpartners.transform.microsoft.com/practices/microsoft-365-for-operators/teams-phone-mobile) is the source of truth; check at the time the deal is being quoted.

⚠ **Mobile SIM number = Teams Phone number.** The structurally distinctive TPM behavior: the user's SIM phone number and the Teams Phone number are **the same number**. Inbound calls ring the native dialer plus all active Teams endpoints simultaneously; outbound calls from either present the same caller ID; calls handoff between native dialer and Teams app without dropping; call history and voicemail unify across both surfaces. This is fundamentally different from "simultaneous ring to mobile" (which forwards a separate Teams number to a separate mobile number).

⚠ **Compliance recording on the native dialer.** TPM uniquely enables compliance recording of calls placed/received on the user's **native mobile dialer** (not just the Teams app), via third-party recording vendors. Meaningful for SEC / FINRA / MiFID II regulated mobile sales organizations — TPM can replace dedicated mobile-recording platforms (Movius, TeleMessage, Global Relay Mobile) for some scenarios.

⚠ **TeamsOnly coexistence required per user.** Each TPM-enabled user must be in **TeamsOnly** coexistence mode. Skype for Business coexistence modes are not supported. Tenant-wide coexistence isn't required — per-user is sufficient.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Teams Phone Mobile** (this note) | Mobile SIM = Teams number — carrier-delivered PSTN integration unifying mobile + Teams identity under one number | [[Operator Connect]] | OC delivers PSTN to Teams via a participating fixed-line carrier; the user's mobile number stays separate. TPM makes the mobile SIM **become** the Teams number. Different program, different carrier list, different provisioning flow. |
| | | [[Direct Routing]] | DR uses customer-managed SBC infrastructure to connect any SIP carrier. TPM has no SBC and requires a participating mobile operator. |
| | | "Simultaneous ring to mobile" | Configuring Teams Phone to simul-ring a user's externally-provided mobile number is a basic Teams Phone feature — not TPM. The mobile number stays separate; Teams just forwards. TPM unifies the numbers; simul-ring bridges two separate numbers. Customers asking for "mobile integration" sometimes just need simul-ring. |
| | | "Operator Connect Mobile" | Old name. Rebranded to Teams Phone Mobile; older docs and partner materials may still say OCM. Same program. |

## VAR positioning

- **The pitch: "your mobile number IS your business number."** Identity unification — sales reps, field engineers, executives get one number on their business card, email signature, and LinkedIn that rings native dialer + Teams simultaneously. For sales organizations, field services, and executive teams, TPM is genuinely differentiated against simul-ring + BYOD approaches.
- **Scope to mobile-workforce subsets, not whole-tenant.** A typical enterprise TPM deployment covers the field-sales org, on-call rotations, the C-suite — while desk-bound users stay on OC, DR, or Calling Plan with their own BYOD mobile arrangement.
- **No Microsoft price delta — cost is the carrier's mobile plan.** Customers asking "how much does TPM cost?" need to hear: zero additional Microsoft cost beyond their existing Teams Phone license. The real cost is the per-line mobile carrier charge, which varies by operator + country + plan. Don't try to quote "TPM seats" in a Microsoft proposal — there's nothing to quote.
- **Compliance recording is the unlock for regulated industries.** Financial services, healthcare, and other regulated shops with SEC / FINRA / MiFID II mobile-recording mandates: TPM's native-dialer recording capability is a real consolidation lever vs Movius / TeleMessage / Global Relay Mobile. For these customer types, lead with this.
- **Typical rollout pattern: OC first, TPM second.** Most customers deploy OC for tenant-wide fixed-line PSTN first, then layer TPM for mobile users once OC is stable. Don't try to deploy both in a single project unless the customer's telecom team has TPM experience — carrier coordination is materially different (OC: fixed-line provider; TPM: mobile operator).

## External links

- [Plan for Teams Phone Mobile (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/operator-connect-mobile-plan)
- [Configure Teams Phone Mobile (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/operator-connect-mobile-configure)
- [Teams Phone Mobile operator directory (Microsoft Cloud Partners)](https://cloudpartners.transform.microsoft.com/practices/microsoft-365-for-operators/teams-phone-mobile)
- [PSTN connectivity options overview (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/pstn-connectivity)
