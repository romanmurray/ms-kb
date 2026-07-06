---
type: feature
category: platform
in-skus: []
aliases: [Graph API, Microsoft Graph API]
related-features:
  - "[[Microsoft Graph Connectors]]"
  - "[[Work IQ]]"
tags: [feature, platform, api, copilot-grounding]
url: https://learn.microsoft.com/en-us/graph/overview
---

# Microsoft Graph

> Unified REST API and data fabric across Microsoft 365 — mail, files, chat, people, calendar, presence, planner, identity, devices, and more — exposed through a single endpoint at `graph.microsoft.com`. **Universal substrate, not a license-gated SKU-tier capability.** Every M365/O365 commercial tenant gets Graph API access; the SKU determines which entities the calling user can read or write (e.g., a user's mailbox requires a mail-bearing license; SharePoint sites require SharePoint entitlement) but the API itself isn't a feature to be "added" via a higher-tier SKU. **OAuth 2.0 + Microsoft Entra ID** for auth — apps register in Entra, request scoped permissions (delegated or app-only), and get tokens that mediate every Graph call.

## Where it surfaces

- **[[Microsoft 365 Copilot]] grounding** — Copilot reads user mail, files, chat history, calendar context, and people graph through Graph to ground responses in the user's work context.
- **[[Microsoft Search]]** — federates Graph queries (and external [[Microsoft Graph Connectors|Copilot connector]] content) into the unified search experience across Office.com, SharePoint, Outlook, Teams, and Bing (work account).
- **[[Microsoft Graph Connectors]]** — third-party data ingestion path that writes into the Graph index alongside native M365 entities.
- **[[Work IQ]]** — Copilot's grounding/intelligence layer reads from Graph for files, emails, meetings, chats, people, and business systems.
- **[[Copilot Studio]]** — agents authored in Copilot Studio call Graph APIs through Work IQ MCP servers (Mail, Calendar, Teams, SharePoint, OneDrive, Word, User) for Microsoft 365 data access.
- **[[Viva Insights]]** — productivity and wellbeing analytics aggregate from Graph signals (calendar density, email patterns, meeting load, focus time).
- **Custom and ISV apps** — every M365-integrated app (Adobe, Salesforce, ServiceNow, Workday, in-house tooling) reaches M365 data through Graph; PowerShell modules, the Graph Explorer, and the Microsoft Graph SDKs (.NET, Java, Python, JavaScript, Go, PHP, Ruby) all wrap the same REST surface.

## Related features

- [[Microsoft Graph Connectors]] — bring third-party content into the Graph index and Microsoft Search
- [[Work IQ]] — Copilot's MCP-server-exposed reading layer over Graph

## External links

- [Microsoft Graph overview](https://learn.microsoft.com/en-us/graph/overview)
- [Graph permissions reference](https://learn.microsoft.com/en-us/graph/permissions-reference)
- [Microsoft Graph SDKs](https://learn.microsoft.com/en-us/graph/sdks/sdks-overview)
- [Graph Explorer](https://developer.microsoft.com/en-us/graph/graph-explorer)
