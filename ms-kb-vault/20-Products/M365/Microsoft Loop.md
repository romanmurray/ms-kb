---
type: product
suite: M365
category: collaboration
pillars: [Office-365]
deployment-model: [cloud]
in-skus: [M365-Business-Basic, M365-E3, O365-E1]
aliases: [Loop, Microsoft Loop, Loop components]
part-of:
  - "[[Microsoft 365]]"
related:
  - "[[Microsoft Teams]]"
  - "[[Microsoft Outlook]]"
  - "[[Microsoft Word]]"
  - "[[Microsoft OneNote]]"
  - "[[Microsoft Whiteboard]]"
  - "[[OneDrive for Business]]"
  - "[[Microsoft 365 Copilot]]"
included-in:
  - "[[Microsoft 365 Apps for Business]]"
  - "[[Microsoft 365 Business Standard]]"
  - "[[Microsoft 365 Business Premium|Premium]]"
  - "[[Microsoft 365 F3]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5|E5]]"
  - "[[Microsoft 365 E7|E7]]"
  - "[[Office 365 E3]]"
  - "[[Office 365 E5|E5]]"
tags: [product, m365, collaboration, co-creation]
url: https://learn.microsoft.com/en-us/microsoft-365/loop/loop-overview
---

# Microsoft Loop

> Co-creation surface — modular components that stay in sync wherever they're shared, organized into pages and (where tenant-enabled) workspaces. Loop is **three things at once**: the **Loop app** (workspaces and pages), **Loop components** (live content blocks embedded across [[Microsoft Teams]] / [[Microsoft Outlook]] / [[Microsoft Word]] / [[Microsoft OneNote]] / [[Microsoft Whiteboard]]), and **Loop workspaces** (project hubs — tenant-policy-gated; not all customers have these enabled).

## What it is

Three nested primitives:

- **Loop components** — atomic units of live content (lists, tables, paragraphs, tasks, voting tables, kanban). A component lives once at a URL and renders identically across surfaces; edits in any surface update everywhere. **Universally enabled** in commercial M365 SKUs above Business Basic / O365 E1.
- **Loop pages** — flexible documents that aggregate components, prose, embeds, and links. Live in the Loop app or in a Loop workspace.
- **Loop workspaces** — project hubs that aggregate Loop pages around a topic; cross-team collaboration. **Tenant-policy-gated**; eligibility depends on tenant configuration, region, and license SKU.

## Workspace eligibility (the most-asked Loop question)

Loop components are universally available; Loop **workspaces** are gated. Eligibility per Microsoft's Loop service description:

- **Commercial cloud, default** — Workspaces enabled when admin opts in via Cloud Policy Service or Loop policy. Many tenants do not have workspaces enabled by default.
- **Frontline (F1 / F3)** — limited; workspace participation may be restricted to read or unavailable depending on policy.
- **Government clouds (GCC / GCC High / DoD)** — workspaces availability lags commercial cloud; verify against current MS Learn before promising.
- **Personal / consumer** — separate Loop experience exists for personal Microsoft accounts; not the commercial product.

For customers asking "do we have Loop workspaces?" — the answer is "components yes; workspaces depend on tenant policy and SKU." The Cloud Policy Service / Loop admin policy in M365 admin center controls workspace creation per user group.

## Storage architecture

- **Loop components** — stored in the **creator's [[OneDrive for Business]]** as `.fluid` / `.loop` files. Sharing follows OneDrive permissions; the component travels via its URL. Component edits roundtrip through OneDrive.
- **Loop workspaces** — stored in **Microsoft Syntex containers** (a SharePoint Embedded backing store). This is a different storage model from regular SharePoint sites; admins manage Loop workspaces through Loop policies, not SharePoint admin.
- **Loop pages inside the Loop app** — stored in the user's OneDrive (private pages) or in Syntex containers (workspace pages).

For governance / DLP / sensitivity-label scope:

- OneDrive-backed Loop content (components, private pages) inherits OneDrive policies
- Syntex-container-backed workspaces are governed through Loop / Syntex admin tooling, distinct from SharePoint site governance

## Surfaces — components live everywhere

A Loop component renders the same way across all surfaces. Insert / edit a component in:

- **Loop app** (loop.microsoft.com) — the home base for components, pages, and workspaces
- **[[Microsoft Teams]] chat** — paste a component into a chat; it renders inline and updates live for all participants
- **[[Microsoft Outlook]] email** — embed a component in an email; recipients see and edit the same live block
- **[[Microsoft Word]] for the web** — Loop components are embeddable; Word pages are convertible to Loop pages
- **[[Microsoft OneNote]]** — Loop components embed in OneNote pages
- **[[Microsoft Whiteboard]]** — Loop components can be placed on a whiteboard canvas

## Part of

- ⬆ Suite: [[Microsoft 365]]

## Included in licenses

- 🎫 [[Microsoft 365 Apps for Business]]
- 🎫 [[Microsoft 365 Business Standard]] / [[Microsoft 365 Business Premium|Premium]]
- 🎫 [[Microsoft 365 F3]]
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5|E5]] / [[Microsoft 365 E7|E7]]
- 🎫 [[Office 365 E3]] / [[Office 365 E5|E5]]

Loop components are universally enabled in these SKUs; Loop workspaces are tenant-policy-gated within them.

## Integrates with

- [[Microsoft Teams]] — components in chat; meetings; channel posts
- [[Microsoft Outlook]] — components in email body
- [[Microsoft Word]] — embeddable in Word documents; Word ↔ Loop page conversion
- [[Microsoft OneNote]] — embeddable in OneNote pages
- [[Microsoft Whiteboard]] — embeddable on whiteboard canvases
- [[OneDrive for Business]] — backing store for components and private pages
- [[Microsoft 365 Copilot]] — Loop is one of Copilot Chat's prompt-result rendering surfaces; "Generate a draft" can output a Loop page that the user can immediately collaborate in

## Copilot integration

What [[Microsoft 365 Copilot]] adds in Loop:

- **Generate page from prompt** — Copilot Chat output rendered as an editable Loop page (rather than a static chat message); users can immediately collaborate
- **Brainstorm and Q&A components** — AI-assisted authoring inside Loop pages
- **Anthropic Claude routing** — Claude is available as the Copilot reasoning model for Loop-grounded chat experiences via the same dual-toggle gate as the rest of M365 Apps (the "Copilot in M365 apps with Anthropic models" toggle introduced 2026-04-03 + the global Anthropic-subprocessor toggle from Jan 7 2026); regional default-state per the M365 Apps Anthropic stanza

## Talking points

- The first Loop conversation with a customer is **components vs workspaces**: components are universally enabled in commercial M365; workspaces depend on tenant policy. Don't promise workspaces before checking the customer's admin settings.
- Loop components are the strategic surface — they make it possible to have one source of truth for a list/task that lives in Teams, Outlook, and Word simultaneously. The cross-surface synchronization is the main value proposition.
- Loop is the prompt-result rendering surface for Copilot Chat when "make this collaborative" is the right answer. For customers using Copilot, Loop is the natural collaboration container.
- Workspace storage is in **Syntex containers**, not regular SharePoint sites — admins asking about "where do Loop workspaces show up in SharePoint admin" should be told they're a separate storage layer with separate admin tooling.
- Loop ↔ OneNote are complementary, not competitors. OneNote is the long-form notebook (offline, ink-first); Loop is the modular co-creation canvas (online, component-shareable). Both ship in M365.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Loop (this note)** | Co-creation surface with components, pages, workspaces | OneNote / Notion / Confluence | Loop's differentiator is the cross-surface live component — not a notebook, not a wiki. |
| **[[Microsoft OneNote]]** | Free-form notebook | Loop | OneNote is sections + pages + ink, offline-capable; Loop is modular components rendered live across Teams/Outlook/Word. Different abstractions; both ship in M365. |
| **SharePoint sites / pages** | Org-wide content portal | Loop workspaces | SharePoint is the durable portal layer with full governance + permissions; Loop workspaces are project-team-scale Syntex-container hubs. SharePoint admin doesn't govern Loop workspaces. |
| **Notion** | Modular wiki + notebook + database hybrid | Loop | Notion has deeper database + automation features and broader template ecosystem; Loop's edge is M365 surface integration (live components in Teams chat, Outlook email, Word). Direct competitive replacement is rare; usually each is chosen for different workflows. |
| **Confluence** | Atlassian wiki | Loop | Confluence is permanent-knowledge-base territory (engineering, internal docs); Loop is real-time collaboration (working sessions, project hubs). Different jobs. |
| **Loop personal experience** | Consumer Loop on personal MSA | Microsoft Loop (commercial) | Personal Microsoft account, separate from commercial; consumer experience. Don't conflate. |

## External links

- [Microsoft Loop documentation](https://learn.microsoft.com/en-us/microsoft-365/loop/loop-overview)
- [Loop admin and policy](https://learn.microsoft.com/en-us/microsoft-365/loop/loop-compliance-summary)
- [Microsoft Loop app](https://loop.microsoft.com)
