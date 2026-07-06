---
type: product
suite: M365
category: collaboration
pillars: [Office-365]
deployment-model: [cloud]
in-skus: [M365-Business-Basic, M365-F1, O365-E1, O365-F3]
aliases: [Teams, MS Teams]
part-of:
  - "[[Microsoft 365]]"
provides:
  - "[[Chat]]"
  - "[[Teams Meetings]]"
  - "[[Teams Channels]]"
  - "[[Teams Apps]]"
  - "[[Microsoft Teams Phone]]"
  - "[[Live Events]]"
  - "[[Town Hall]]"
  - "[[Teams Rooms]]"
  - "[[Breakout Rooms]]"
  - "[[Together Mode]]"
included-in:
  - "[[Microsoft 365 Business Basic|M365]]"
  - "[[Office 365 E1|O365]]"
  - "[[Microsoft 365 F1]]"
  - "[[Microsoft 365 F3]]"
  - "[[Microsoft Teams Essentials]]"
  - "[[Microsoft Teams Enterprise]]"
related:
  - "[[Teams Premium]]"
  - "[[Microsoft Teams Phone]]"
  - "[[Microsoft Teams Rooms Pro]]"
  - "[[Exchange Online]]"
  - "[[SharePoint Online]]"
  - "[[OneDrive for Business]]"
  - "[[Microsoft Loop]]"
  - "[[Microsoft 365 Copilot]]"
tags: [product, m365, collaboration, meetings]
url: https://learn.microsoft.com/en-us/microsoftteams/teams-overview
---

# Microsoft Teams

> The hub for chat, meetings, calling, and collaboration in Microsoft 365 — the only enterprise communications platform that combines persistent chat, channel-based work, video meetings, PSTN calling, and a first-party app platform under one license envelope.

## What it is

Persistent chat, channel-based collaboration, video meetings, calling, and an app platform — the four-in-one workload that distinguishes Teams from single-category competitors (Slack chat, Zoom meetings, Webex calling, Google Meet + Chat). Microsoft unbundled Teams from M365 in the EEA + Switzerland in October 2023 (in response to European Commission antitrust action); the unbundling went **global on November 1, 2025** — any M365 customer worldwide can now buy "no Teams" M365 variants and add [[Microsoft Teams Enterprise]] or [[Microsoft Teams Essentials]] separately.

## Part of

- ⬆ Suite: [[Microsoft 365]]

## Provides these features

- [[Chat]] (1:1, group, channel)
- [[Teams Meetings]]
- [[Teams Channels]]
- [[Teams Apps]]
- [[Microsoft Teams Phone]] (with add-on or in E5)
- [[Live Events]] / [[Town Hall]]
- [[Teams Rooms]] (room hardware experience)
- [[Breakout Rooms]]
- [[Together Mode]]

## Included in licenses

- 🎫 Most [[Microsoft 365 Business Basic|M365]] / [[Office 365 E1|O365]] SKUs (with Teams variants)
- 🎫 [[Microsoft 365 F1]] / [[Microsoft 365 F3]] (limited)
- 🎫 [[Microsoft Teams Essentials]] (standalone, SMB)
- 🎫 [[Microsoft Teams Enterprise]] (standalone)

## Common add-ons

- [[Teams Premium]] — meeting intelligence, advanced webinars, watermarks, etc.
- [[Microsoft Teams Phone]] — PSTN calling (combine with Microsoft Calling Plan, Operator Connect, or Direct Routing for dial tone)
- [[Microsoft Teams Rooms Pro]]

## Integrates with

- [[Exchange Online]] (calendar)
- [[SharePoint Online]] (channel files)
- [[OneDrive for Business]] (chat files)
- [[Microsoft Loop]] (Loop components in chat)
- [[Microsoft 365 Copilot]] (Copilot in Teams meetings/chat)

## Competitive landscape

Teams competes across four categories simultaneously — chat, meetings, calling, app platform. Single-category competitors are stronger in their lane; Teams' integration story is what carries the bundle.

| Competitor | Category strength | Where they win | Where Teams wins |
|---|---|---|---|
| **Slack** (Salesforce) | Chat | Deeper third-party app ecosystem (esp. dev tools — GitHub, Jira, PagerDuty); faster, snappier channel UX; lighter cognitive load for chat-only users | Bundled in M365 (no separate seat $); first-party meeting + calling + Office app integration; better enterprise compliance + Purview integration; Slack AI is a paid add-on, Copilot is integrated |
| **Zoom** | Meetings | Superior video reliability on constrained networks; simpler ad-hoc-meeting UX; cross-org guest experience that just works; Zoom Phone is mature | Bundled in M365; integrated chat / channels / Office; Teams Rooms hardware ecosystem; PSTN calling via [[Microsoft Teams Phone]] (Calling Plan / Operator Connect / Direct Routing) |
| **Google Meet + Chat** (Workspace) | Meetings (Meet) + chat (Chat) | Browser-first simplicity; deep Calendar integration; native to Google Workspace customers; Gemini in Workspace is included | Channel-based work model (Chat is closer to a Slack clone than a channels app); deeper Office app integration; richer enterprise governance + DLP via [[Microsoft Purview]] |
| **Webex** (Cisco) | Calling + meetings | Deep PSTN/calling heritage in enterprise voice; broad hardware ecosystem (rooms, headsets); strong in customers with existing Cisco voice infrastructure | M365 bundle economics; Office integration; meeting + chat + calling under one license; Copilot integration |
| **Discord** (consumer-led) | Chat / voice (community-scale) | Vastly stronger for community / external-audience scenarios; better latency for voice-first workflows | Enterprise compliance, identity, lifecycle, governance — Discord is structurally a different product class |

The honest assessment: in any single category, a focused competitor often has a UX edge. Teams wins on **bundle economics** (no separate seat license for M365 customers), **integration depth** with Office and the Microsoft compliance stack, and the **calling story** (Teams Phone + Calling Plan / Operator Connect / Direct Routing covers more PSTN scenarios than any single competitor's voice product). The November 2025 global unbundling means Microsoft now needs to *win* Teams on merit per-customer rather than rely on tied bundling — the strategic stakes for the integration story have gone up, not down.

## Not the same as

| | What it is | Confuses with | Distinction |
|---|---|---|---|
| **Microsoft Teams** (this note) | The chat / meetings / calling / app platform | [[Microsoft Teams Phone]] | Teams is the platform; Teams Phone is the **PSTN calling capability** that ships as a separately-licensed feature on top. Customers regularly say "Teams" when they mean "Teams Phone." |
| **[[Microsoft Teams Phone]]** | PSTN cloud-PBX layer for Teams | Microsoft Calling Plan | Teams Phone is the PBX. **PSTN dial tone needs a separate path:** Microsoft Calling Plan, Operator Connect, or Direct Routing. Customers often expect Teams Phone to include dial tone — it doesn't. |
| **[[Teams Premium]]** | Per-user add-on for advanced meeting capabilities (intelligent recap base tier, watermarks, sensitive labels in meetings, advanced webinars) | Teams Phone | Different add-on, different feature set. Premium is meetings-side; Phone is calling-side. Customers buy them independently. |
| **[[Microsoft Teams Rooms Pro]]** | Per-room license for shared meeting-room hardware | Teams (per-user) | Per-**room** license for shared devices in conference rooms; not a per-user upgrade. |
| **Skype for Business / Lync** | Predecessor product (retired July 31 2021 for Online; on-prem [[Skype for Business Server]] still supported) | Teams | Teams replaced SfB Online entirely. SfB Server SE (in-place upgrade only) continues for customers with on-prem voice infrastructure they haven't yet migrated. |

## VAR positioning

- **The unbundling is now a real conversation.** Until November 1, 2025, Teams was effectively free with M365 (no incremental seat $). Now it's a separately-licensed line item — [[Microsoft Teams Enterprise]] (~$5.25/u/mo standalone) on top of "no Teams" M365 SKUs. Verify whether the customer's renewal is on the Teams or no-Teams M365 variant before quoting; Microsoft has been auto-renewing customers on their existing Teams-included variant by default but new contracts increasingly default to the no-Teams path.
- **Teams Phone is the under-attached add-on.** Most M365 E3 customers don't have Teams Phone but should — replacing legacy on-prem PBX (Cisco Call Manager, Avaya, Mitel) with Teams Phone is one of the highest-leverage M365 services engagements available. Teams Phone alone doesn't include PSTN dial tone — pair with Microsoft Calling Plan (~$8/u/mo flat-rate cloud calling), Operator Connect (carrier-bring-your-own), or Direct Routing (SBC-bring-your-own).
- **Teams Premium is the meetings-people upsell.** Premium is the right add-on for customers running heavy webinar / town hall / customer-facing meeting scenarios — not for general workforce. Avoid blanket-attaching to all M365 E5 customers; targeted attach beats per-seat-everyone.
- **Copilot in Teams is the AI angle.** Intelligent recap base tier is included in Teams Premium; full Copilot in Teams (meeting recap with chapters, action items, generative answers from chat history, etc.) requires [[Microsoft 365 Copilot]]. The chat-history grounding is what differentiates Copilot in Teams from Zoom AI Companion or Slack AI — the value is in the Office Graph ground truth, not the meeting transcript alone.
- **Slack-shop migrations are real but slow.** Customers who standardized on Slack 5+ years ago and now have M365 will sometimes consolidate to Teams to retire the Slack seat $; the migration is non-trivial (channel structure, integration parity, user retraining). Don't position as a quick consolidation — it's typically a multi-quarter change-management engagement. Discovery framing: "what's your annual Slack spend, and what would it take to retire it?"
- **Webex calling migrations are the hardest.** Cisco voice customers have deep hardware investment (room systems, desk phones, SBCs) and operational muscle around Cisco Unified Communications. Teams Phone migrations from Cisco are real but multi-year — Direct Routing with the customer's existing SBC is often the bridge architecture.

## Talking points

- "EU unbundling" went global November 1, 2025 — Teams is now sold separately worldwide; verify which M365 variant the customer is on
- Teams Phone vs Calling Plan — Phone is the PBX, Calling Plan is the dial tone; PSTN calling needs both
- Teams Rooms Pro is per-room, not per-user
- Single-category competitors (Slack / Zoom / Webex) often have UX edge in their lane; Teams wins on bundle + integration
- Copilot in Teams grounds against the Office Graph, not just the meeting transcript — that's the differentiator vs Zoom AI Companion / Slack AI

## External links

- [Teams service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/teams-service-description)
- [Teams Phone licensing](https://learn.microsoft.com/en-us/microsoftteams/teams-add-on-licensing/microsoft-teams-add-on-licensing)
