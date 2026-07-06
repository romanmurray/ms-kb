---
type: product
suite: M365
category: collaboration
pillars: [Office-365]
deployment-model: [cloud]
aliases: [Whiteboard, Microsoft Whiteboard]
part-of:
  - "[[Microsoft 365]]"
related:
  - "[[Microsoft Teams]]"
  - "[[OneDrive for Business]]"
  - "[[Microsoft Loop]]"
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
tags: [product, m365, collaboration, canvas]
url: https://support.microsoft.com/whiteboard
---

# Microsoft Whiteboard

> Free-form digital canvas — sticky notes, ink, shapes, images, and templates on an infinite surface. Co-authoring inside [[Microsoft Teams]] meetings is the dominant use case; OneDrive for Business backs board storage since the 2022 migration.

## What it is

A real-time collaborative canvas, web-first with desktop and mobile clients. Boards are stored in the participant's [[OneDrive for Business]]; meeting boards live in the meeting organizer's OneDrive and inherit Teams meeting permissions.

Surfaces:

- **Whiteboard for the web** — at whiteboard.office.com; full feature set
- **Whiteboard for Windows / Mac** — desktop clients; touch + pen + keyboard input
- **Whiteboard Mobile (iOS, Android)** — touch-first; ink + camera capture
- **Surface Hub** — pen-first integration on Microsoft's collaboration display devices
- **Whiteboard in Teams meetings** — embedded panel inside a Teams meeting; co-authoring with all meeting participants

## OneDrive backing-store migration (2022)

Whiteboard moved from a dedicated Azure storage backend to **OneDrive for Business** in 2022. Implications:

- Boards inherit OneDrive sharing, retention, and DLP policies
- Tenant admins manage board lifecycle through OneDrive admin tooling, not a separate Whiteboard admin surface
- Pre-migration boards required a customer-driven migration (now closed)
- Whiteboard is no longer available on tenants without OneDrive for Business

For customers asking about Whiteboard governance: Whiteboard governance IS OneDrive governance.

## Part of

- ⬆ Suite: [[Microsoft 365]]

## Included in licenses

- 🎫 [[Microsoft 365 Apps for Business]]
- 🎫 [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard]] / [[Microsoft 365 Business Premium|Premium]]
- 🎫 [[Microsoft 365 F1]] / [[Microsoft 365 F3]]
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5|E5]] / [[Microsoft 365 E7|E7]]
- 🎫 [[Office 365 E1]] / [[Office 365 E3]] / [[Office 365 E5|E5]] / [[Office 365 F3]]

## Authoring features

- **Ink + handwriting recognition** — pen and touch input; ink-to-shape and ink-to-text conversion
- **Sticky notes + grids + reactions** — quick brainstorm primitives
- **Templates** — pre-built layouts for retros, brainstorms, planning, kanban, design thinking
- **Insert media** — images, documents, links; PDF / Word / PowerPoint embedding
- **Loop components** — embeddable Loop components (lists, tasks) sit on the canvas
- **Laser pointer** — presenter mode during meetings

## Integrates with

- [[Microsoft Teams]] — embedded Whiteboard panel in meetings; participants co-author in real time during a call
- [[OneDrive for Business]] — board backing store; sharing follows OneDrive permissions
- [[Microsoft Loop]] — Loop components can be placed on a Whiteboard canvas

## Talking points

- Whiteboard's center of gravity is the **Teams meeting collaboration surface** — most customer adoption happens there, not as a standalone authoring tool. Position Whiteboard alongside Teams hybrid-meeting conversations, not as a separate product motion.
- Whiteboard governance = OneDrive governance since the 2022 migration. Customers asking about retention, DLP, eDiscovery on whiteboards should look at OneDrive policies — there is no separate Whiteboard admin pane.
- F1 frontline workers DO get Whiteboard (web/mobile use of OneDrive-backed boards) — useful for huddle-board scenarios in retail / healthcare frontline.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Whiteboard (this note)** | 2D collaborative canvas for sticky notes, ink, shapes | [[Microsoft Mesh]] / Loop / Miro | Web-and-Teams-first 2D canvas. Bundled in M365 commercial SKUs at no add-on cost. |
| **[[Microsoft Mesh]]** | 3D immersive meeting / event spaces | Whiteboard | Mesh is the 3D virtual-event surface (avatars, immersive rooms, custom environments) — different metaphor. Mesh is included with [[Teams Premium]] for immersive spaces; Whiteboard is included broadly across M365 SKUs. |
| **[[Microsoft Loop]]** | Modular workspaces and components | Whiteboard | Loop is structured workspace + reusable components; Whiteboard is freeform 2D canvas. Different abstractions for different workflows. |
| **Miro / Figjam / Mural** | Third-party collaborative canvases | Whiteboard | Whiteboard's differentiator is bundle economics + Teams meeting embedding + Microsoft tenant governance. Miro/Figjam/Mural have deeper feature sets, broader template ecosystems, and stronger non-Microsoft-shop adoption. |
| **Surface Hub** | Microsoft collaboration display hardware | Whiteboard | Surface Hub is a hardware product running Whiteboard + Teams; Whiteboard is the software. Customers adopting Surface Hub are buying both. |

## External links

- [Microsoft Whiteboard help & learning](https://support.microsoft.com/whiteboard)
- [Use Whiteboard in Teams meetings](https://support.microsoft.com/en-us/office/use-whiteboard-in-microsoft-teams-7a6e7218-e9dc-4ccc-89aa-b1a0bb9c31ee)
- [Whiteboard storage in OneDrive](https://learn.microsoft.com/en-us/microsoftteams/manage-whiteboard)
