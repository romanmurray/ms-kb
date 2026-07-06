---
type: product
suite: M365
category: productivity
pillars: [Office-365]
deployment-model: [cloud]
in-skus: [M365-Apps-Business, M365-Business-Standard]
aliases: [Publisher, MS Publisher]
part-of:
  - "[[Microsoft 365]]"
  - "[[Microsoft 365 Apps for enterprise]]"
  - "[[Microsoft Access]]"
  - "[[Microsoft 365 Business Standard]]"
  - "[[Microsoft 365 Business Premium|Premium]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 F1]]"
  - "[[Microsoft 365 F3]]"
  - "[[Microsoft 365 Apps for Business]]"
related:
  - "[[Microsoft Word]]"
  - "[[Microsoft Excel]]"
vendor: Microsoft
status: ga
tags: [product, m365, productivity, legacy, deprecated]
url: https://support.microsoft.com/en-us/office/microsoft-publisher-will-no-longer-be-supported-after-october-2026-ee6302a2-4bc7-4841-babf-8e9be3acbfd7
---

# Microsoft Publisher

> ⚠️ **End of support: after October 13, 2026.** Microsoft is fully retiring Publisher — this is a **hard cutoff**, not maintenance mode. After the date, Microsoft 365 subscribers **lose installation access entirely**: Publisher will be removed from M365, won't install, and **cannot open or edit `.pub` files** via any subscription. Perpetual Office LTSC 2021 (mainstream support ends October 13, 2026) keeps working unsupported as a last-resort escape hatch. Office LTSC 2024 already **does not include Publisher** — the deprecation was announced there first. Microsoft's explicit recommendation: **convert every `.pub` file to PDF and Word before October 13, 2026.**

## What it is

A Windows-only desktop publishing application for small-business print collateral — flyers, brochures, business cards, postcards, newsletters, calendars, catalogs. Born 1991, essentially feature-frozen since 2016-2018, shipped inside Microsoft 365 Apps for enterprise and Microsoft 365 Apps for Business for decades. The proprietary `.pub` file format is closed: no other application reads or writes it natively, which makes the October 2026 cutoff a genuine data-access problem rather than just a software-availability problem.

**Key constraints to know up front:**
- **Windows only.** No Mac build, no web client, no mobile app — ever.
- **`.pub` is a dead-end format.** No cross-vendor read support. Word can *import* `.pub` files with varying fidelity, but nothing else opens them natively.
- **Leading indicator already shipped: Office LTSC 2024 does not include Publisher.** The on-prem perpetual release dropped it first (2024); Microsoft 365 follows in October 2026.

## Part of

- ⬆ Suite: [[Microsoft 365]]
- 📦 Ships inside: [[Microsoft 365 Apps for enterprise]] **through October 13, 2026 only**. Same SKU pattern as [[Microsoft Access]] — included in [[Microsoft 365 Business Standard]] / [[Microsoft 365 Business Premium|Premium]] / [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]]. **Not** in [[Microsoft 365 Business Basic]] (no desktop apps), **not** in [[Microsoft 365 F1]] / [[Microsoft 365 F3]] (frontline desktop tier is web/mobile only), and **not** in [[Microsoft 365 Apps for Business]]. Already **removed from Office LTSC 2024**; perpetual **Office LTSC 2021** persists (unsupported after October 1, 2026) as the last-resort fallback.

## Included in licenses

<!-- Populated by enrich.py from reverse links. Expected targets: Microsoft 365 Business Standard, Microsoft 365 Business Premium, Microsoft 365 E3, Microsoft 365 E5, Microsoft 365 E7. NOT Microsoft 365 Business Basic, NOT Microsoft 365 F1/F3, NOT Microsoft 365 Apps for Business. Reverse-links in plan notes should be removed in a vault cleanup pass after October 13, 2026. -->

## Migration path (Microsoft's current recommendation)

There is **no single replacement**. Publisher's use cases scatter across multiple products:

- **[[Microsoft Word]]** — text-heavy layouts: newsletters, simple brochures, announcements. Microsoft's explicit fallback for most Publisher workloads.
- **[[Microsoft PowerPoint]]** — single-page, precise-positioning designs: one-pagers, signage, posters, flyers. Better than Word for anything that needs exact element placement.
- **Microsoft Designer** (web app, part of M365) — Microsoft's **narrative successor** for marketing-style content: AI-assisted templates for business cards, flyers, social-media graphics. Not a full Publisher replacement but the product Microsoft points to for the "visual marketing content" use case.
- **Microsoft Create** (templates.office.com / create.microsoft.com) — template library Microsoft recommends for business cards, calendars, brochures, flyers, envelopes, labels. Templates render into Word, PowerPoint, or Designer.
- **Canva, Affinity Publisher, Adobe InDesign** — the honest answer for **commercial print work** (CMYK, bleeds, imposition, PDF/X export, typography precision). Microsoft has no product in that tier, has never had one.

**Microsoft's official conversion recommendation (from the Support article):**

1. **For archival / viewing:** `File → Save As → PDF` every `.pub` file before October 13, 2026. After the cutoff, M365 subscribers can't open the source files to convert them.
2. **For ongoing editing:** convert `.pub` → PDF → Word. Layout shifts are expected.
3. **For bulk conversion:** Microsoft publishes a PowerShell script that automates `.pub` → PDF across a directory tree.

## Integrates with

- [[Microsoft Word]] — Word can import `.pub` files directly (lossy), the standard fallback for files that need to stay editable
- [[Microsoft Excel]] — mail-merge data source for Publisher catalogs, address labels, form letters
- Printers and commercial print shops — via PDF export (standard PDF, not PDF/X for commercial print)

## Talking points (VAR lens)

- **The October 13, 2026 cutoff is a billable event.** Any customer with `.pub` files in production — every K-12 school, nonprofit, small church, local government office, HR department — needs a Publisher discovery and conversion sprint before the date. This is a legitimate VAR service offering, not a fire drill: inventory `.pub` files, categorize by active-use vs. archival, run bulk PDF conversion on archives, rebuild genuinely-active files in Word or Designer.
- **Office LTSC 2024 already dropping Publisher is the canary.** That happened in 2024, ahead of the Microsoft 365 cutoff. Any customer on the perpetual track who thinks "we'll just stay on LTSC forever" has already lost Publisher — they just may not have noticed yet because LTSC 2021 still has it.
- **Office LTSC 2021 is the last-resort conservation plan, not a long-term answer.** Perpetual LTSC 2021 includes Publisher 2021 and keeps functioning after October 2026, unsupported. Fine for an archival workstation that sits offline and opens historical `.pub` files; **not** fine as a general-purpose conservation strategy — it's an unsupported, unpatched, Windows-only artifact.
- **Convert-to-PDF is sufficient for the vast majority of `.pub` files.** Most Publisher files in the wild are one-off flyers or newsletters that were printed once and never edited again. PDF archival preserves visual fidelity and is the right answer for 80%+ of files. Editable rebuild is only worth the effort for actively-maintained templates (recurring newsletter, repeating event flyer).
- **`.pub` → other-format conversion is genuinely lossy.** Fonts substitute, positioning shifts, embedded OLE objects break, commercial-print settings (bleed, registration marks, color profiles) don't survive. Set the customer's expectation up front: this is a best-effort rebuild, not a migration.
- **Microsoft Designer is the narrative successor, not a universal answer.** For marketing/social content with AI-assisted generation, Designer is where Microsoft is investing. For commercial-print work (trade-show collateral, packaging, books), the honest VAR answer is **Canva, Affinity Publisher, or Adobe InDesign** — Microsoft has no product in that tier.
- **Business Basic / F1 / F3 customers never had Publisher.** Common support trap: frontline or web-only customers call worried about the Publisher cutoff. Answer is "your plan doesn't include Publisher, never did — no action needed." Don't panic a customer about software they never had.

## External links

- [Microsoft Publisher will no longer be supported after October 2026 (Microsoft Support)](https://support.microsoft.com/en-us/office/microsoft-publisher-will-no-longer-be-supported-after-october-2026-ee6302a2-4bc7-4841-babf-8e9be3acbfd7)
- [Overview of Office LTSC 2024](https://learn.microsoft.com/en-us/office/ltsc/2024/overview) — Publisher is not included
- [Microsoft Designer](https://designer.microsoft.com) — narrative successor for marketing content
- [Microsoft Create (templates)](https://create.microsoft.com) — Microsoft's recommended template library for Publisher replacements
