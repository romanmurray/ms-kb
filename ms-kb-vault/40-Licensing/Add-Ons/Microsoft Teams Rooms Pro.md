---
type: license
suite: M365
sku-family: Devices
price-usd: 40.00
billing: per-device-per-month
aliases: [MTR Pro, Teams Rooms Pro, Microsoft Teams Rooms Pro license]
prerequisites:
  - "[[Office 365 E1]]"
  - "[[Office 365 E3]]"
  - "[[Office 365 E5]]"
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 Business Standard]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
includes-products:
  - "[[Microsoft Intune]]"
  - "[[Microsoft Defender for Endpoint]]"
includes-features:
  - "[[Microsoft Entra ID P1]]"
  - "[[Together Mode]]"
compatible-addons:
  - "[[Teams Premium]]"
step-down:
  - "[[Microsoft Teams Rooms Basic]]"
includes-licenses:
  - "[[Teams Phone]]"
tags: [license, addon, teams, devices, rooms]
url: https://learn.microsoft.com/en-us/microsoftteams/rooms/rooms-licensing
---

# Microsoft Teams Rooms Pro (license)

> **$40/device/month**, unlimited devices. The full-feature room license — Front Row, intelligent audio/video, multi-camera, dual-screen, room-side Teams Phone, Teams Panels licensing, plus the Pro Management portal for proactive monitoring and remote orchestration. Bundles a meaningful device-stack security pack: [[Teams Phone]] Standard, [[Microsoft Intune]] (Plan 1 AND Plan 2), [[Microsoft Entra ID P1]], and [[Microsoft Defender for Endpoint]] Plan 2 at the device (room) level.

**Price:** $40.00 /device/month. **Unchanged in the July 2026 update** (MTR Pro was not in Microsoft's December 4, 2025 packaging/pricing announcement nor the February 16, 2026 expansion that added Frontline / Business / standalones / Government / Nonprofit; the July 2026 base-SKU bundling and price changes did not affect standalone Teams Rooms SKUs).
**Prerequisites:** Any [[Microsoft Teams]] entitlement on the room owner / managing identity (Business Basic+ / O365 E1+ / M365 E3+).
**Channels:** CSP/NCE (Customer-led + Partner-led), EA (+EAS), MCA-E, EES (academic), Web Direct. **NOT in MPSA / OVOVS** — Teams Rooms Pro does not appear in MPSA or Open Value/Open Value Subscription Availability tables in the April 13, 2026 Product Terms. MCA-E and EAEASSCE both carry "Microsoft Teams Rooms Pro (Device SL)" plus the "w/o Audio Conferencing" variant; EES carries the same pair under "Additional Product".
**Cross-agreement notes:** Tagged "Additional Product" in EAEASSCE / MCA / EES; not in MPSA or OVOVS Availability. Pro is the **only MTR option for GCC-High tenants** — federal / DoD customers at the GCC-High classification have no Basic option. Per Microsoft Learn service plan inclusion table, Pro bundles: Microsoft Teams (the Teams license itself, room-side), Microsoft Teams Rooms Pro Management portal, Audio Conferencing, Whiteboard, Teams Phone Standard, Microsoft Intune (Plan 1 + Plan 2), Microsoft Entra ID P1, Microsoft Defender for Endpoint Plan 2, and Skype for Business Plan 2 (legacy authentication only — Skype for Business server connections unsupported since October 1, 2023). Teams Rooms Pro Device SLs are CACD (Common Area Communication Device) licenses that may only be assigned to a CACD; each licensed device may be accessed by any number of users.
**Per-device, not per-user.** Attaches to a Microsoft Teams Rooms resource account representing the room; meeting attendees in the room are licensed under their own user SKUs.
**Segment availability:** Commercial, Worldwide Public Sector, Education, Charity, GCC, **GCC-High** (Basic is unavailable for GCC-High — Pro is the only MTR option for that tier).
**Licensable surfaces:** Teams Rooms systems AND Teams Panels (Basic licenses Teams Rooms only).

## VAR positioning

- **The bundled security stack is the load-bearing value.** A standalone purchase of Teams Phone (~$10/u/mo equivalent), Intune Plan 1 + Plan 2 (~$12/u/mo equivalent combined), Entra ID P1 (~$6/u/mo equivalent), and Defender for Endpoint Plan 2 (~$5.20/u/mo equivalent) totals roughly $33/month before Pro's room-experience features even enter the math. At $40/room/month, Pro is effectively the security/management bundle plus a $7/month premium for advanced room features. Lead with this in pricing conversations against customers who balk at $40/room — the alternative is buying the components separately at higher total cost OR running rooms with degraded security posture.
- **Front Row, Intelligent Capture, multi-camera are the demo features.** Front-row layout for hybrid inclusion, multi-camera switching for natural-feel meetings, Intelligent Speaker live transcript with speaker identification, panoramic room view, AI noise suppression, people counting, large gallery (up to 50 videos). Drive-the-meeting experience is meaningfully better than Basic; for executive briefing rooms and customer-facing spaces this matters a lot.
- **Room-as-a-phone scenarios.** Pro bundles Teams Phone Standard at the room level, so the conference room speakerphone can place/answer PSTN calls without an additional Teams Phone license. Useful for traditional "conference room phone" workflows that customers expect to keep working post-PBX-cutover. This is the often-missed Pro feature — surface it explicitly when scoping rooms in carrier-consolidation deals.
- **Teams Panels licensing.** Pro is the only MTR license that can be assigned to Teams Panels (the door-side scheduling and room-status displays). Organizations standardizing on Panels for any portion of their deployment must plan for Pro across all licensable Panel surfaces.
- **Pro Management portal is the operations win.** Centralized device monitoring with proactive alerting (offline rooms, peripheral failures, certificate expirations), remote configuration, custom health alerts, ITSM integration for ticketing, device history and analytics. For organizations managing rooms across multiple sites without on-site IT, the Pro Management portal is operationally non-negotiable — this is the reason most enterprise customers settle on Pro regardless of room count.
- **GCC-High availability.** Pro is the only MTR license available for GCC-High tenants. Federal / DoD customers at the GCC-High classification have no Basic option — Pro at $40/device is the entry tier for those segments.
- **Don't sell Pro to a room without an MTR-certified device.** Pro requires a Microsoft-certified Teams Rooms device (Logitech, Poly, Yealink, Crestron, Neat, etc.). Bring-your-own-PC room setups don't qualify for Pro features even with the license attached. Confirm hardware compatibility during scoping.

## Step-up paths

- No vertical step-up — Pro is the top of the MTR licensing lane.
- ⬇ [[Microsoft Teams Rooms Basic]] — entry tier for ≤25 devices, free; useful step-down only for tenants downsizing room footprint.
- Lateral pair: [[Teams Premium]] for room participants needing Premium meeting features (Intelligent Recap, advanced webinars) at the user level — not the room level.

## Compatible add-ons

- 🎫 Microsoft Calling Plan — for room-as-a-phone PSTN connectivity (Pro bundles Teams Phone but not the dial tone)
- 🎫 [[Teams Premium]] — at the user level for participants; no separate room SKU

## Includes (licenses)

- [[Teams Phone]] Standard — room-side cloud PBX (no Calling Plan; dial tone separate)

## Includes (products)

- [[Microsoft Intune]] — bundles **both** Microsoft Intune Plan 1 AND Plan 2 per Microsoft's licensing documentation; full device management for the room device
- [[Microsoft Defender for Endpoint]] **Plan 2** — endpoint protection for the room device including EDR (Plan 2 specifically — the bundle covers full P2 capability, not P1)

## Includes (key features)

- [[Microsoft Entra ID P1]] — Conditional Access policies applicable to the room device identity
- Front Row (presenter + content + roster layout for inclusive hybrid meetings)
- Intelligent Speaker — live transcript with speaker identification
- Multi-camera support
- Panoramic room view
- AI noise suppression
- People counting
- Large gallery (up to 50 videos)
- [[Together Mode]] on the room display
- Dual-screen and multi-display support
- Meeting chat in the room
- Coordinated meetings (multiple Teams Rooms devices in the same physical room)
- End-to-end call encryption
- Microsoft Entra Conditional Access policies on the room device
- Room check-in with Teams Panel
- Custom backgrounds set up and management
- Cross-Teams-cloud meeting joins
- Pro Management portal — proactive monitoring, ITSM integration, custom health alerts, peripheral health, device history and analytics
- All Basic features included

## Best for

- Enterprise customers with >25 Teams Rooms devices (above Basic's tenant cap)
- Executive briefing rooms, customer-facing spaces, large conference rooms
- Centralized IT operations managing rooms across multiple sites without on-site support
- Carrier-consolidation deals where conference rooms need PSTN dial-tone access
- Dual-screen and multi-camera room hardware (Logitech Rally Plus, Poly Studio X70, Neat Board Pro, etc.)
- Organizations deploying Teams Panels alongside room systems
- GCC-High tenants (Pro is the only MTR option for that segment)

## External links

- [Teams Rooms licensing (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/rooms/rooms-licensing)
- [Teams Rooms Basic vs Pro feature comparison (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/rooms/rooms-licensing#teams-rooms-basic-and-teams-rooms-pro-feature-comparison)
- [Teams Rooms Pro Management portal (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/rooms/rooms-pro-management)
- [Teams Rooms certified devices (Microsoft Teams Devices)](https://www.microsoft.com/en-us/microsoft-teams/across-devices/devices/category?devicetype=2)
- [Teams Rooms product page](https://www.microsoft.com/en-us/microsoft-teams/microsoft-teams-rooms)
