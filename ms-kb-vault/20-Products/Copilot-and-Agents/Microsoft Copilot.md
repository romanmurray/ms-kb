---
type: product
suite: Copilot
category: ai
pillars: [Copilot]
deployment-model: [cloud]
aliases: [Copilot Free, Copilot consumer, Bing Chat, Copilot for consumers]
related:
  - "[[Microsoft Copilot Pro]]"
  - "[[Microsoft 365 Copilot Chat]]"
  - "[[Microsoft 365 Copilot]]"
  - "[[Anthropic Claude in Copilot]]"
tags: [product, copilot, consumer, ai]
url: https://copilot.microsoft.com/
---

# Microsoft Copilot (consumer)

> Microsoft's **free consumer-grade AI chat assistant** — web, mobile, and Windows. The successor to Bing Chat (renamed February 2024). Runs on OpenAI GPT models + Anthropic Claude. **No enterprise data protection**, **no tenant grounding** — aimed at individual consumers, not businesses.

## What it is

- Free web chat at [copilot.microsoft.com](https://copilot.microsoft.com/)
- Mobile apps (iOS, Android)
- Windows 11 integration (Copilot key + Copilot app, built-in)
- Sidebar integration in [[Microsoft Edge]]
- Backed by [[Microsoft Graph]] for search/context, **but** no tenant-data grounding — Copilot (consumer) only knows what you put in the chat window and what it finds on the open web

## Cost model

- **Free** — no license required, Microsoft account sign-in optional (anonymous use supported with reduced rate limits)
- **Paid upgrade (historical): [[Microsoft Copilot Pro]]** was the $20/user/month consumer tier — **discontinued October 2025**. Replaced by **Microsoft 365 Premium** at $19.99/user/month (bundles [[Microsoft 365 Family]] + the former Copilot Pro features: priority GPT capacity, faster image generation, Copilot in desktop Office apps). Pre-existing Copilot Pro subscribers migrate at renewal. See [[Microsoft Copilot Pro]] for the retirement-notice detail.

## Not the same as

This is **the most confused SKU in the Copilot family**. Clear distinctions:

| Copilot variant | Price | Tenant grounding | Enterprise Data Protection | Apps embedded |
|---|---|---|---|---|
| **[[Microsoft Copilot]]** (this note) | Free | ❌ No | ❌ No | Web / Edge / Windows |
| **[[Microsoft Copilot Pro]]** (retired Oct 2025) | Was $20/user/mo — now rolled into **Microsoft 365 Premium** ($19.99) | ❌ No | ❌ No | Formerly: personal M365 apps (now part of M365 Premium) |
| **[[Microsoft 365 Copilot Chat]]** | Included at no additional cost (for eligible M365 commercial users) | Optional (agent-based) | ✅ Yes | Web / Edge, no app embedding |
| **[[Microsoft 365 Copilot]]** | $30/user/mo (commercial add-on) | ✅ Yes | ✅ Yes | Word / Excel / PowerPoint / Outlook / Teams |

**Watch for:** customers saying "we already have Copilot — it's free." If they mean the consumer product (this note), that's **not a substitute** for M365 Copilot — no tenant data, no enterprise controls, no app embedding. The free product is a sales demo, not an enterprise deployment.

## Where it surfaces

- **Web:** [copilot.microsoft.com](https://copilot.microsoft.com/)
- **Windows 11:** Copilot key (dedicated keyboard key on new PCs), Copilot app (inbox since 2024)
- **Edge:** sidebar Copilot
- **Mobile:** Copilot iOS + Android apps
- **Skype:** sunset — Copilot replaced the Bing Chat presence in Skype before Skype itself was retired

## Model diversity (2026)

- Defaults to OpenAI GPT-4-class models
- **Anthropic Claude** is now selectable for certain tasks (see [[Anthropic Claude in Copilot]]) — same model-flexibility story as [[Microsoft 365 Copilot]]

## VAR positioning

- **The free demo wedge:** use the consumer Copilot as a zero-friction "feel what Copilot can do" demo before quoting the $30 [[Microsoft 365 Copilot]] commit. Customers can kick the tires in five minutes without provisioning.
- **The "we already have Copilot" objection:** every VAR hits this. The free product is consumer-only — no tenant data grounding, no Enterprise Data Protection, no embedding in Word/Excel/Outlook. Use the disambiguation table above to reset the conversation onto M365 Copilot Chat (no additional cost for eligible M365 commercial users, with Enterprise Data Protection) or M365 Copilot ($30 full embed).
- **Do NOT recommend consumer Copilot for business use.** Anything typed into it goes to Microsoft without tenant-boundary controls. For commercial use at no additional cost, point customers at [[Microsoft 365 Copilot Chat]] — same zero-cost entry, with Enterprise Data Protection.
- **Copilot Pro is retired (Oct 2025).** Customers still asking for "Copilot Pro" are usually either (a) consumers who should be pointed at **Microsoft 365 Premium** ($19.99, bundles Family + former Pro features), or (b) business users who actually need [[Microsoft 365 Copilot]] (commercial, $30/user, with EDP + app embedding).

## Related

- [[Microsoft Copilot Pro]] — consumer paid tier (retired Oct 2025)
- [[Microsoft 365 Copilot Chat]] — commercial equivalent with Enterprise Data Protection
- [[Microsoft 365 Copilot]] — full commercial embedded experience
- [[Anthropic Claude in Copilot]] — model-flexibility feature (cross-Copilot)

(This note is part of the Microsoft Copilot umbrella — see the suite note in `10-Suites/` for the full family taxonomy. Self-reference kept out of frontmatter to avoid graph self-loop.)

## External links

- [Microsoft Copilot (consumer) home](https://copilot.microsoft.com/)
- [Copilot product page (Microsoft)](https://www.microsoft.com/en-us/microsoft-copilot)
- [Copilot in Windows docs (Microsoft Learn)](https://learn.microsoft.com/en-us/copilot/)
- [Copilot Pro consumer subscription](https://www.microsoft.com/en-us/store/b/copilotpro)
