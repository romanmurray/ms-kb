---
type: product
suite: Security
category: ai
status: ga
pillars: [Security]
deployment-model: [cloud]
in-skus: [M365-E5]
aliases: [Security Copilot]
part-of:
  - "[[Microsoft Security]]"
related:
  - "[[Microsoft Defender XDR]]"
  - "[[Microsoft Sentinel]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Microsoft Purview]]"
  - "[[Microsoft Intune]]"
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
tags: [product, security, copilot, ai]
url: https://learn.microsoft.com/en-us/copilot/security/
---

# Microsoft Security Copilot

> **Generative-AI assistant for security and IT operations.** Embedded across Defender XDR, Sentinel, Entra, Purview, Intune, and Defender for Cloud — and surfaced in a standalone portal for cross-product workflows. Consumption-priced on **Security Compute Units (SCUs)** at **$4/SCU-hour provisioned + $6/SCU-hour on-demand overage**. **Bundled in [[Microsoft 365 E5]] and [[Microsoft 365 E7]] since January 1, 2026** — included monthly SCU allocation is **400 SCUs / 1,000 user licenses, capped at 10,000 SCUs/month**. Standalone capacity attach is no longer required for most E5 / E7 customers; the buy-decision is now "do you need more than the included allocation."

## What it is

Security Copilot is a generative-AI layer that runs *inside* the security and identity products SOC and IT analysts already use, and a standalone portal that ties cross-product workflows together. The product breaks down into three parts that all bill through the same SCU pool:

1. **Embedded experiences** — AI assist surfaces inside individual Microsoft security products (Defender XDR, Sentinel, Entra, Purview, Intune, Defender for Cloud). Analysts get summarization, KQL generation, script analysis, identity / risk explanations, and guided response without leaving the product they were working in.
2. **Standalone portal** — `securitycopilot.microsoft.com`, a chat-style workspace for cross-product investigations, custom prompts, **promptbooks** (saved multi-step prompt sequences), and session-based hunting that spans products. Used most by senior analysts and incident commanders coordinating multi-vendor investigations.
3. **Plugins** — extensibility layer that lets Security Copilot reach beyond Microsoft sources. First-party plugins for Microsoft products are pre-installed; **third-party plugins** (ServiceNow, CrowdStrike, GreyNoise, Cyware, Shodan, Censys, etc.) and **custom plugins** (KQL plugins for arbitrary log sources, OpenAPI plugins for any REST API) extend reach into the customer's full security stack.

The overall pitch: Security Copilot is the AI assistant for the SOC + IT-ops side of the Microsoft cloud, in the same way Microsoft 365 Copilot is the AI assistant for the productivity side. The two products **don't share an entitlement, an SCU/credit pool, or a billing meter** — they're parallel AI products targeting different buyers.

## Where it surfaces

### Embedded experiences (consume from the same SCU pool)
- **[[Microsoft Defender XDR]]** — incident summarization, attack-narrative generation, KQL query authoring + explanation, script + file analysis, guided response. The most-used embedded experience.
- **[[Microsoft Sentinel]]** — incident triage, KQL query generation against Sentinel-side data, hunting assistance, **MCP entity analyzer** (consumes SCUs from the same pool — see [[Microsoft Sentinel]] for the SCU-bridge mechanic).
- **[[Microsoft Entra ID]]** — identity-risk explanation, sign-in pattern analysis, user / group lifecycle guidance, identity-incident triage.
- **[[Microsoft Purview]]** — DLP / IRM / eDiscovery alert summarization, regulatory-context explanations, Communication Compliance reasoning, Data Security Investigations narrative generation.
- **[[Microsoft Intune]]** — device-policy authoring guidance, device health summarization, configuration-drift explanations, app-deployment troubleshooting.
- **[[Microsoft Defender for Cloud]]** — cloud-workload attack-path explanation, MDC recommendation prioritization, posture-gap remediation guidance.

### Standalone portal
- **`securitycopilot.microsoft.com`** — chat-style workspace, sessions, **promptbooks** (saved multi-step prompt sequences shareable across teams), plugin management, workspace-level RBAC + audit, session export.

### Programmatic surfaces
- **API + SDK** — Security Copilot has a REST API and SDK for invoking skills programmatically; used for custom automation (e.g. piping incident summaries into ServiceNow tickets) and for embedding in third-party SOC tooling.

## Cost model

### SCUs — what they are

A **Security Compute Unit (SCU)** is the consumption unit for Security Copilot. SCUs roughly map to a unit of AI compute capacity per hour. Different operations consume different amounts of SCU per invocation; Microsoft publishes per-skill SCU consumption guidance, but customers should think of SCUs as a pooled compute budget rather than a per-prompt currency.

Customers provision SCUs at the workspace level (minimum 1 SCU). Provisioned SCUs are billed hourly at the **$4/SCU-hour** rate; usage that exceeds provisioned capacity bills at the **$6/SCU-hour on-demand overage** rate without throttling. Capacity scales up and down anytime via the Azure portal.

### M365 E5 / E7 included allocation (since January 1, 2026)

- **M365 E5 + M365 E7** — included monthly SCU allocation **400 SCUs / 1,000 user licenses, capped at 10,000 SCUs/month** (e.g. 4,000 seats → 1,600 SCUs/month; 50,000 seats → 10,000 SCUs/month, not 20,000 — the cap is global)
- **Allocation does not roll over** — unused SCUs in a calendar month do not carry forward
- **Allocation extends through every embedded experience and the standalone portal** — including the Sentinel MCP entity analyzer SCU bridge, Intune Copilot, Entra Copilot, etc. The same pool funds all surfaces
- **Overage above the E5 / E7 allocation bills at the $6/SCU-hour on-demand rate** — same overage rate as for non-E5 / non-E7 customers; no preferential overage tier for E5

### Buy decision now

Before January 2026, the conversation was *"do you have any Security Copilot capacity at all?"* Now for an E5 / E7 customer the conversation is *"do you need more than the included allocation?"* — which depends on:

- **Number of analysts using Security Copilot regularly** (heavier user → higher SCU consumption per seat)
- **Embedded-experience usage in Defender XDR / Sentinel** (incident summarization on a high-volume incident queue burns SCUs fast)
- **MCP entity analyzer usage from Sentinel** (heavy Sentinel-side AI workflows extend SCU consumption beyond the embedded-experience baseline)
- **Standalone-portal usage** (promptbook-driven workflows, plugin-heavy investigations)
- **Plugin usage**, particularly third-party-plugin and custom-plugin invocations (each plugin call consumes SCUs)

Customers under the cap rarely need to provision additional capacity. Customers consistently brushing against the cap should provision additional SCUs at $4/hour rather than letting overage at $6/hour run unchecked.

### Standalone capacity (for non-E5 / non-E7 customers)

Customers without M365 E5 / E7 — including [[Microsoft 365 E3]] customers, [[Office 365 E5]] customers, and Azure-only customers — can still use Security Copilot by provisioning SCUs directly at $4/SCU-hour. There's no per-user minimum and no per-product gating; any of the embedded experiences and the standalone portal work as soon as SCUs are provisioned.

## Capabilities

Security Copilot's product surface is built around **skills**, **promptbooks**, and **plugins**:

- **Skills** — first-party Microsoft skills are organized by product (Incident summarization, KQL query authoring, file/script analyzer, identity-risk explanation, MDC posture explanation, etc.). New skills ship continuously
- **Promptbooks** — saved multi-step prompt sequences. Examples: *"Triage this incident,"* *"Investigate this user,"* *"Build a hunting query for this IOC."* Promptbooks are shareable within the workspace; teams build their own based on house playbooks
- **Plugins** — first-party (Microsoft products), third-party (ServiceNow, CrowdStrike, GreyNoise, Shodan, Censys, Cyware, Tanium, etc.), and custom (KQL plugins, OpenAPI plugins). Plugin install and management is workspace-scoped
- **Sessions + audit** — every prompt, response, and skill invocation is logged at workspace level for audit and compliance
- **Workspace + RBAC** — role-based separation between admins, contributors, and readers; multiple workspaces per tenant for separating environments (production / dev) or tenants (MSSP customer separation)

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Microsoft Security Copilot** (this note) | Generative-AI assistant for SOC + IT-ops, billed in SCUs | M365 Copilot | **Different products, different SKUs, different SCU/credit pools, different buyer.** Security Copilot serves the SOC + IT-ops persona on security/identity/compliance/management products. M365 Copilot serves the knowledge-worker persona on Word / Excel / PowerPoint / Outlook / Teams. They share branding and a common Anthropic + OpenAI model substrate but do not share entitlements. |
| **[[Microsoft 365 Copilot]]** | Productivity-side AI for Office apps, Teams, Outlook | Security Copilot | $30/user/month (or bundled in [[Microsoft 365 E7]]). Per-seat license, not consumption-priced. Security Copilot is consumption-priced (SCUs). Customers can run both — they're independent. |
| **Defender XDR Copilot / Sentinel Copilot / Entra Copilot / Purview Copilot / Intune Copilot** | Embedded experiences inside individual products | Security Copilot itself | These are *surfaces* of Security Copilot, not separate products. They consume SCUs from the customer's Security Copilot pool. There is no separate "Defender XDR Copilot SKU" — licensing Security Copilot lights up all the embedded experiences across the products the customer already owns. |
| **[[Microsoft Sentinel]] MCP entity analyzer** | Sentinel-side AI reasoning surfaced via MCP server | Security Copilot | Entity analyzer's AI reasoning runs **consume Security Copilot SCUs from the same pool**. This is a bridge mechanism — Sentinel exposes the reasoning surface; Security Copilot does the inference and bills. E5 customers' included SCU allocation extends into Sentinel-side AI workflows automatically. |
| **Standalone Security Copilot portal** (`securitycopilot.microsoft.com`) | Cross-product chat-style workspace | The embedded experiences | Same product, different surface. Promptbooks, custom prompts, plugin-extended investigations live in the portal. Single-product workflows tend to live in the embedded experience for that product (Defender, Sentinel, etc.); cross-product investigations gravitate to the standalone portal. |
| **Splunk SOAR Copilot / IBM watsonx for Cybersecurity / Google Sec-PaLM / CrowdStrike Charlotte AI** | Vendor-specific security AI | Security Copilot | Direct competitors — each vendor's AI assistant tuned to their own product. Microsoft's win condition is product-correlation depth (Security Copilot natively reads Defender XDR + Sentinel + Entra + Purview + Intune signals; competitors don't). Loses where the customer is already deep in a competing security platform. |
| **ChatGPT Enterprise / Claude for Enterprise / Gemini for Workspace** | General-purpose AI chat for enterprise | Security Copilot | These are general-purpose AI services. Security Copilot is *grounded* in security signals — it has live access to Defender / Sentinel / Entra / Purview tenant data, with proper RBAC and audit. A generic AI chat product can't read the customer's security telemetry; Security Copilot does that natively. |
| **Sentinel UEBA / Sentinel ML / Defender XDR fusion ML** | Built-in machine learning inside Microsoft security products | Security Copilot | Different category of AI. UEBA + fusion ML are *detection* models — they generate alerts and correlate signals. Security Copilot is a *generative AI assistant* that helps analysts work with those alerts. Customers run both. |

**Rule of thumb:** if the question is *"AI for the SOC analyst working incidents"* → Security Copilot. If it's *"AI for the knowledge worker writing email and spreadsheets"* → M365 Copilot. If it's *"AI inside Defender or Sentinel that I'm already using"* → that's an embedded Security Copilot experience, billed against the same SCU pool.

## Recommended companions

- **[[Microsoft 365 E5]]** — the cleanest path to a Security Copilot allocation. E5 customers get monthly included SCUs without a separate purchase
- **[[Microsoft 365 E7]]** — same SCU allocation as E5, plus M365 Copilot + Agent 365 + Entra Suite. The unified-AI-platform pitch
- **[[Microsoft Defender XDR]]** — the most-used embedded experience. Security Copilot makes the strongest demo when paired with an active Defender XDR incident queue
- **[[Microsoft Sentinel]]** — extends Security Copilot reach into long-retention multi-source telemetry; MCP entity analyzer + Sentinel-side AI workflows consume from the same SCU pool
- **[[Microsoft Defender for Cloud]]** — Azure / AWS / GCP cloud-workload context for posture and incident workflows
- **[[Microsoft Purview]]** — adds DLP / IRM / eDiscovery / Communication Compliance reasoning surfaces
- **[[Microsoft Intune]]** — IT-ops-side embedded experience; broadens Security Copilot's value beyond pure SOC use cases

## VAR positioning

- **The Jan 2026 E5 bundle changes the conversation.** Pre-2026, every Security Copilot deal started with *"will you provision standalone SCU capacity?"* That's now the wrong opening question for E5 / E7 customers. The new opener is *"do your analysts use Security Copilot embedded experiences yet, and if yes do you need more than the 400-SCU-per-1,000-seat allocation?"* — most customers under the 10,000 SCU cap don't, and the conversation pivots to enablement / adoption rather than capacity.
- **The qualifying question for additional capacity.** Heavy-Defender-XDR customers running multi-thousand-incident-per-month queues, Sentinel-MCP-entity-analyzer-heavy SOC workflows, or third-party-plugin-driven investigations are the primary additional-capacity buyers. Quantify: *"how many incidents/month does your SOC triage with Copilot today, and what's your current SCU consumption?"* — Security Copilot's usage analytics dashboard answers this directly.
- **The included-vs-overage math.** Customers consistently exceeding the included allocation should provision additional SCUs at $4/hour rather than running on $6/hour overage indefinitely — a 50% rate premium adds up fast at scale. Walk customers through their last 3 months of consumption from the analytics dashboard before recommending capacity.
- **MCP entity analyzer as a hidden SCU consumer.** As Sentinel's MCP server matures, customers using entity analyzer in production will see SCU consumption shift from purely Defender-portal-embedded usage to a Sentinel-side share. This isn't a new SKU — it's the same pool used by a new surface. Surface this in QBRs so customers don't get surprised.
- **Standalone capacity is still the path for non-E5 customers.** [[Microsoft 365 E3]], Office 365 E5, and Azure-only customers can still use Security Copilot by provisioning SCUs directly. For E3 customers evaluating the security stack, "stay on E3 + Defender Suite + standalone Security Copilot capacity" is one valid path; "step up to E5 to get Security Copilot bundled" is the other. Run the math per customer — it depends on seat count and expected SCU consumption.
- **MSSPs and multi-tenant scenarios.** Workspace RBAC + multiple workspaces per tenant make Security Copilot viable for MSSP delivery models. Each customer's data stays scoped to its workspace; analysts move between workspaces via RBAC. Provisioned SCUs are billed at the MSSP-tenant level; pass-through pricing models work cleanly.
- **Plugin-led upsell.** Third-party plugins (ServiceNow / CrowdStrike / GreyNoise / Shodan / Censys / Cyware / Tanium) extend Security Copilot's reach beyond Microsoft sources. Customers running mixed-stack security operations get more value per SCU when plugins are properly configured. Plugin enablement is a discrete services engagement.
- **Competitive landscape:**
  - **Splunk SOAR Copilot / Splunk AI Assistant** — embedded AI inside Splunk Cloud + Splunk SOAR. Microsoft wins where the customer is Microsoft-product-heavy (Security Copilot natively reads Defender + Sentinel + Entra + Purview + Intune); Splunk wins where the SIEM is already Splunk and the customer wants AI tightly coupled to that platform.
  - **IBM watsonx for Cybersecurity** — IBM's security AI offering, integrated with QRadar + Guardium. Strong in regulated finance / government QRadar shops; weaker where Microsoft is the security-platform anchor.
  - **Google Sec-PaLM / Google Threat Intelligence** — Google's security AI, integrated with Chronicle. Wins in Google-shop SOCs; rare head-to-head outside that.
  - **CrowdStrike Charlotte AI** — embedded AI inside Falcon. Direct competitor to Defender XDR Copilot specifically; the Falcon-vs-Defender-XDR endpoint conversation extends into the Copilot conversation.
  - **Generic enterprise AI** (ChatGPT Enterprise / Claude for Enterprise / Gemini) — not direct competitors. Customers using these for general AI productivity often *also* run Security Copilot for the security domain. Don't position generic AI as a Security Copilot alternative; the grounding-in-security-data layer is the differentiator.
- **Don't bundle Security Copilot into pitches unprompted.** Even with the E5 inclusion, Security Copilot is a meaningful operational change for an SOC — analysts need training, prompt engineering hygiene matters, and over-eager adoption can burn SCUs without delivering proportional value. Lead with embedded-experience demos in Defender XDR + Sentinel; close adoption-services as a separate engagement when interest emerges.

## Talking points

- **Bundled in [[Microsoft 365 E5]] + [[Microsoft 365 E7]] since January 1, 2026** — included SCU allocation **400 SCUs / 1,000 user licenses, capped at 10,000 SCUs/month**. Allocation does not roll over.
- **SCU rates** — **$4/SCU-hour provisioned, $6/SCU-hour on-demand overage**. 50% premium on overage; provision additional capacity if consistently over the included allocation.
- **Same SCU pool funds every embedded experience** — Defender XDR Copilot, Sentinel Copilot, Entra Copilot, Purview Copilot, Intune Copilot, MDC Copilot, plus the standalone portal and the **Sentinel MCP entity analyzer**.
- **Sentinel MCP entity analyzer SCU bridge** — Sentinel-side AI workflows consume from the same Security Copilot pool. This is a hidden SCU consumer for heavy Sentinel customers; surface in QBRs.
- **Distinct from M365 Copilot** — different products, different SKUs, different buyer, different billing. They don't share an entitlement or a credit pool.
- **Standalone portal at `securitycopilot.microsoft.com`** — promptbooks, custom prompts, plugin management, cross-product investigations.
- **Plugins extend reach beyond Microsoft sources** — first-party (Microsoft products) + third-party (ServiceNow / CrowdStrike / GreyNoise / Shodan / Censys / Cyware / Tanium) + custom (KQL + OpenAPI). Plugin invocations consume SCUs.
- **Standalone capacity (non-E5 path)** — E3, Office 365 E5, and Azure-only customers can provision SCUs directly at $4/hour without buying E5.

## Related

- [[Microsoft Defender XDR]] — most-used embedded Security Copilot experience; SOC-side incident workflow
- [[Microsoft Sentinel]] — embedded Copilot + MCP entity analyzer SCU bridge consume the same SCU pool
- [[Microsoft Defender for Cloud]] — cloud-workload-side embedded Security Copilot experience
- [[Microsoft Purview]] — DLP / IRM / eDiscovery embedded Security Copilot reasoning
- [[Microsoft Intune]] — IT-ops-side embedded Security Copilot experience
- [[Microsoft Entra ID]] — identity-side embedded Security Copilot experience
- [[Microsoft 365 E5]] — bundled SCU allocation since January 1, 2026
- [[Microsoft 365 E7]] — same allocation; pairs with M365 Copilot + Agent 365 + Entra Suite

## External links

- [Security Copilot overview (Microsoft Learn)](https://learn.microsoft.com/en-us/copilot/security/microsoft-security-copilot)
- [Get started with Microsoft Security Copilot (Microsoft Learn)](https://learn.microsoft.com/en-us/copilot/security/get-started-security-copilot)
- [Security Copilot SCU usage and billing (Microsoft Learn)](https://learn.microsoft.com/en-us/copilot/security/manage-usage)
- [Security Copilot pricing (Microsoft)](https://www.microsoft.com/en-us/security/business/ai-machine-learning/microsoft-security-copilot)
- [Plugins overview (Microsoft Learn)](https://learn.microsoft.com/en-us/copilot/security/plugin-overview)
- [Security Copilot portal](https://securitycopilot.microsoft.com/)
