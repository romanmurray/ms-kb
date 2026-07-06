---
type: product
suite: M365
category: collaboration
pillars: [Office-365]
deployment-model: [cloud]
aliases: [Mesh, Microsoft Mesh]
part-of:
  - "[[Microsoft 365]]"
related:
  - "[[Microsoft Teams]]"
  - "[[Teams Premium]]"
vendor: Microsoft
status: retired
tags: [product, m365, retired, collaboration]
url: https://learn.microsoft.com/en-us/mesh/
---

# Microsoft Mesh

> ⚠️ **Retired December 1, 2025.** Microsoft's standalone mixed-reality / metaverse collaboration platform shut down as a distinct product. Capabilities migrated into **[[Microsoft Teams]]** as two surfaces: **"Immersive spaces in Teams"** (3D meeting view) and **"Immersive events in Teams"** (large virtual gatherings — training, trade shows, product launches). Hosting an immersive event now requires [[Teams Premium]] or a qualifying commercial Teams license; attendees and co-organizers need only a standard Teams license. **The Mesh PC app, Mesh Quest app, and mesh.cloud.microsoft website were decommissioned.** No new Mesh purchases possible; existing customers migrated to Teams immersive surfaces.

## What it was

Microsoft's attempt at a persistent, cross-device mixed-reality collaboration platform — launched at Ignite 2021 as the "metaverse for work" story, with avatars, shared 3D spaces, HoloLens / Quest VR support, and ambitions of immersive work beyond flat video meetings. Reached general availability January 2024 as part of the Teams integration (immersive spaces in Teams meetings). Had a standalone PC app and Quest app for attending Mesh events independent of Teams.

**Why it was retired:** overlap with Teams immersive events (announced in 2021 alongside Mesh but operationally consolidated later). Maintaining two immersive platforms — standalone Mesh and embedded-in-Teams immersive experiences — wasn't sustainable. Microsoft chose the Teams-embedded path, consistent with the broader pattern of collapsing standalone surfaces into Teams (Viva Topics → Copilot, Mesh → Teams immersive, Stream classic → Stream on SharePoint).

## What replaced it

**1. Immersive spaces in Teams** — the 3D meeting view option inside any standard Teams meeting. Available to users in any Teams-licensed environment (no Teams Premium required). Attendees can join from a Meta Quest headset, a PC, or a Mac; they appear as avatars in a shared 3D environment for the duration of the meeting. Positioned as a **lightweight alternative to video-fatigue**, not a differentiated product.

**2. Immersive events in Teams** — the "large virtual gathering" replacement for Mesh events. Used for training sessions, virtual exhibitions, product launches, conferences. **Hosting requires [[Teams Premium]]** or a qualifying commercial Teams license (E5, E7, Office 365 E5). **Attending requires only a standard Teams license.** Events are scheduled from Outlook or Teams calendar like any other meeting.

**3. No direct replacement for Mesh's custom-space authoring.** Mesh had authoring tools (via Mesh Toolkit in Unity) for building custom 3D environments. The Teams-embedded version offers a curated set of Microsoft-designed spaces; customers wanting custom-authored 3D environments have no first-party Microsoft answer today.

## Part of (historical)

- ⬆ Suite: [[Microsoft 365]]
- 📦 Was sold as both a standalone Mesh subscription and bundled into Teams Premium
- ❌ **Not** currently purchasable — retired December 1, 2025

## Integrates with (for immersive surfaces in Teams)

- [[Microsoft Teams]] — the only surface where immersive capability now exists
- [[Teams Premium]] — required for hosting immersive events
- Meta Quest headsets — supported client for joining immersive spaces and events
- PC / Mac — supported clients; avatars render in a 3D environment view

## Talking points (VAR lens)

- **Mesh retirement is a signal, not a surprise.** Microsoft's metaverse story evaporated across 2023-2025 alongside Meta's own Horizon Workrooms de-emphasis and Apple Vision Pro's flat launch. Customers who were evaluating Mesh as a standalone solution should have already received migration guidance from Microsoft — if they haven't, check Microsoft 365 Admin Center message center for the retirement notifications and confirm migration to Teams immersive surfaces is complete.
- **The Teams immersive surfaces are real but niche.** Immersive spaces in Teams (the 3D meeting view) works and is free with Teams. Actual customer adoption is low outside training and novelty demos — video-meeting fatigue is real, but the solution most customers choose is shorter meetings and better agendas, not avatars. Don't over-sell.
- **Immersive events in Teams is the sellable successor for Teams Premium upsell conversations.** If a customer hosts large virtual gatherings — all-hands, training, trade-show-style — immersive events is one of the Teams Premium differentiators. Leads in a Teams Premium evaluation alongside advanced webinars, intelligent recap, watermarking, and meeting templates.
- **No direct answer for custom-space authoring customers.** Customers who invested in Mesh Toolkit for Unity-based custom-environment authoring have no first-party Microsoft path. Third-party Unity/Unreal-based enterprise metaverse platforms (Spatial, Arthur) are the honest alternative. This is a genuine gap in the Microsoft portfolio — don't pretend otherwise.
- **Mesh retirement follows the Viva Topics pattern.** Both products were "pre-Copilot era" attempts at specific knowledge / collaboration workflows that got absorbed (Topics → Copilot, Mesh → Teams immersive). Expect more of this pattern across 2026-2027 — products announced 2021-2022 that couldn't find productive niches are getting rolled into Teams or Copilot surfaces.
- **Customers asking "what happened to Mesh?" are often actually asking about Teams Premium.** Typical inquiry sequence: customer saw Mesh demo in 2023, hears it's retired in 2025, wants to know the successor. Answer: Teams immersive events, which requires Teams Premium. Natural segue into a Teams Premium conversation.
- **The Mesh retirement is also a licensing-cleanup trigger.** Customers with standalone Mesh licenses should have had them migrated automatically, but the Azure billing ledger and admin center should be double-checked — stranded Mesh SKUs appearing on renewals are a known post-retirement cleanup item.

## External links

- [Microsoft retires Mesh, launches "immersive spaces" in Teams](https://www.computerworld.com/article/4100319/microsoft-retires-mesh-app-launches-immersive-spaces-for-teams.html)
- [Immersive events in Microsoft Teams — now generally available](https://techcommunity.microsoft.com/blog/microsoftteamsblog/immersive-events-in-microsoft-teams-now-generally-available/4468628)
- [Mesh immersive spaces documentation (Teams)](https://learn.microsoft.com/en-us/mesh/)
- [Manage the Mesh app in Microsoft Teams](https://learn.microsoft.com/en-us/microsoftteams/meeting-immersive-spaces)
