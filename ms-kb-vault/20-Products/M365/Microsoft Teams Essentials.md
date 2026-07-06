---
type: product
suite: M365
category: collaboration
pillars: [Office-365]
deployment-model: [cloud]
aliases: [Teams Essentials]
part-of:
  - "[[Microsoft 365]]"
related:
  - "[[Microsoft Teams]]"
vendor: Microsoft
status: ga
provides:
  - "[[Microsoft Teams|Teams]]"
tags: [product, m365, collaboration, teams, smb, standalone-sku]
url: https://www.microsoft.com/en-us/microsoft-teams/essentials
---

# Microsoft Teams Essentials

> **SMB-tier standalone Teams SKU** for small businesses that want Teams (chat, meetings, video) *without* a full M365 suite. List pricing: **$4.00 USD/user/month** (annual). Multiple industry sources cite a $4 → **$4.50/user/month** increase effective July 2026, but this is not confirmed on Microsoft's own pages as of this writing; the Microsoft 2026 packaging-updates FAQ explicitly excludes standalone Teams SKUs from the July 1, 2026 pricing changes, so treat the $4.50 figure as unverified pending a direct Microsoft announcement. Inverse of [[Microsoft Teams Enterprise]]: Essentials has meaningful **feature caps** (30-hour meeting length, 300 participants, 10 GB/user cloud storage) and is missing enterprise controls — no Entra ID P1 identity, no advanced admin, no Teams Phone eligibility, no Teams Premium, no M365 Copilot eligibility. Positioned against **Zoom One Basic / Pro** and **Google Meet (Google Workspace Business Starter)** for the "we just want video meetings and chat" SMB buyer who has no M365 loyalty.

## What it is

The entry-level Teams SKU for small businesses. Built to compete with Zoom and Google Meet at the low end, not to serve as a lightweight version of enterprise Teams. Microsoft's positioning is explicit: **Teams Essentials is for SMB customers who need meetings and chat, don't need Office apps, and don't have a corporate email system.**

**What's included:**

- Unlimited group chat, 1:1 chat, file sharing in chat
- Meetings: up to **30 hours** per meeting (meaningful — beats the free tier's 60-minute cap), up to **300 participants**
- **10 GB** cloud storage per user (vs. 1 TB in Business Standard)
- Microsoft Whiteboard, collaborative annotations in meetings
- Phone and web support
- Entra ID (free tier) for identity

**What's NOT included (vs. Business Basic at $6/user/month):**

- No custom-domain business email (no Exchange Online mailbox) — biggest gap
- No SharePoint Online (no intranet, no team sites)
- No OneDrive for Business (the 10 GB is Teams storage, not OneDrive)
- No Office apps — not even the web versions of Word/Excel/PowerPoint
- No advanced admin controls (no Teams Premium eligibility, no Intune, no Purview)
- No Teams Phone eligibility — Teams Essentials cannot be upgraded with the Phone add-on; customer must step up to Business Basic or higher
- No [[Microsoft 365 Copilot]] eligibility — Copilot requires a qualifying base SKU (Business Basic / Standard / Premium, E3, E5), not Essentials

## Part of

- ⬆ Suite: [[Microsoft 365]]
- 🎫 Available as a **standalone SMB SKU** — not bundled into any larger plan (if a customer has Business Basic or higher, they already have Teams at no additional cost)
- ❌ **Not** a valid base for Teams Phone, Teams Premium, M365 Copilot, Intune, or Entra ID P1/P2 add-ons

## Included in licenses

<!-- Populated by enrich.py from reverse links. Teams Essentials is a standalone SKU — "included in" is effectively itself. -->

## Provides these features

- [[Microsoft Teams|Teams]] chat and channels
- Video meetings (30 hr / 300 participants)
- 10 GB cloud storage per user (for Teams content)
- Microsoft Whiteboard integration
- Meeting recording and transcription (within Teams Essentials limits)
- Teams desktop, web, and mobile apps

## Teams Essentials vs. Business Basic — the $2 decision

Essentials at $4 → Business Basic at **$6/user/month** (standing list price, not re-verified this session — confirm at quote time). A $2 delta. For that $2, the customer gets:

- **Custom-domain business email** (Exchange Online with 50 GB mailbox)
- **SharePoint Online** (team sites, intranet, document libraries)
- **OneDrive for Business** (1 TB per user, vs. 10 GB total in Essentials)
- **Office web apps** (browser-based Word / Excel / PowerPoint)
- **Eligibility for Teams Phone, Microsoft 365 Copilot, Intune, and Defender for Business**

**Rule of thumb:** Essentials is only the right SKU if the customer explicitly wants just Teams *and* uses Gmail (or another external email) *and* has no ambition to add Microsoft productivity apps later. In practice, more than half of "I just want Teams Essentials" conversations end with the customer buying Business Basic because the $2/user/month upsell is easily justified by email + the upgrade path to Phone/Copilot/security.

## Integrates with

- [[Microsoft Teams]] — same product engine as enterprise Teams, just with feature caps enforced by the Essentials license
- External email (Gmail, custom IMAP) — since Essentials has no Exchange, customers bring their own email; Teams calendar integrates via iCal/Google Calendar in varying fidelity
- Microsoft 365 Business Basic/Standard/Premium — seamless upgrade path; customer reassigns to a higher SKU and Teams continues working with additional features unlocked

## Talking points (VAR lens)

- **Teams Essentials is a price point, not a product tier.** Microsoft built it to have a $4/user/month answer on the price-comparison sheet against Zoom and Google Meet. Most mid-market VARs never quote it — Business Basic is a better deal for almost every customer with Microsoft affinity. The customers Essentials genuinely fits are SMBs with existing Gmail, no M365, and a single use case (video meetings).
- **Possible July 2026 price lift: $4 → $4.50/user/month.** Multiple industry sources cite this change but it's not confirmed on Microsoft's own pages — the Microsoft 2026 packaging-updates FAQ explicitly excludes standalone Teams SKUs from the July 1 pricing changes, so the $4.50 figure is **unverified**. Watch for a direct Microsoft announcement before quoting the increase to customers.
- **The Essentials → Business Basic upsell is one of the cleanest SMB conversations in the Microsoft catalog.** $4 → $6 for email, file storage, Office web apps, and add-on eligibility. If the customer is on Essentials and uses *any* Microsoft Office documents (even opening attachments), the upgrade math works. Primary objection is "we already have Gmail" — answer is "you can keep Gmail, use Business Basic for everything else, or migrate email later."
- **Essentials has a hard ceiling on expansion — no Teams Phone, no Copilot, no Intune, no Defender.** This is the main trap. A customer starts on Essentials, grows, wants to add Teams Phone for calling — the quote comes back "need to move to Business Basic first." Explain this at the initial sale so the customer isn't surprised 18 months later.
- **10 GB total storage is an Essentials-specific cliff.** That's *total storage for Teams content*, not OneDrive per user — and 10 GB fills up fast for a 5-person team using Teams channels for file sharing. When storage is the bottleneck, the answer is Business Basic (1 TB OneDrive per user, plus SharePoint Online), not storage add-ons on Essentials.
- **Microsoft Teams free tier exists and is often the better answer for very small shops.** Teams Free gives 1:1 chat, 60-minute group meetings, up to 100 participants, 5 GB cloud storage. For a 3-person startup, Teams Free covers the use case. Essentials becomes the right answer around 5-10 users when meeting-length caps and participant limits start to bite.
- **No standalone Entra tenant / Exchange means no real "enterprise" controls.** Conditional Access, MFA-enforcement, Purview DLP, Defender — none of these work with Essentials. If the customer asks any compliance or security question beyond "does it have passwords?" — Essentials is the wrong SKU. Step up to Business Premium or E3.

## External links

- [Microsoft Teams Essentials product page](https://www.microsoft.com/en-us/microsoft-teams/essentials)
- [Compare Teams plans for business](https://www.microsoft.com/en-us/microsoft-teams/compare-microsoft-teams-home-options)
- [Teams Essentials service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/teams-service-description)
