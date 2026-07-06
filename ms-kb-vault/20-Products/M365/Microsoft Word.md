---
type: product
suite: M365
category: productivity
pillars: [Office-365]
deployment-model: [cloud]
in-skus: [M365-Apps-Business, M365-Business-Basic, M365-Business-Standard, M365-F3, O365-E1, O365-E3, O365-F3]
aliases: [Word, Microsoft Word, Word for the web]
part-of:
  - "[[Microsoft 365]]"
  - "[[Microsoft 365 Apps for enterprise]]"
  - "[[Microsoft 365 Apps for Business]]"
related:
  - "[[OneDrive for Business]]"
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
tags: [product, m365, office-app, document-creation]
url: https://support.microsoft.com/word
---

# Microsoft Word

> The Office word-processor — desktop, web, and mobile. Bundled in essentially every commercial M365/O365 SKU from Apps for Business upward. Desktop install rights track the parent SKU's M365 Apps entitlement (E3+, O365 E3+, F3); Business Basic / O365 E1 / F1 are web-and-mobile only.

## What it is

Word is shipped as four surfaces with shared `.docx` file format and tight feature parity at the body level — divergence is mostly in advanced authoring, add-ins, and offline behavior:

- **Word for Windows** — full desktop client, ships with [[Microsoft 365 Apps for enterprise]] / [[Microsoft 365 Apps for Business]]. COM add-ins, VSTO, full macro support. Channel cadence (Current / Monthly Enterprise / Semi-Annual Enterprise) is set at the M365 Apps level — see the parent note for IT implications.
- **Word for Mac** — single desktop client; no "new vs classic" split. Tracks Windows feature roadmap with a typical lag of one to two channel cycles.
- **Word for the web** — browser client at office.com / word.cloud.microsoft, served from the same OneDrive / SharePoint backing store as desktop. Real-time co-authoring is the default web experience.
- **Word Mobile (iOS, Android)** — touch-first client; included in the per-user 5-PCs / 5-tablets / 5-phones device entitlement.

Web Word is included in **every** M365/O365 commercial SKU; desktop install rights track the parent SKU's [[Microsoft 365 Apps for enterprise]] entitlement.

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

- [[Microsoft 365 Business Basic]], [[Office 365 E1]], [[Microsoft 365 F1]] — Word for the web only. F1 customers expecting full desktop Word are mis-tiered.

## Integrates with

- [[OneDrive for Business]] / SharePoint — backing store for AutoSave, version history, real-time co-authoring
- [[Sensitivity Labels]] — Microsoft Information Protection labels apply at save time; classification persists with the document
- Word add-ins ecosystem — JavaScript add-ins via the Office.js API (web-compatible) and legacy VSTO/COM add-ins (Windows desktop only)
- [[Microsoft 365 Copilot]] — draft, rewrite, summarize, agent surfacing in the Word pane

## Copilot integration

What a [[Microsoft 365 Copilot]] license actually adds in Word:

- **Draft with Copilot** — generate a first-pass document from a prompt, optionally grounded in referenced files (`/` referencing pulls in OneDrive/SharePoint docs the user can already access)
- **Rewrite** — rewrite a selected paragraph for tone, length, or audience
- **Summarize** — short summary of a long document, surfaced in the Copilot pane
- **Agents in the Copilot pane** — pinned Copilot Studio agents and tenant-grounded research agents render alongside Word; project-team agents authored in [[Copilot Studio]] can read context from the open document
- **Anthropic Claude routing** — Claude is available as the Copilot reasoning model in Word via the **"Copilot in M365 apps with Anthropic models"** admin toggle (introduced 2026-04-03; default-on in commercial cloud outside EU/EFTA/UK; default-on for EU/EFTA/UK tenants created after 2026-03-25; default-off for older EU/EFTA/UK tenants). Both this toggle AND the global Anthropic-subprocessor toggle (introduced Jan 7 2026) must be on for Claude to route in Word. Unavailable in GCC, GCC High, DoD.

## Talking points

- Web Word is in every commercial M365/O365 SKU; desktop install rights are the upgrade trigger from Business Basic / O365 E1 / F1 into [[Microsoft 365 Apps for Business]] or O365 E3+.
- Real-time co-authoring is a Word web-and-desktop feature on OneDrive/SharePoint-stored docs — local-disk `.docx` files don't co-author.
- Add-in compatibility is the most common reason customers pin classic deployment paths: web Word supports JavaScript add-ins (Office.js); VSTO / COM add-ins are Windows-desktop-only.
- Sensitivity-label enforcement at save time is a [[Microsoft 365 E5|E5]] / [[Microsoft 365 E7|E7]] differentiator vs E3 — E3 has labels but no DLP enforcement on label conditions.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Word (this note)** | Subscription Word, all surfaces | Office LTSC Word | Subscription gets continuous feature updates and Copilot integration; LTSC Word is perpetual, no new features after GA, no Copilot. |
| **Word for the web** | Browser client | Word desktop | Web Word is in every M365/O365 SKU; desktop is gated on M365 Apps entitlement. Web has fewer add-ins, no VSTO/COM. |
| **Wordpad / Notepad** | Bundled Windows text editors | Word | Wordpad was retired in Windows 11 24H2 (Sept 2024); Microsoft's positioning is to use web Word for free editing. |

## External links

- [Word help & learning](https://support.microsoft.com/word)
- [Word for the web](https://www.office.com/launch/word)
- [Office add-ins overview](https://learn.microsoft.com/en-us/office/dev/add-ins/overview/office-add-ins)
