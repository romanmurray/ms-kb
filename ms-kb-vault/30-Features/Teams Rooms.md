---
type: feature
category: collaboration
aliases: [MTR, Microsoft Teams Rooms]
provided-by:
  - "[[Microsoft Teams]]"
included-in:
  - "[[Microsoft Teams Rooms Basic]]"
  - "[[Microsoft Teams Rooms Pro]]"
related-features:
  - "[[Teams Meetings]]"
  - "[[Together Mode]]"
tags: [feature, collaboration, devices, meetings]
url: https://learn.microsoft.com/en-us/microsoftteams/rooms/rooms-licensing
---

# Teams Rooms

> Dedicated meeting-room hardware (Microsoft-certified Windows, Android, or Surface Hub devices) that joins Teams meetings as a room resource — licensed **per device**, not per user.

## Provided by

- [[Microsoft Teams]] (service) + Microsoft-certified room hardware

## Related features

- [[Teams Meetings]] (the meetings a Rooms device joins)
- [[Together Mode]] (Pro-only on the device surface)

## Included in licenses

Device-licensed, not seat-licensed. Two tiers:

- 🎫 **Teams Rooms Basic** — free, up to **25 devices per tenant**, single device per room. Core join/share/whiteboard experience.
- 🎫 **Teams Rooms Pro** — paid, **unlimited devices**, adds intelligent audio/video, Front Row, large gallery, dual screen, Phone Standard, Intune, Entra ID P1, Defender for Endpoint Plan 2, and advanced device management. Bundles **Skype for Business Plan 2** as a service plan for legacy authentication paths — note that Skype for Business Server connection support **ended October 1, 2023**, so the SfB Plan 2 bundle is now vestigial for almost all customers.

Devices that require Pro-only features (multi-camera, Intelligent Speaker transcription, people counting, CA policies, Coordinated Meetings) must be on Pro. Legacy Teams Rooms Standard / Premium licenses remain usable until expiration — transition to Pro at renewal.

## Government cloud availability

Basic and Pro have **different sovereign-cloud footprints**:

| Cloud | Teams Rooms Basic | Teams Rooms Pro |
| --- | --- | --- |
| Worldwide commercial | ✅ | ✅ |
| Public Sector | ✅ | ✅ |
| Education | ✅ | ✅ |
| Charity / Nonprofit | ✅ | ✅ |
| GCC | ✅ | ✅ |
| **GCC High** | ❌ | ✅ |

GCC-High customers needing room-resource licensing **must use Pro** — Basic is not offered in GCC-High. DoD availability is not stated in the current Microsoft Teams Rooms licensing doc — verify with the deal desk for DoD opportunities.

## External links

- [Microsoft Teams Rooms licenses](https://learn.microsoft.com/en-us/microsoftteams/rooms/rooms-licensing)
