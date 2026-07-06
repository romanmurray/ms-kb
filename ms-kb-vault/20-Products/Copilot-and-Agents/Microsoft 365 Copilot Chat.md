---
type: product
suite: Copilot
category: ai
pillars: [Copilot]
deployment-model: [cloud]
in-skus: [M365-Copilot, M365-Copilot-Business]
aliases: [Copilot Chat, M365 Copilot Chat]
part-of:
  - "[[Microsoft Graph]]"
provides:
  - "[[Copilot Studio]]"
  - "[[Anthropic Claude in Copilot]]"
included-in:
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 Business Standard]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 F1]]"
  - "[[Microsoft 365 F3]]"
  - "[[Office 365 E1]]"
  - "[[Office 365 E3]]"
  - "[[Office 365 E5]]"
  - "[[Office 365 F3]]"
  - "[[Microsoft 365 A1]]"
  - "[[Microsoft 365 A3]]"
  - "[[Microsoft 365 A5]]"
  - "[[Microsoft Teams Essentials]]"
  - "[[Microsoft Teams Enterprise]]"
  - "[[Microsoft Teams Rooms Pro]]"
tags: [product, copilot, ai]
url: https://m365copilot.com
---

# Microsoft 365 Copilot Chat

> Web-grounded AI chat surface **included at no additional cost** for users with eligible Microsoft 365 commercial subscriptions, protected by **Enterprise Data Protection (EDP)**. The on-ramp into the Microsoft 365 Copilot family — *not* a substitute for the full [[Microsoft 365 Copilot]] $30/u/mo add-on, which adds in-app embedding (Word / Excel / PowerPoint / Outlook / Teams), work-mode tenant grounding via [[Microsoft Graph]], deep-reasoning agents (Researcher, Analyst), Copilot Notebooks, Copilot Search, and seeded agent capacity.

## What it is

A no-additional-cost AI chat experience for eligible commercial M365 users. Web-grounded by default (Bing index), enterprise-data-protected (no prompt/response retention for Microsoft model training, tenant-isolated). The cheapest path to get users hooked on AI inside the M365 compliance boundary; the upgrade trigger to the paid $30 Copilot license is when users want (a) Copilot *inside* the Office apps, (b) work-mode tenant grounding, or (c) the deep-reasoning agents.

## Cost model

- **Chat: included at no additional cost** for users with an eligible Microsoft 365 commercial subscription (see [Included in licenses](#included-in-licenses) below).
- **Agents** (built in [[Copilot Studio]] and surfaced inside Copilot Chat for unlicensed users): pay-as-you-go via Copilot Credits, or prepaid Copilot Credit packs ($200/pack/month per 25,000 credits).
- Microsoft 365 Copilot **licensed** users do not consume Copilot Credits for agent usage in employee-facing scenarios — agent usage is included in the M365 Copilot USL up to fair-usage limits.

## Included in licenses

Copilot Chat is included at no additional cost in:

- 🎫 [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard]] / [[Microsoft 365 Business Premium]]
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 F1]] / [[Microsoft 365 F3]]
- 🎫 [[Office 365 E1]] / [[Office 365 E3]] / [[Office 365 E5]] / [[Office 365 F3]]
- 🎫 [[Microsoft 365 A1]] / [[Microsoft 365 A3]] / [[Microsoft 365 A5]] (faculty + student per Microsoft eligibility)
- 🎫 [[Microsoft Teams Essentials]] / [[Microsoft Teams Enterprise]] / [[Microsoft Teams Rooms Pro]]
- 🎫 M365/O365 F1/F3/G3/G5 in GCC, GCC High, and DoD (subprocessor restrictions apply — see Anthropic Claude in Copilot note for govt-cloud limits)

## July 2026 enhancements + Analytics

Since July 2026 (packaging rollout June 2026, complete by August 1, 2026), Microsoft's M365 pricing-and-packaging update added **Copilot Chat enhancements** — inbox and calendar awareness, plus Word, Excel, and PowerPoint agents inside Copilot Chat — and **Copilot Chat Analytics** to the M365/O365 suite SKUs listed above (O365 E1/E3/E5, M365 E3/E5, F1/F3, Business Basic/Standard/Premium, the "no Teams" variants, and government equivalents). Two precision points:

- The enhancements ride on those **suite SKUs specifically** — not on every surface where base Copilot Chat appears. Standalone Teams SKUs (Essentials / Enterprise / Rooms Pro) and education A-tier were not part of the July 2026 packaging wave; users there keep base Copilot Chat without the enhancements.
- **Copilot Chat Analytics** (usage analytics for Chat, included with the suite SKUs since July 2026) is not the same as **Copilot Analytics**, the adoption/governance surface bundled with the paid $30 [[Microsoft 365 Copilot]] license. Base chat remains web-grounded either way — the enhancements add inbox/calendar awareness and the Office-app agents, not full work-mode tenant grounding.

## Provides

- Web-grounded chat (Bing index) with EDP isolation
- Image generation (DALL-E class via OpenAI)
- File upload + summarize/Q&A on uploaded documents
- Agents authored in [[Copilot Studio]] surfaced inside Chat (PAYG via Copilot Credits for unlicensed users)
- Multi-model: OpenAI GPT family + Anthropic Claude (admin-toggleable, default ON in commercial cloud outside EU/EFTA/UK — see [[Anthropic Claude in Copilot]])

## Where it surfaces

- **Web:** [m365copilot.com](https://m365copilot.com)
- **Microsoft 365 Copilot app** (desktop, web, mobile)
- **Microsoft Teams** chat / channels / calling / meetings
- **Microsoft Edge** sidebar
- **Outlook** (classic / new) sidebar
- Pinned to the navigation bar of M365 apps by default for eligible users (cannot be unpinned in M365 apps as of January 28, 2026)

## Not the same as

| | What it is | Confuses with | Distinction |
|---|---|---|---|
| **Microsoft 365 Copilot Chat** (this note) | Included-at-no-additional-cost web-grounded chat with EDP for eligible M365 commercial users | [[Microsoft 365 Copilot]] | Chat is the on-ramp. **The $30 paid Copilot license is what unlocks** in-app Copilot (Word/Excel/PowerPoint/Outlook/Teams), work-mode tenant grounding, [[Researcher Agent]], [[Analyst Agent]], Copilot Notebooks, Copilot Search, SharePoint Advanced Management, Copilot Analytics, and seeded agent capacity. Chat alone has none of these. |
| **[[Microsoft 365 Copilot]]** | $30/u/mo paid add-on layered on top of an eligible M365 subscription | Copilot Chat | Different procurement axis: paid add-on, not seeded entitlement. Includes everything Chat has *plus* the in-app surfaces, tenant grounding, Researcher/Analyst, Notebooks, and seeded agent capacity. |
| **[[Microsoft Copilot]]** (consumer) | Free consumer chat at copilot.microsoft.com | Copilot Chat (commercial) | Consumer Copilot has **no Enterprise Data Protection**, no tenant grounding, no commercial agreement. Different surface, different terms. **Do not direct enterprise users to copilot.microsoft.com** — they lose EDP isolation. |
| **[[Microsoft Copilot Pro]]** | Consumer / personal $20/mo subscription (now superseded by [[Microsoft 365 Premium]] for new customers) | Copilot Chat | Consumer SKU; not for commercial deployment, no EDP. |
| **[[Researcher Agent]] / [[Analyst Agent]]** | Deep-reasoning agents inside the Copilot experience | Copilot Chat | Researcher and Analyst are agent surfaces *inside* the Copilot app for users with the **paid $30 Copilot license**. Copilot Chat alone shows the agent picker but Researcher/Analyst themselves are paid-license-only. |
| **Copilot Notebooks** | Project-collaboration surface (paid Copilot license required) | Chat threads | Notebooks are persistent project-scoped workspaces grounded against selected sources; Chat threads are ephemeral conversational. Different surface, different license tier. |
| **SharePoint Advanced Management / Copilot Analytics** | Paid-Copilot governance + adoption surfaces | Copilot Chat admin | These are governance/analytics features bundled with the **paid $30 Copilot license** — not with Chat. Customers who only have Chat (no paid Copilot seats) don't get SAM or Copilot Analytics. |
| **Custom Copilot Studio agents** | Tenant-built agents grounded in custom data | Copilot Chat default behavior | Default Chat is web-grounded only. Tenant-grounded agents require either (a) a paid M365 Copilot license (which adds work-mode tenant grounding), or (b) a [[Copilot Studio]] agent that the user invokes from inside Chat (consumes Copilot Credits if the user is unlicensed). |

## VAR positioning

- **Chat is the demo surface — use it to sell the $30.** Every eligible M365 customer already has Copilot Chat at no additional cost. Don't pitch Chat itself; pitch the *upgrade path*. Get users hooked on the EDP-protected web chat in week one, then articulate the upgrade trigger when they hit the wall (in-app Copilot, tenant grounding, Researcher/Analyst). The upsell motion is "you've used Chat, here's what the $30 license adds you don't have."
- **The "no additional cost" framing is the key phrase.** Don't say "free" — Chat is bundled with eligible commercial M365 subscriptions, not free-standing. The framing matters because Chat's EDP and commercial agreement *come from the underlying M365 subscription*; without that, Chat doesn't exist for the user. Users on personal Microsoft accounts get [[Microsoft Copilot]] (consumer, no EDP), not Chat.
- **Researcher / Analyst / Notebooks are the upgrade triggers worth demoing.** When a Chat user repeatedly hits the wall on multi-step research or data analysis, that's the upsell moment. Demo Researcher (multi-step web + tenant research) and Analyst (data analysis grounded in Excel + connected data) on a paid trial seat — those are the differentiated capabilities vs ChatGPT Enterprise that Chat alone doesn't surface.
- **Tenant grounding is the second upgrade trigger.** Chat is web-only; the moment a user wants Chat to answer "what's in my last quarter's email about the Acme deal," they need the paid Copilot license for work-mode (or a Copilot Studio agent on Copilot Credits as a partial bridge).
- **Agents on Copilot Credits is a real architecture for unlicensed users.** Customers with mixed populations (some users paid Copilot, some not) can author [[Copilot Studio]] agents that surface inside Chat for unlicensed users — the unlicensed-user path metered via Copilot Credits ($200/pack/month per 25,000 credits or PAYG). This is a legitimate cost-control architecture for tenant-grounded scenarios where buying $30/u/mo Copilot for everyone isn't economic.
- **Chat is government-cloud-eligible (subprocessor caveats apply).** F1/F3/G3/G5 in GCC, GCC High, and DoD are listed in Microsoft eligibility — but Anthropic Claude is unavailable in government clouds (no FedRAMP yet) per [[Anthropic Claude in Copilot]]. Government tenants get OpenAI GPT only; no Claude toggle.
- **EDP boundary is the real differentiator vs ChatGPT Enterprise.** Chat queries / responses don't leave the Microsoft compliance boundary; no training on tenant data; aligned with the customer's existing M365 DPA. For customers who already trust Microsoft for email + files, putting AI chat under the same DPA is a smaller compliance lift than vetting a separate AI vendor.

## Talking points

- Included at no additional cost with eligible M365 commercial subscriptions — not "free," tied to the underlying M365 sub
- The on-ramp, not a substitute for the $30 Copilot license — Chat alone has no in-app Copilot, no tenant grounding, no Researcher/Analyst/Notebooks
- EDP-protected, tenant-isolated, no training on tenant data
- Multi-model: OpenAI GPT + Anthropic Claude (admin-toggleable; Claude unavailable in government clouds)
- Agents in Chat: M365 Copilot users get seeded capacity; unlicensed users metered via Copilot Credits

## External links

- [Microsoft 365 Copilot Chat overview (Microsoft Learn)](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-chat)
- [Minimum requirements for Copilot Chat](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-chat-requirements)
- [Enterprise Data Protection in Copilot Chat](https://learn.microsoft.com/en-us/copilot/microsoft-365/enterprise-data-protection)
