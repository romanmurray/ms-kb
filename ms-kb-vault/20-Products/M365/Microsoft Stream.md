---
type: product
suite: M365
category: productivity
pillars: [Office-365]
deployment-model: [cloud]
in-skus: [M365-Business-Basic, M365-E3, M365-F1, O365-E1, O365-F3]
aliases: [Stream, Microsoft Stream, Stream on SharePoint]
part-of:
  - "[[Microsoft 365]]"
related:
  - "[[SharePoint Online]]"
  - "[[OneDrive for Business]]"
  - "[[Microsoft Teams]]"
  - "[[Microsoft Clipchamp]]"
  - "[[Microsoft 365 Copilot]]"
  - "[[Microsoft Search]]"
included-in:
  - "[[Microsoft 365 Apps for Business]]"
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 Business Standard]]"
  - "[[Microsoft 365 Business Premium|Premium]]"
  - "[[Microsoft 365 F1]]"
  - "[[Microsoft 365 F3]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5|E5]]"
  - "[[Microsoft 365 E7|E7]]"
  - "[[Office 365 E1]]"
  - "[[Office 365 E3]]"
  - "[[Office 365 E5|E5]]"
  - "[[Office 365 F3]]"
tags: [product, m365, video, video-portal]
url: https://learn.microsoft.com/en-us/stream/
---

# Microsoft Stream

> Video service for Microsoft 365. Built on [[SharePoint Online]] / [[OneDrive for Business]] — videos are first-class SharePoint files, not a separate video library. The standalone "Stream Classic" portal retired **February 15, 2024**; today's Stream is "Stream on SharePoint" and is the default play surface for any `.mp4` / `.webm` / Teams meeting recording stored in Microsoft 365.

## What it is

Stream on SharePoint is a video player + portal layer over SharePoint and OneDrive. There is no separate Stream content library — uploading a video to a SharePoint document library or OneDrive folder makes it a Stream video automatically (transcript generated, chapters available, comments enabled).

Surfaces:

- **Video files in SharePoint / OneDrive** — opening any video file in M365 plays it in the Stream player; transcription, comments, chapters, share links all work
- **Stream web portal** — at stream.microsoft.com / m365.cloud.microsoft/launch/stream; aggregates videos the user has access to and is following
- **Stream pages** — SharePoint pages that surface a curated set of videos as a video portal (replaces Stream Classic channels/groups)
- **Teams meeting recordings** — saved automatically to the organizer's OneDrive or the channel's SharePoint site; played via Stream

## Stream Classic retirement

Stream Classic (the standalone Azure-backed video portal) reached **end-of-service on February 15, 2024**. Tenants had a multi-year migration window:

- 2020: Microsoft announced the architecture shift to SharePoint
- 2022–2023: Stream Migration Tool (M365 admin center) for Classic → SharePoint migration
- February 2024: Classic portal taken offline; unmigrated content was lost

For customers still asking about Stream Classic features (org charts, group/channel structure, dedicated portal): those are the retired-product features. The current Stream is SharePoint-shaped.

## Architecture: video governance = SharePoint governance

Because Stream videos ARE SharePoint files:

- **Storage** — counts against [[SharePoint Online]] / [[OneDrive for Business]] quota (no separate Stream quota)
- **Permissions** — file ACLs (member / visitor / external sharing); no separate Stream permission model
- **Retention and DLP** — apply via [[Microsoft Purview]] policies on the underlying library
- **eDiscovery** — covered by SharePoint/OneDrive eDiscovery, including transcript content
- **Sensitivity labels** — apply to video files like any document

For customers asking about video governance, retention, DLP, eDiscovery: the answer is "configure SharePoint/OneDrive policies."

## Part of

- ⬆ Suite: [[Microsoft 365]]

## Included in licenses

- 🎫 [[Microsoft 365 Apps for Business]]
- 🎫 [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard]] / [[Microsoft 365 Business Premium|Premium]]
- 🎫 [[Microsoft 365 F1]] / [[Microsoft 365 F3]]
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5|E5]] / [[Microsoft 365 E7|E7]]
- 🎫 [[Office 365 E1]] / [[Office 365 E3]] / [[Office 365 E5|E5]] / [[Office 365 F3]]

Stream availability tracks SharePoint Online / OneDrive for Business availability — any SKU including either includes Stream-on-SharePoint by side effect.

## Player and portal features

- **Auto-generated transcripts** — speech-to-text on supported languages; transcript is searchable and clickable (jump to timestamp)
- **Chapters** — manually authored or auto-detected
- **Comments** — viewer comments on the video timeline
- **Share links** — same SharePoint sharing model (anyone / specific people / org-wide)
- **Captions and subtitles** — viewer-side caption display from the transcript
- **Analytics** — per-video views, completion rate, viewers list (subject to tenant policy on identity reveal)
- **Custom thumbnails, titles, descriptions** — file-level metadata
- **Embed code** — iframe embed for SharePoint pages, Loop, Viva Connections feeds

## Integrates with

- [[SharePoint Online]] / [[OneDrive for Business]] — the underlying file store + permission model
- [[Microsoft Teams]] — meeting recordings saved to organizer's OneDrive or channel's SharePoint, played via Stream player; Stream tab can be added to a Team channel
- [[Microsoft Clipchamp]] — outbound publish path: edit in Clipchamp → publish to Stream/SharePoint → distribute via Stream
- [[Microsoft 365 Copilot]] — Copilot in Stream features (summary, key moments) require a Copilot license
- [[Microsoft Search]] — video transcripts are indexed; users can search inside videos via Microsoft Search and grounded Copilot queries

## Stream vs other video destinations — decision tree

Customers ask "where should this video live?" — the answer depends on audience and lifecycle:

| Audience / use case | Right home | Why |
|---|---|---|
| One-to-org training, all-hands recordings | **Stream pages on a SharePoint site** | Permanent portal experience with curation; SharePoint page lifecycle |
| Project-team videos, meeting recordings for a specific Team | **Channel SharePoint folder** | Inherits Team membership ACLs |
| Personal recordings, in-progress drafts | **OneDrive for Business** | Owner-controlled; share when ready |
| Meeting recordings (default) | **Organizer's OneDrive** (private channel: site SharePoint) | Microsoft default; organizer owns lifecycle |
| External-facing videos, marketing | **Public CDN (Vimeo, YouTube, Microsoft Stream Pages with anonymous links)** | Stream is org-internal-first; external sharing exists but not its sweet spot |
| Live broadcast of large events | **[[Microsoft Teams]] Town Hall or Live Events** | Stream Live retired; Town Hall is the live-broadcast surface |

## Talking points

- "Where do Teams meeting recordings go now?" — organizer's OneDrive (1:1 + scheduled meetings), channel SharePoint folder (channel meetings), private-channel SharePoint site (private channels). Played via Stream. NOT stored in a separate Stream library.
- Stream Classic is retired (Feb 15 2024) — for customers still asking about Stream "groups" / "channels" / org chart / spotlight, those features are gone. Stream-on-SharePoint provides a different (file-and-page-shaped) experience.
- Video governance = SharePoint governance. Customers asking about retention, DLP, sensitivity labels, eDiscovery on videos: configure on the underlying library/site.
- Stream Live retired; **Live Events** (legacy classic streams) is on the way out and **[[Microsoft Teams]] Town Hall** is the current large-broadcast surface (post-meeting recording lives on Stream-on-SharePoint).
- Storage counts against the customer's SharePoint Online / OneDrive quota — large video archives can put pressure on M365 storage entitlement; surface as a capacity-planning conversation.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Stream (this note)** | Video player + portal over SharePoint files | Stream Classic | Current Stream is "on SharePoint"; Stream Classic retired Feb 15 2024. |
| **Stream Classic** | Retired Azure-backed video portal | Stream | Discontinued. Customers still asking for groups/channels/org-chart features are referring to retired functionality. |
| **[[Microsoft Clipchamp]]** | Video editor | Stream | Clipchamp authors videos; Stream hosts and plays them. End-to-end pipeline pairs both. |
| **[[Microsoft Teams]] Town Hall** | Live broadcast / large meeting | Stream | Town Hall is for live broadcast events with up to 20K attendees; Stream is for video on-demand playback (including Town Hall recordings). |
| **YouTube / Vimeo / Wistia** | External video CDNs | Stream | Stream is org-internal-first with tenant-managed identity; external CDNs are public-first. |
| **Panopto / Kaltura** | Education-focused video CMS | Stream | Edu-specific products with LMS integrations and proctoring. Stream is generic M365 video. |

## External links

- [Microsoft Stream documentation](https://learn.microsoft.com/en-us/stream/)
- [Stream Classic retirement](https://learn.microsoft.com/en-us/stream/streamnew/stream-classic-retirement-overview)
- [Stream on SharePoint](https://support.microsoft.com/en-us/office/microsoft-stream-built-on-sharepoint-9326b5b6-b432-4ba7-b9bc-2af9e4cb7b14)
