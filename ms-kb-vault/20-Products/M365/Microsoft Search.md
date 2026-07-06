---
type: product
suite: M365
category: productivity
pillars: [Office-365]
deployment-model: [cloud]
aliases: [MS Search, Microsoft Search in Bing]
part-of:
  - "[[Microsoft 365]]"
related:
  - "[[Microsoft 365 Copilot]]"
  - "[[Microsoft Graph]]"
  - "[[SharePoint Online]]"
  - "[[OneDrive for Business]]"
  - "[[Exchange Online]]"
  - "[[Microsoft Teams]]"
  - "[[Work IQ]]"
included-in:
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 Business Standard|Standard]]"
  - "[[Microsoft 365 Business Premium|Premium]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5|E5]]"
  - "[[Microsoft 365 E7|E7]]"
  - "[[Microsoft 365 F1]]"
  - "[[Microsoft 365 F3]]"
  - "[[Office 365 E1]]"
  - "[[Office 365 E3]]"
  - "[[Office 365 E5|E5]]"
  - "[[Office 365 F3]]"
tags: [product, m365, search]
url: https://learn.microsoft.com/en-us/microsoftsearch/overview-microsoft-search
---

# Microsoft Search

> Enterprise search across M365 (SharePoint, OneDrive, Teams, Outlook, Office.com). Personalized, security-trimmed, and the same index that grounds [[Microsoft 365 Copilot]].

## What it is

The unified search bar across Microsoft 365 surfaces — SharePoint Online, OneDrive, Outlook, Teams, Office.com, the Microsoft 365 admin center, and Bing when signed in with a work account. Backed by the [[Microsoft Graph]] index, security-trimmed at query time so users only see results they have permission to view.

## Three brands, one product family

Customers regularly conflate three names that all refer to the same underlying index:

- **Microsoft Search** — the search experience inside M365 surfaces (SharePoint, Outlook, Teams, OneDrive, Office.com). The default and most-used flavor.
- **Microsoft Search in Bing** — the same security-trimmed work results, surfaced inside `bing.com` when a user is signed in with a work account. Mixes work results above public web results. Some tenants disable this via Edge / browser policy; Microsoft has been deprioritizing it as Copilot subsumes the cross-surface search story.
- **Bing for Business / Bing Enterprise** — legacy brand, now subsumed under "Microsoft Search in Bing." Don't carry forward the older name in customer-facing documents.

The Copilot-grounded retrieval layer (retrieval-augmented generation behind Copilot Chat / Copilot in Word / Copilot in M365) reads the **same** [[Microsoft Graph]] + Connectors index — different surface, same backing data.

## Part of

- ⬆ Suite: [[Microsoft 365]]

## Included in licenses

Microsoft Search rides on the Graph index — no separately-licensed workload. Included in any commercial M365 / O365 SKU with SharePoint Online or Exchange Online:

- 🎫 [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard|Standard]] / [[Microsoft 365 Business Premium|Premium]]
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5|E5]] / [[Microsoft 365 E7|E7]]
- 🎫 [[Microsoft 365 F1]] / [[Microsoft 365 F3]] (search bar is often the primary M365 UX for frontline)
- 🎫 [[Office 365 E1]] / [[Office 365 E3]] / [[Office 365 E5|E5]] / [[Office 365 F3]]

## Microsoft Graph Connectors

Connectors ingest third-party content (file shares, ServiceNow, Salesforce, Confluence, custom systems) into the Microsoft Graph index so it shows up in Microsoft Search **and** in Copilot grounding.

- **Free tier (any M365 tenant)** — limited number of connections + per-connection item ceiling; useful for proof-of-concept and small-volume sources. Verify current limits at design time — Microsoft has moved these.
- **M365 Copilot tenants** — Copilot licenses include a higher-quota Connectors entitlement scoped to Copilot grounding (item ceiling counted per user-licensed). Don't double-count against the free tier.
- **Connectors Premium / consumption** — paid tier for tenants needing higher ingestion volume than the Copilot entitlement covers. Microsoft has shifted between flat per-user pricing and item-count-based consumption pricing — verify the current model in the Copilot admin center at quote time.

The licensing here moves frequently; treat any specific dollar figure as point-in-time and re-verify on the live Microsoft pricing pages.

## Admin-center configuration

Search admin lives in the Microsoft 365 admin center under **Settings → Search & intelligence**:

- **Verticals** — custom search tabs (e.g. "Files," "People," "Sites," tenant-defined verticals like "Policies" or "HR").
- **Bookmarks** — manually pinned answers; surface above organic results when the query matches keywords (the canonical "go to the IT helpdesk page" pattern).
- **Acronyms** — tenant-defined glossary (e.g. "PSO = Professional Services Org"). Surfaces inline in search results and is consumed by [[Microsoft 365 Copilot]] for prompt expansion.
- **Q&A** — curated question/answer pairs. Higher-effort than bookmarks but reads more naturally in the result UX.
- **Locations / Floor plans** — for room and location queries.
- **Personal results / activity signals** — driven by Graph activity (recent Office documents, Teams chats, Outlook collaboration); not directly admin-tunable.

Bookmarks + acronyms + Q&A are also surfaced into Copilot grounding, so investing in Search curation directly improves Copilot answer quality.

## Search vs Copilot grounding

Same index, different surfaces:

| | Microsoft Search | Copilot grounding |
|---|---|---|
| **Query input** | Keyword / phrase | Natural-language prompt; Copilot decomposes into sub-queries |
| **Output** | Permission-trimmed result list (UI) | LLM-generated response with citations to the same retrieved passages |
| **Index** | [[Microsoft Graph]] + Connectors | [[Microsoft Graph]] + Connectors (identical) |
| **Personalization** | User activity signals; bookmarks/acronyms/Q&A | Same signals + Copilot's [[Work IQ]] reasoning layer |
| **License** | Included in any SharePoint-bearing M365/O365 SKU | Requires [[Microsoft 365 Copilot]] |

This is why investments in Search curation (bookmarks, acronyms, vertical tuning, Connectors content cleanup) compound — they improve both the keyword search UX and Copilot's answer quality.

## Integrates with

- [[Microsoft 365 Copilot]] — Copilot grounding reads the Graph index that Search exposes
- [[Microsoft Graph]] — the underlying API + index
- [[SharePoint Online]] / [[OneDrive for Business]] / [[Exchange Online]] / [[Microsoft Teams]] — primary first-party content sources
- [[Work IQ]] — Copilot's reasoning/grounding layer; consumes from the same index

## Talking points

- "Search and Copilot are the same data, different surfaces" — the strongest one-liner. Investing in bookmarks, acronyms, and Connector content quality improves both.
- Connectors pricing is volatile — never quote a specific Connectors Premium price without re-verifying.
- F1 / F3 frontline users get full Microsoft Search; the search bar is often the primary M365 UX for those personas.
- Microsoft Search in Bing exists but is no longer the strategic emphasis; Copilot has absorbed most of the cross-surface story.

## Not the same as

- **[[Microsoft 365 Copilot]]** — a separately-licensed product. Search is the index/retrieval layer that Copilot grounds against; Copilot is the LLM-driven response layer on top.
- **[[Work IQ]]** — Copilot's reasoning + memory layer (Data + Memory + Inference). Reads from the same Graph + Connectors index but is a Copilot-only construct, not a Search successor.
- **Bing.com (public)** — the consumer web search. Microsoft Search in Bing surfaces work results inside the same UI when users are signed in, but the underlying systems and data boundaries are different.

## External links

- [Microsoft Search docs](https://learn.microsoft.com/en-us/microsoftsearch/overview-microsoft-search)
- [Graph Connectors overview](https://learn.microsoft.com/en-us/graph/connecting-external-content-connectors-overview)
