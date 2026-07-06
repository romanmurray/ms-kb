---
type: product
suite: Azure
category: ai
pillars: [Azure]
deployment-model: [cloud]
aliases: [Bot Service, Bot Framework, Microsoft Bot Framework, Azure Bot Framework]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Copilot Studio]]"
  - "[[Azure AI Foundry]]"
  - "[[Microsoft Teams]]"
  - "[[Azure OpenAI Service]]"
vendor: Microsoft
status: ga
tags: [product, azure, ai, bots, legacy]
url: https://learn.microsoft.com/en-us/azure/bot-service/
---

# Azure Bot Service

> **Microsoft's pre-2023 conversational-AI platform — Azure Bot Service resource remains GA, but the SDK side has been archived.** Pairs the (now-archived) open-source **Bot Framework SDK** (C#, JavaScript, Python; Java SDK retired November 2023) with an Azure-hosted registration + channel-orchestration service that fans a single bot endpoint out to Microsoft Teams, Web Chat, Direct Line, Slack, Facebook Messenger, Telegram, Email, SMS, and ~10 other channels. **The Bot Framework SDK and Bot Framework Emulator are archived on GitHub — no longer updated or maintained — and Microsoft stopped servicing support tickets for the SDK on December 31, 2025.** Microsoft's current migration guidance for existing bots is the **[Microsoft 365 Agents SDK](https://github.com/Microsoft/Agents)** (C# / JavaScript / Python). For Teams-specific bots, the **Teams SDK (Teams AI Library)** is the recommended path. Greenfield work goes to [[Copilot Studio]] (low-code) or the M365 Agents SDK / [[Azure AI Foundry]] Agent Service (pro-code) — not Bot Service.

## What it is

Three things bundled under one product name:

- **Bot Framework SDK** (archived) — open-source libraries for building conversational logic in C#, JavaScript, Python, and Java (Java retired Nov 2023). Hosts bot logic anywhere (App Service, Functions, Container Apps, Kubernetes, on-prem). **Archived on GitHub as of late 2025; no longer updated or maintained; Microsoft support tickets discontinued Dec 31, 2025.** Existing bots continue to function but customers should plan migration to the Microsoft 365 Agents SDK using Microsoft's [migration guidance](https://aka.ms/bfmigrationguidance).
- **Azure Bot Service resource** — the Azure-hosted registration plane. Registers your bot endpoint, terminates inbound traffic from each channel, handles auth + token brokering, and forwards messages to your bot's HTTPS endpoint. Bot logic does *not* run here — this is the orchestration shim. The Azure resource itself remains operational; only the SDK and Emulator are archived.
- **Channels** — connectors to Microsoft Teams, Web Chat, Direct Line (REST API for embedding chat in custom apps), Slack, Facebook Messenger, Telegram, Email, SMS (via Twilio), and several deprecated/retired channels (Skype, Cortana, Kik). Teams is by far the dominant production channel.

**Bot Framework Composer** — visual authoring tool for declarative dialogs. Largely superseded by Copilot Studio's authoring canvas. New work should not start in Composer.

**Bot Framework Emulator** (archived) — local dev tool for testing bot endpoints; archived alongside the SDK.

## Pricing model

- **F0 (Free tier)** — 10K messages/month on standard channels, unlimited on Teams; suitable for development and small-volume pilots
- **S1 (Standard)** — premium-channel messages metered at **$0.50 per 1,000 messages** (Direct Line, Web Chat, Direct Line Speech); standard-channel messages (Teams, Slack, Facebook, etc.) free
- **Hosting cost is separate** — App Service / Functions / Container Apps for the bot endpoint is billed independently

Bot Service itself is cheap; the customer's actual cost driver is the compute hosting the bot logic plus any downstream services (LLM calls to AOAI, Search index queries, etc.).

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure Bot Service** (this note) | Legacy conversational-AI registration + channel-fan-out platform | [[Copilot Studio]] | Bot Service = pro-code SDK + Azure-hosted channel orchestration; the SDK and Emulator are now archived (Dec 2025), the Azure resource remains. Copilot Studio = low-code visual builder + managed runtime. **Microsoft's current guidance: Copilot Studio (low-code), Microsoft 365 Agents SDK (pro-code), or Foundry Agent Service (multi-agent / Azure-native).** Existing Bot Service deployments stay for install-base continuity. |
| **[[Copilot Studio]]** | Low-code agent builder | Bot Service | Copilot Studio absorbed Power Virtual Agents (Nov 2023) and is the supported low-code path. Direct successor for citizen-dev / business-user chatbot work. |
| **[[Azure AI Foundry]]** Agent Service | Pro-code multi-agent runtime on Azure | Bot Service | Foundry Agent Service is the modern pro-code alternative. Where Bot Framework SDK gave you raw conversational primitives, Foundry gives you agent loops, tool calling, model routing, evals, and Azure-native deployment. New pro-code agent work goes here. |
| **[[Microsoft 365 Copilot]]** | End-user Copilot in Word/Outlook/Teams | Bot Service | M365 Copilot is a packaged consumer SKU; Bot Service is a developer platform. Different conversation entirely. |
| **Bot Framework Composer** | Visual dialog authoring tool | Bot Service | Composer is the legacy authoring tool that pairs with the Bot Framework SDK. Largely superseded by Copilot Studio's canvas. Do not start new work in Composer. |
| **Power Virtual Agents** (retired name) | Pre-2023 low-code chatbot product | Bot Service / Copilot Studio | PVA was rebranded to Copilot Studio in November 2023. Customers who bought "Power Virtual Agents" now manage those bots in the Copilot Studio portal. |

**Rule of thumb:** if the customer already has a production Bot Framework SDK bot, leave it where it is and add LLM grounding via Azure OpenAI calls inside the existing bot logic. If the customer is *starting* a new chatbot, the answer is Copilot Studio (low-code) or Foundry (pro-code) — not Bot Service.

## Where it surfaces

- **Azure portal** → Azure Bot resource blade — registration, channel configuration, OAuth connections
- **Bot Framework Emulator** — local dev tool for testing bot endpoints
- **dev.botframework.com** — legacy registration portal, partly superseded by the Azure portal flow
- **Bot Framework SDK** on GitHub — `botbuilder-*` packages on NuGet, npm, PyPI, Maven

## VAR positioning

- **Migration conversation, not a sales conversation.** A customer asking about "Azure Bot Service" in 2026 almost always has an existing Bot Framework deployment and is wondering what to do with it. The answer is rarely "rip and replace" — Bot Service still works fine and Microsoft is not deprecating it. It's "leave it running, route new conversational features through Copilot Studio, and consider migrating to Foundry Agent Service when the bot needs multi-agent orchestration or modern model access." VAR value: migration assessment + phased modernization roadmap.
- **Existing bots can call AOAI directly.** A common modernization path: keep the Bot Framework SDK shell, swap the dialog logic for [[Azure OpenAI Service]] calls. Customer gets LLM-grade conversation without abandoning their channel investments. This is the cheapest "make our existing bot smarter" answer; it doesn't require a Copilot Studio migration.
- **Teams Channel is the only channel that really matters.** Bot Service's value historically was multi-channel reach (Teams + Slack + Facebook + SMS from one bot). In practice, most enterprise customers only use the Teams channel — the others are residual or never went to production. Greenfield Teams chatbots are now Copilot Studio territory.
- **Don't pitch Bot Service as the "pro-code" alternative to Copilot Studio.** That framing is outdated. The current pro-code answer is **Foundry Agent Service**, which has Azure-native deployment, agent loops, tool calling, evals, and model catalog access that Bot Framework SDK doesn't. Use Foundry for new pro-code work.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Copilot Studio]] — low-code successor for new conversational-agent builds
- [[Azure AI Foundry]] — pro-code successor; Foundry Agent Service is the modern runtime
- [[Microsoft Teams]] — dominant production channel for Bot Service deployments
- [[Azure OpenAI Service]] — common LLM upgrade path for existing Bot Framework bots

## External links

- [Azure Bot Service documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/bot-service/)
- [Bot Framework SDK on GitHub](https://github.com/microsoft/botframework-sdk)
- [Azure Bot Service pricing](https://azure.microsoft.com/en-us/pricing/details/bot-services/)
- [Bot Framework Emulator](https://github.com/microsoft/BotFramework-Emulator)
