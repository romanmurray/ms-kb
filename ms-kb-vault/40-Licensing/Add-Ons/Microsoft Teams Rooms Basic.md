---
type: license
suite: M365
sku-family: Devices
price-usd: 0.00
billing: per-device-per-month
seat-cap: 25
aliases: [MTR Basic, Teams Rooms Basic, Microsoft Teams Rooms Basic license]
prerequisites:
  - "[[Office 365 E1]]"
  - "[[Office 365 E3]]"
  - "[[Office 365 E5]]"
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 Business Standard]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
includes-features:
  - "[[Teams Meetings]]"
step-up:
  - "[[Microsoft Teams Rooms Pro]]"
tags: [license, addon, teams, devices, rooms]
url: https://learn.microsoft.com/en-us/microsoftteams/rooms/rooms-licensing
---

# Microsoft Teams Rooms Basic (license)

> **$0/device/month**, capped at **25 devices per tenant**. Entry-tier license for certified Microsoft Teams Rooms devices — single-screen room hardware joins Teams meetings as a room resource with core meeting experience (one-touch join, content share, whiteboard, Audio Conferencing, Direct Guest Join for Zoom and Webex). Step up to [[Microsoft Teams Rooms Pro]] for unlimited devices, intelligent audio/video, Front Row, multi-camera, room-side Teams Phone, Teams Panels licensing, and bundled device-management security stack.

**Price:** $0.00 /device/month — free up to 25 devices per tenant. Devices 26+ require [[Microsoft Teams Rooms Pro]] at $40/device/month. Per Microsoft's NCE Customer-led footnote: "You need to add and assign a free Teams Rooms Basic license for each device via the Microsoft 365 admin center. You need to provide payment details, although no charge will be made for Teams Rooms Basic licenses."
**Prerequisites:** Any [[Microsoft Teams]] entitlement on the room owner / managing identity (Business Basic+ / O365 E1+ / M365 E3+).
**Channels:** CSP NCE Customer-led, MCA-E, Web Direct. **NOT in EA / EAS, MPSA, OVOVS, EES** — and **not in NCE Partner-led** per Microsoft Learn (Pro is the only MTR license available through Partner-led NCE). MCA-E carries "Microsoft Teams Rooms Basic (Device SL)" plus the "w/o Audio Conferencing" variant in the April 13, 2026 Product Terms Availability table.
**Cross-agreement notes:** Not in EAEASSCE / MPSA / OVOVS / EES Availability tables — MCA-E is the only contract-vehicle path. Smaller customers buy through CSP NCE Customer-led or Web Direct (Microsoft 365 admin center). Teams Rooms Basic licenses are CACD (Common Area Communication Device) Device SLs that may only be assigned to a CACD; each licensed device may be accessed and used by any number of users.
**Per-device, not per-user.** The license attaches to a Microsoft Teams Rooms resource account that represents the device, not to individual meeting attendees.
**Segment availability:** Commercial, Worldwide Public Sector, Education, Charity, GCC. **Not available for GCC-High** (that tier is Pro-only).

## VAR positioning

- **Where Basic fits.** Small-deployment scenarios — huddle rooms, focus rooms, conference rooms in a single-office org with ≤25 rooms total. Use cases where customers need a "good enough" room experience without the management/intelligence overhead Pro brings. Education and nonprofit deployments often start here given the price point.
- **Where Basic breaks down.** The 25-device cap is a hard ceiling — organizations growing past it must move ALL devices (not a mix) to Pro at renewal, or maintain a Basic-and-Pro split per-room. The single-device-per-room limitation also surfaces fast in any room with dual-screen or multi-camera setup. Most enterprise customers outgrow Basic within 12 months of initial Teams Rooms rollout.
- **Cannot license Teams Panels.** Teams Panels (the door-side scheduling and room-status displays common in modern conference room deployments) require a Teams Rooms Pro license — Basic doesn't qualify. Organizations that have already standardized on Teams Panels should plan for Pro from day one; if Basic is in play and Panels show up later, it forces a tier migration.
- **Counterintuitive: Direct Guest Join IS in Basic.** The ability for a Teams Rooms device to join Zoom or Webex meetings as a guest endpoint is included in **both** Basic and Pro — not a Pro-only feature. Useful for cross-vendor environments where rooms occasionally host non-Teams meetings.
- **No advanced device management.** Basic devices show up in the Teams admin center but lack the Teams Rooms Pro Management portal proactive monitoring, ticketing integration, custom health alerts, peripheral health tracking, and remote update orchestration. For deployments with on-site IT support per location this is acceptable; for centralized IT managing rooms across geographies, Pro's management plane is operationally non-negotiable.
- **Step-up framing.** When pitching Pro to a Basic customer, lead with management plane and the device-stack security bundle (Teams Phone, Intune Plan 1+2, Entra ID P1, Defender for Endpoint Plan 2) rather than Front Row / Intelligent Capture features. The bundled security stack alone is worth roughly $33/month at standalone equivalent — the room-experience improvements are bonus.

## Step-up paths

- ⬆ [[Microsoft Teams Rooms Pro]] — unlimited devices, advanced room features, bundled device-management security stack, room-side Teams Phone, Teams Panels licensing, GCC-High availability

## Compatible add-ons

- 🎫 None at the room level. Basic devices can join Teams Phone-licensed user calls as participants, but Basic-licensed rooms can't place/answer PSTN calls (no room-side Teams Phone bundled). For room-as-a-phone scenarios, step up to Pro.

## Includes (key features)

- One-touch meeting join from the room calendar
- Ad hoc meeting start from the room
- [[Teams Meetings]] full participation as room resource
- Direct Guest Join for Zoom and Webex meetings
- Content share (HDMI ingest, wireless cast)
- Teams video gallery with multiple layout options
- Whiteboard
- Audio Conferencing (dial-in for participants)
- Make and receive peer-to-peer / group calls (within Teams)
- Single-screen room support; single device per room
- Room calendar integration (Exchange resource mailbox)
- Secure operating system + system-level security (Secure Boot, Assigned Access mode)
- Teams Admin Center enrollment and inventory + automatic software updates

## Best for

- Customers with ≤25 Teams Rooms devices total
- Huddle rooms, focus rooms, single-screen conference rooms
- Education / nonprofit with limited room deployments
- Pilot deployments evaluating Teams Rooms before broader Pro rollout

## External links

- [Teams Rooms licensing (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/rooms/rooms-licensing)
- [Teams Rooms Basic vs Pro feature comparison (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/rooms/rooms-licensing#teams-rooms-basic-and-teams-rooms-pro-feature-comparison)
- [Teams Rooms product page](https://www.microsoft.com/en-us/microsoft-teams/microsoft-teams-rooms)
