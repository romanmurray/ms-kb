---
type: product
suite: M365
category: productivity
pillars: [Office-365]
deployment-model: [cloud]
in-skus: [M365-Apps-Business, M365-Business-Basic, M365-Business-Standard, O365-E1, O365-E3]
aliases: [OneNote, Microsoft OneNote]
part-of:
  - "[[Microsoft 365]]"
  - "[[Microsoft 365 Apps for enterprise]]"
  - "[[Microsoft 365 Apps for Business]]"
related:
  - "[[OneDrive for Business]]"
  - "[[Microsoft Teams]]"
  - "[[Microsoft Loop]]"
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
tags: [product, m365, office-app, note-taking]
url: https://support.microsoft.com/onenote
---

# Microsoft OneNote

> Free-form digital notebook — sections, pages, ink, embedded files, and audio. Bundled in every commercial M365/O365 SKU that ships Office apps. The note-taking surface that absorbs unstructured content; complementary to (not competitive with) [[Microsoft Loop]] for project workspaces.

## What it is

OneNote is shipped as four surfaces with shared `.one` notebook format. Microsoft consolidated to a single client app on Windows in 2023 (the long-running "OneNote vs OneNote 2016" duality is over):

- **OneNote for Windows** — the consolidated modern client (formerly "OneNote for Windows 10" + "OneNote 2016" merged into one). Ships with [[Microsoft 365 Apps for enterprise]] / [[Microsoft 365 Apps for Business]]. Full ink, audio recording, file embedding, OCR.
- **OneNote for Mac** — single client; tracks Windows feature roadmap with typical lag.
- **OneNote for the web** — browser client at onenote.office.com; web-friendly subset of features.
- **OneNote Mobile (iOS, Android)** — touch-first; ink + camera capture.

Notebooks live on **OneDrive for Business** (personal notebooks) or **SharePoint document libraries** (shared notebooks). Co-authoring is real-time; offline edits sync when online.

## Part of

- ⬆ Suite: [[Microsoft 365]]
- Bundled into: [[Microsoft 365 Apps for enterprise]] / [[Microsoft 365 Apps for Business]]

## Included in licenses

- 🎫 [[Microsoft 365 Apps for Business]]
- 🎫 [[Microsoft 365 Business Standard]] / [[Microsoft 365 Business Premium|Premium]]
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5|E5]] / [[Microsoft 365 E7|E7]]
- 🎫 [[Office 365 E3]] / [[Office 365 E5|E5]]
- 🎫 [[Microsoft 365 F3]] (web + mobile)

Also free for consumer use without an M365 subscription (free OneDrive backing store, smaller storage quota).

## Web-only in

- [[Microsoft 365 Business Basic]], [[Office 365 E1]], [[Microsoft 365 F1]] — OneNote for the web only.

## Education tiers

- **Class Notebook** — teacher / student / collaboration / content-library section structure; integrated with [[Microsoft Teams]] for Education and Microsoft 365 Education A1/A3/A5 SKUs.
- **Staff Notebook** — admin / shared / collaboration / individual sections for school staff teams.

## Integrates with

- [[OneDrive for Business]] / SharePoint — notebook backing store
- [[Microsoft Teams]] — Notebook tab attaches a OneNote section directly into a Team channel
- [[Microsoft Loop]] — Loop components embed inside OneNote pages; Loop Workspaces are a separate (newer) project surface, not a OneNote replacement
- Outlook — "Send to OneNote" pulls email into a notebook; meeting-notes integration captures attendees + agenda
- [[Microsoft 365 Copilot]] — Recap, Plan, Draft, Summarize within OneNote pages

## Copilot integration

What a [[Microsoft 365 Copilot]] license actually adds in OneNote:

- **Recap** — summarize a long page or section into key points and action items
- **Plan** — generate a draft plan or outline from a prompt, embedded as a OneNote page
- **Brainstorm and Draft** — generate brainstorm lists or first-draft prose grounded in referenced files
- **Anthropic Claude routing** — Claude is available as the Copilot reasoning model in OneNote via the **"Copilot in M365 apps with Anthropic models"** admin toggle (introduced 2026-04-03; default-on in commercial cloud outside EU/EFTA/UK; default-on for EU/EFTA/UK tenants created after 2026-03-25; default-off for older EU/EFTA/UK tenants). Both this toggle AND the global Anthropic-subprocessor toggle (introduced Jan 7 2026) must be on for Claude to route in OneNote. Unavailable in GCC, GCC High, DoD.

## Talking points

- The "OneNote 2016 vs OneNote for Windows 10" split confused customers for years; that's resolved — there's now one OneNote app on Windows. Customers still asking which one to deploy can be told "just OneNote."
- OneNote and [[Microsoft Loop]] are complementary: OneNote is the long-form notebook (sections, pages, freeform ink), Loop is the modular workspace (components that flow across Teams chats, Outlook, Word). Neither replaces the other.
- Class Notebook is a strong attached-axis for Microsoft 365 Education sales — verify Teams for Education is in the deal.
- OneNote-on-SharePoint shared notebooks are the right default for team knowledge bases; OneNote-on-OneDrive is appropriate for personal note-taking.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **OneNote (this note)** | Free-form digital notebook | Loop / Word / Notes | Long-form notebook with sections + pages; ink-first; offline-capable. Different metaphor from Loop's modular component canvas. |
| **[[Microsoft Loop]]** | Modular workspaces and components | OneNote | Loop components are reusable across Teams/Outlook/Word; OneNote pages are notebook-bound. Loop Workspaces are tenant-policy-gated and newer. |
| **Outlook Notes / Sticky Notes** | Tiny inline notes | OneNote | Notes are short-form, single-line UI elements; OneNote is the durable notebook surface. |
| **Evernote / Notion / Obsidian** | Third-party note tools | OneNote | OneNote's differentiator is bundle economics + Office integration + free-tier with Microsoft account. |

## External links

- [OneNote help & learning](https://support.microsoft.com/onenote)
- [OneNote for the web](https://www.office.com/launch/onenote)
- [OneNote in Microsoft 365 Education](https://learn.microsoft.com/en-us/microsoft-365/education/deploy/onenote)
