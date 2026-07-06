---
type: feature
category: ai
in-skus: [M365-E7]
aliases: [Claude in Copilot, Claude Sonnet in Copilot, Claude Opus in Copilot, Anthropic in Copilot, Anthropic Claude]
provided-by:
  - "[[Microsoft 365 Copilot]]"
  - "[[Copilot Studio]]"
included-in:
  - "[[Microsoft 365 Copilot]]"
tags: [feature, ai, copilot, anthropic, claude, multi-model]
url: https://learn.microsoft.com/en-us/microsoft-365/copilot/connect-to-ai-subprocessor
---

# Anthropic Claude in Copilot

> Claude available as a selectable model across Microsoft 365 Copilot, Researcher, Copilot Studio, Power Platform, Agent Mode in Excel, and Word/Excel/PowerPoint agents. **Model lineup drifts faster than Microsoft Learn enumerates** — the Copilot lineup typically pairs a fast/general-query Sonnet-class model with a deep-reasoning Opus-class model; Haiku-class models aren't currently exposed in Copilot. Verify the current lineup against Microsoft 365 Copilot release notes at quote time. **Architecture shift (January 7, 2026):** Anthropic is now a Microsoft **subprocessor** — the legacy admin toggle that routed Claude traffic under Anthropic's separate commercial terms was deprecated. Claude now operates under Microsoft's Product Terms, Data Protection Addendum, Enterprise Data Protection framework, and Customer Copyright Commitment, same as any other Microsoft AI surface. Phased rollout completed by end of March 2026; UI indicators show when Claude is in use. **Data residency reality:** Anthropic models run on **AWS and GCP datacenters primarily in the US** — not on Azure — which is precisely why they're excluded from the EU Data Boundary and in-country processing commitments.

## Provided by

- [[Microsoft 365 Copilot]] — the primary end-user surface. Users can select Claude in Researcher and Agent mode for Excel; Copilot in M365 apps routes to Claude by default in eligible commercial regions (admin-controllable).
- [[Copilot Studio]] — agent builders explicitly select the model during agent creation. Additional controls for enabling Anthropic in Copilot Studio and Power Platform live in the Power Platform Admin Center.

## Included in licenses

Claude is **included at no additional cost** with eligible Microsoft 365 Copilot and Copilot Studio licenses — no metering, no add-on, no separate Anthropic contract required. The cost surface is access to the underlying Copilot SKU; Claude is a model option within that SKU, not a priced-on-top capability.

- 🎫 [[Microsoft 365 Copilot]] — Claude available in M365 Copilot (web/desktop/mobile), Researcher, Agent Mode in Excel, Word/Excel/PowerPoint agents
- 🎫 Copilot Studio license, Copilot Studio pay-as-you-go usage billing — Claude selectable as an agent model in Copilot Studio (Power Platform admin consent required)

⚠ **Region gating — two toggles, not one.** Anthropic access is governed by two separate M365 admin center settings as of April 2026:

- **Global Anthropic subprocessor toggle** (the January 7, 2026 setting). Gates Claude across Copilot Chat, Researcher, Copilot Studio, Power Platform, and Agent Mode in Excel. **Default ON in commercial cloud** outside EU/EFTA/UK. **Default OFF in EU/EFTA/UK** — admin opt-in required because Anthropic processing sits outside the EU Data Boundary and in-country processing commitments. Customers that previously opted into the legacy Anthropic terms (pre-January 2026) must re-opt into the new subprocessor toggle.
- **Copilot in M365 apps with Anthropic models** (the April 3, 2026 setting). Gates Claude specifically in the Copilot experiences inside **Excel and PowerPoint** — Word support adds in summer 2026 per Microsoft Learn, and Outlook/Teams aren't covered by this setting. Separate from the global subprocessor toggle. **Default ON for EU/EFTA/UK tenants created after March 25, 2026**; existing EU/EFTA/UK tenants should check Message Center for the rollout notice in their tenant. The two toggles are independent: enabling the global subprocessor doesn't automatically enable Copilot-in-apps Claude routing in EU/EFTA/UK, and vice versa.

**Not available at all:** GCC, GCC High, DoD (no FedRAMP certification yet), and sovereign clouds — no toggle appears, no path to enable. **Education tenancies:** Microsoft documentation doesn't currently specify whether Anthropic subprocessor rules differ for A3/A5 or education-specific tenants — treat as an open question and check with the customer's Microsoft account team at plan time.

Global admin role required to enable or disable tenant-wide; access can be scoped to specific users or Microsoft Entra security groups at provider level, enforced across Copilot and Copilot Studio.

⚠ **VAR framing — multi-model is the Copilot differentiator Microsoft now leads with.** Until late 2025 the Copilot pitch was "Microsoft's AI stack"; the Anthropic subprocessor model made multi-model a first-class Copilot feature alongside OpenAI. For customers deciding between Copilot and ChatGPT Enterprise, **model choice at no additional cost inside the enterprise compliance boundary** is the differentiator — the Anthropic-as-subprocessor architecture means Claude queries get the same DPA, CCC, and EDP treatment as any other Copilot traffic, without a separate Anthropic commercial agreement. **Gotchas for the conversation:** (1) Anthropic routing runs on AWS/GCP US datacenters, outside the EU Data Boundary — EU/EFTA/UK customers must explicitly opt in and accept the boundary exclusion, and the April 3 Copilot-in-apps setting is separate from the global subprocessor toggle so watch for the two-toggle gate there, (2) government cloud tenants can't use Claude at all pending FedRAMP, (3) Copilot Studio requires both M365 admin center enablement AND Power Platform admin center enablement — two-step gating for the agent-builder path, not a single flip, (4) education tenancy rules unspecified — don't quote Claude availability to edu customers without a Microsoft account-team confirmation.

## External links

- [Anthropic as a subprocessor for Microsoft Online Services (Microsoft Learn)](https://learn.microsoft.com/en-us/copilot/microsoft-365/connect-to-ai-subprocessor)
- [Copilot in Microsoft 365 apps with Anthropic models](https://learn.microsoft.com/en-us/copilot/microsoft-365/copilot-anthropic-apps)
- [Anthropic joins the multi-model lineup in Copilot Studio (announcement)](https://www.microsoft.com/en-us/microsoft-copilot/blog/copilot-studio/anthropic-joins-the-multi-model-lineup-in-microsoft-copilot-studio/)
