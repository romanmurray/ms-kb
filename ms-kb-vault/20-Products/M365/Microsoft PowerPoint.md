---
type: product
suite: M365
category: productivity
pillars: [Office-365]
deployment-model: [cloud]
in-skus: [M365-Apps-Business, M365-Business-Basic, M365-Business-Standard, M365-F3, O365-E1, O365-E3, O365-F3]
aliases: [PowerPoint, PPT, Microsoft PowerPoint, PowerPoint for the web]
part-of:
  - "[[Microsoft 365]]"
  - "[[Microsoft 365 Apps for enterprise]]"
  - "[[Microsoft 365 Apps for Business]]"
related:
  - "[[OneDrive for Business]]"
  - "[[Microsoft Teams]]"
  - "[[Sensitivity Labels]]"
  - "[[Microsoft 365 Copilot]]"
included-in:
  - "[[Microsoft 365 Apps for Business]]"
  - "[[Microsoft 365 Business Standard]]"
  - "[[Microsoft 365 Business Premium|Premium]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5|E5]]"
  - "[[Microsoft 365 E7|E7]]"
  - "[[Office 365 E3]]"
  - "[[Office 365 E5|E5]]"
  - "[[Microsoft 365 F3]]"
tags: [product, m365, office-app, presentation]
url: https://support.microsoft.com/powerpoint
---

# Microsoft PowerPoint

> The Office presentation app — desktop, web, and mobile. Bundled in every commercial M365/O365 SKU from Apps for Business upward. The presentation surface where Microsoft has invested most heavily in AI assistance: Copilot draft-from-prompt, Designer layout, Cameo live camera, and Presenter Coach.

## What it is

PowerPoint ships across four surfaces with shared `.pptx` format. Surface parity is generally good — divergence concentrates in advanced media features (Cameo, recording), VBA support, and Designer feature gating:

- **PowerPoint for Windows** — full desktop client, ships with [[Microsoft 365 Apps for enterprise]] / [[Microsoft 365 Apps for Business]]. Full VBA + COM add-ins, recording with narration, ink and laser-pointer, all Designer suggestions. Channel cadence is set at the M365 Apps level.
- **PowerPoint for Mac** — full desktop client; tracks Windows feature roadmap with one to two channel cycles of lag. No VBA add-in compatibility with Windows-only PPAs.
- **PowerPoint for the web** — browser client. Real-time co-authoring is the default; Designer and Copilot draft work on the web; legacy VBA macros do not run on the web.
- **PowerPoint Mobile (iOS, Android)** — touch-first; full read fidelity, limited authoring of advanced features.

## Part of

- ⬆ Suite: [[Microsoft 365]]
- Bundled into: [[Microsoft 365 Apps for enterprise]] (E3+/O365 E3+/F3) and [[Microsoft 365 Apps for Business]] (Business Standard/Premium)

## Included in licenses

- 🎫 [[Microsoft 365 Apps for Business]]
- 🎫 [[Microsoft 365 Business Standard]] / [[Microsoft 365 Business Premium|Premium]]
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5|E5]] / [[Microsoft 365 E7|E7]]
- 🎫 [[Office 365 E3]] / [[Office 365 E5|E5]]
- 🎫 [[Microsoft 365 F3]] (web + mobile only; no desktop install rights)

## Web-only in

- [[Microsoft 365 Business Basic]], [[Office 365 E1]], [[Microsoft 365 F1]] — PowerPoint for the web only.

## Authoring features (beyond core slide editing)

- **Designer** — AI-driven layout suggestions for inserted images, text, and timelines. Available on Windows, Mac, web, and mobile; some feature variations (e.g., perspective-aware suggestions) are desktop-first.
- **Cameo** — live camera feed embedded as a slide object, used during presentation; available on Windows desktop and the web.
- **Recording** — record narration + ink + camera into a standalone exportable video; full feature set on Windows desktop, narrowed on Mac and web.
- **Presenter Coach** — rehearsal feedback (pace, pitch, filler words, inclusiveness, monotone). Available on web and desktop.
- **Live Subtitles** — real-time on-screen subtitles + translation during slideshow; speech-to-text is server-side.
- **Live Presentations** — audience joins via QR code in a browser, sees subtitles in their preferred language, asks questions inline. Tenant-policy gated.

## Integrates with

- [[OneDrive for Business]] / SharePoint — backing store for AutoSave, version history, real-time co-authoring
- [[Microsoft Teams]] — Present-in-Teams, PowerPoint Live in meetings (separate slide pane that follows the presenter without screen-share bandwidth)
- [[Sensitivity Labels]] — label persists with the deck; DLP enforcement on E5/E7 conditions
- Office add-ins ecosystem — JavaScript add-ins (Office.js) and legacy VSTO/COM add-ins (Windows desktop only)
- [[Microsoft 365 Copilot]] — draft, summarize, redesign, agent surfacing in the PowerPoint pane

## Copilot integration

What a [[Microsoft 365 Copilot]] license actually adds in PowerPoint:

- **Draft a presentation from a prompt** — generate a draft deck (title + section slides + content + Designer-styled layouts) from a short prompt, optionally grounded in a referenced Word doc or PDF.
- **Summarize a deck** — surface the key takeaways from an open or referenced presentation.
- **Redesign a slide** — apply Designer-style restructuring on demand to an existing slide.
- **Add a slide / Add an image** — natural-language addition of slides or contextually-appropriate images into an existing deck.
- **Agents in the Copilot pane** — pinned [[Copilot Studio]] agents render alongside PowerPoint; tenant-grounded agents can pull context from open or referenced files.
- **Anthropic Claude routing** — Claude is available as the Copilot reasoning model in PowerPoint via the **"Copilot in M365 apps with Anthropic models"** admin toggle (introduced 2026-04-03; default-on in commercial cloud outside EU/EFTA/UK; default-on for EU/EFTA/UK tenants created after 2026-03-25; default-off for older EU/EFTA/UK tenants). Both this toggle AND the global Anthropic-subprocessor toggle (introduced Jan 7 2026) must be on for Claude to route in PowerPoint. Unavailable in GCC, GCC High, DoD.

## Talking points

- Web PowerPoint is in every commercial M365/O365 SKU; desktop install rights are the upgrade trigger from Business Basic / O365 E1 / F1 into [[Microsoft 365 Apps for Business]] or O365 E3+.
- "Draft a presentation from a prompt" is the single most-cited Copilot demo across customer pitches — for many sellers it's the proof point that opens the $30 [[Microsoft 365 Copilot]] conversation.
- Designer is **not** a Copilot-licensed feature; it ships in commercial M365 Apps with no add-on. Don't position basic Designer suggestions as a Copilot upsell hook.
- PowerPoint Live in [[Microsoft Teams]] is bandwidth-friendly vs screen-share and follows-the-presenter automatically — worth surfacing in hybrid-meeting customer conversations.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **PowerPoint (this note)** | Subscription PowerPoint, all surfaces | Office LTSC PowerPoint | Subscription gets continuous feature updates, Designer advances, and Copilot integration; LTSC PowerPoint is perpetual with no new features after GA. |
| **PowerPoint for the web** | Browser client | PowerPoint desktop | Web PowerPoint is in every M365/O365 SKU; full VBA and Cameo/recording-feature parity are Windows-desktop-anchored. |
| **Designer** | AI layout suggestions | Copilot in PowerPoint | Designer ships free in commercial M365 Apps; Copilot is a separate $30 license that adds prompt-driven drafting, summarization, and redesign. |
| **PowerPoint Live (Teams)** | Bandwidth-friendly meeting present mode | Screen-share | PowerPoint Live transmits the deck (not the screen); attendees navigate independently, get live subtitles, see notes. Requires PowerPoint + Teams. |
| **Sway** | Microsoft web-based storytelling app | PowerPoint | Sway is a separate, lighter-weight presentation/story product; lower-touch authoring, web-only output. Distinct surface, not a PowerPoint mode. |

## External links

- [PowerPoint help & learning](https://support.microsoft.com/powerpoint)
- [PowerPoint for the web](https://www.office.com/launch/powerpoint)
- [PowerPoint Live in Microsoft Teams](https://support.microsoft.com/en-us/office/present-from-powerpoint-live-in-microsoft-teams-28b20e74-7165-499c-9bd4-0ad975d448ad)
