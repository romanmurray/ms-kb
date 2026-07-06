---
type: product
suite: M365
category: productivity
pillars: [Office-365]
deployment-model: [cloud]
in-skus: [M365-Apps-Business, M365-Business-Basic, M365-Business-Standard, M365-F3, O365-E1, O365-E3, O365-F3]
aliases: [Outlook, Outlook for Windows, Outlook on the web, OWA]
part-of:
  - "[[Microsoft 365]]"
provides:
  - "[[Email and calendaring]]"
related:
  - "[[Exchange Online]]"
  - "[[Microsoft Teams]]"
  - "[[Microsoft Bookings]]"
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
tags: [product, m365, office-app, email-client]
url: https://learn.microsoft.com/en-us/outlook/
---

# Microsoft Outlook

> Email and calendar client. Included in nearly every M365 SKU. Microsoft is migrating users from "classic" Win32 Outlook to "new" Outlook for Windows, which shares its codebase with Outlook on the web.

## What it is

The Microsoft 365 email + calendar client, shipped as five distinct surfaces:

- **New Outlook for Windows** — GA August 2024; built on the Outlook on the web codebase. Currently the default for many tenants and net-new installs; still gaining feature parity with classic Outlook (PST file support, COM add-ins, offline behavior).
- **Classic Outlook (Win32)** — the legacy desktop client, ships with M365 Apps and Office 2024 LTSC. Supported through at least the end of the M365 Apps mainstream lifecycle; Microsoft has not announced a hard sunset date.
- **Outlook for Mac** — single client; no "new vs classic" split on macOS.
- **Outlook on the web (OWA)** — browser client at outlook.office.com; the codebase that the new Outlook for Windows inherits.
- **Outlook Mobile** — iOS and Android. Outlook Lite (Android only) is a consumer-tier slim client targeted at emerging markets.

The new-Outlook transition is opt-in by tenant policy today; admins can pin classic, allow toggle, or default to new.

## Part of

- ⬆ Suite: [[Microsoft 365]]

## Provides these features

- [[Email and calendaring]]

## Included in licenses

- 🎫 [[Microsoft 365 Apps for Business]]
- 🎫 [[Microsoft 365 Business Standard]] / [[Microsoft 365 Business Premium|Premium]]
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5|E5]] / [[Microsoft 365 E7|E7]]
- 🎫 [[Office 365 E3]] / [[Office 365 E5|E5]]
- 🎫 [[Microsoft 365 F3]] (web + mobile only; 2 GB Exchange Online mailbox)

## Web-only in

- [[Microsoft 365 Business Basic]], [[Office 365 E1]] — Outlook on the web only; no Win32 / Mac desktop install rights
- [[Microsoft 365 F1]] — Outlook on the web only; F1 has no [[Exchange Online]] mailbox, so Outlook is mainly used for shared/calendar resource access

## Integrates with

- [[Exchange Online]] — the server side; commercial Outlook scenarios assume an EXO mailbox
- [[Microsoft Teams]] — calendar interop, Teams Meeting add-in
- [[Microsoft Bookings]] — calendar surfacing
- [[Microsoft 365 Copilot]] — draft, summarize, suggest replies in Outlook

## Copilot integration

- Draft emails, summarize threads, and suggest replies require [[Microsoft 365 Copilot]]
- Per-app Outlook agents are gated by both the global Anthropic-subprocessor admin toggle (Jan 7 2026) and the separate "Copilot in M365 apps with Anthropic models" toggle (April 3 2026); see the Anthropic-in-Copilot dated stanzas in `MEMORY.md` for region/default-state nuance

## Talking points

- New Outlook for Windows is the strategic client; classic Outlook is supported but no longer the default direction. Add-in vendors and PST-heavy users are the most common reasons to pin classic.
- F1 has no mailbox — frontline customers expecting full Outlook on F1 are buying the wrong tier.
- Outlook for Mac runs the new-Outlook codebase already; there is no "classic Outlook for Mac" parity conversation.

## Not the same as

- **[[Exchange Online]]** — the mailbox/server side. Outlook is the client; EXO is the service it talks to.
- **Outlook.com** — Microsoft's consumer email service. Different SLA, different identity, different tenant boundary.

## External links

- [Outlook help & learning](https://support.microsoft.com/outlook)
- [New Outlook for Windows overview](https://learn.microsoft.com/en-us/outlook/new-outlook/)
