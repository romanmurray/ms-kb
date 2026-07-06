---
type: feature
category: ai
in-skus: [M365-Copilot]
aliases: [Microsoft 365 Copilot Pages, Pages]
provided-by:
  - "[[Microsoft 365 Copilot]]"
  - "[[Microsoft 365 Copilot Chat]]"
included-in:
  - "[[Microsoft 365 Copilot]]"
  - "[[Microsoft 365 Copilot Chat]]"
related-features:
  - "[[Microsoft Loop]]"
  - "[[Microsoft Teams]]"
tags: [feature, ai, copilot, collaboration]
url: https://support.microsoft.com/en-us/topic/get-started-with-microsoft-365-copilot-pages-6674bd51-9ff5-42c4-9256-44d9428a726f
---

# Copilot Pages

> Persistent, shareable canvas for multiplayer human-AI collaboration — Copilot chat output becomes an editable document people can iterate on together. Pages files are `.page` files stored in the same user-owned SharePoint Embedded container that backs Loop My workspace and Copilot Notebooks.

## Provided by

- [[Microsoft 365 Copilot]] (paid add-on — full work-grounded authoring)
- [[Microsoft 365 Copilot Chat]] (included at no additional cost with eligible M365 subscriptions)

## Related features

- [[Microsoft Loop]] — separate product, separate admin policy, but **shares the same SharePoint Embedded user-owned container** with Copilot Pages and Copilot Notebooks. Pages and Loop can be enabled or disabled independently of each other.
- [[Microsoft Teams]] (Pages can be brought into Teams chats and channels)

## Pages vs Loop — separate products, shared storage container

Per Microsoft's current admin documentation, **Copilot Pages and Copilot Notebooks are independent of Loop** — admins control them with a distinct Cloud Policy (*Create and view Copilot Pages and Copilot Notebooks*), separate from Loop's *Create Loop workspaces in Loop* and *Create and view Loop files in Microsoft apps that support Loop* policies. The earlier "Pages are Loop components under the hood" framing is now stale. What's true today:

- Pages, Loop My workspace, and Copilot Notebooks all use **one user-owned SharePoint Embedded container per user**. Disabling either Pages or Loop creation alone won't prevent the container from being created — the other surface can still trigger creation.
- To **embed a Copilot Page as an interactive Loop component** in Teams, Outlook, Whiteboard, OneNote, or the Loop application, Loop components must be enabled in the tenant. Without Loop, Pages remain interactive only inside the Microsoft 365 Copilot app and supported chat experiences; outside those, they fall back to hyperlinks.
- Storage counts toward the tenant's overall SharePoint quota.

## Included in licenses

Copilot-gated (not in base M365/O365 SKUs). Available with either:

- 🎫 [[Microsoft 365 Copilot]] — paid add-on, Pages with work-grounded Copilot authoring
- 🎫 [[Microsoft 365 Copilot Chat]] — included at no additional cost with eligible M365 subscriptions; Pages available with enterprise data protection, but grounding in tenant content requires agents (pay-as-you-go via Copilot Studio Messages) or the full Copilot add-on

## External links

- [Get started with Microsoft 365 Copilot Pages](https://support.microsoft.com/en-us/topic/get-started-with-microsoft-365-copilot-pages-6674bd51-9ff5-42c4-9256-44d9428a726f)
