---
type: product
suite: Copilot
category: ai-assistant
pillars: [Azure, Copilot]
deployment-model: [cloud]
aliases: [Copilot for Azure, Azure Copilot, Copilot in Azure]
vendor: Microsoft
status: ga
tags: [product, azure, copilot, ai]
url: https://learn.microsoft.com/en-us/azure/copilot/
---

# Microsoft Copilot in Azure

> **AI assistant embedded across the Azure surface area** — Azure portal, Azure CLI, Azure PowerShell, and Azure Mobile App. Helps users design, operate, and troubleshoot Azure workloads in natural language. **Renamed from "Copilot for Azure"** during 2025 to align with Microsoft's "Copilot in *<surface>*" naming convention.

## What it is

A natural-language assistant grounded in Azure documentation, your tenant's resource topology, your activity logs, and Azure service knowledge. Embedded in:

- **Azure portal** — sidebar Copilot for cross-resource queries, "explain this resource," cost analysis, and guided deployments.
- **Azure CLI / PowerShell** — `az copilot` / equivalent for natural-language → command translation.
- **Azure Mobile App** — on-the-go troubleshooting and resource queries.
- **Specialized agents** — including the [Azure Copilot migration agent (preview)](https://learn.microsoft.com/en-us/azure/migrate/azure-copilot-migration-agent) and other workload-specific subagents.

**Pricing:** Included at no additional cost in any Azure tenant — not a separately-licensed SKU. (Verify in Phase 3 batch — Microsoft has changed Copilot-in-Azure metering models.)

## What it does

- **Resource queries** — "Show me all my VMs in West Europe with public IPs and no NSG attached"
- **Troubleshooting** — "Why is my AKS cluster's pod stuck in CrashLoopBackOff?" with grounded context from cluster events
- **Cost analysis** — "Why did my Azure bill go up 40% this month?" cross-references billing + resource changes
- **Guided deployments** — natural-language → ARM/Bicep/Terraform scaffolding for common patterns
- **Documentation grounding** — answers cite Azure docs and link to source pages

## Not the same as

- **[[Microsoft 365 Copilot]]** — productivity apps Copilot ($30/user/month). Different scope: M365 docs, not Azure resources.
- **[[GitHub Copilot]]** — code-completion + agent; Copilot in Azure is operations-focused, not coding-focused.
- **[[Microsoft Security Copilot]]** — security operations Copilot, separately licensed (SCU consumption). Copilot in Azure is for general Azure ops; Security Copilot is for SOC analyst workflows.
- **[[Azure AI Foundry]]** — pro-code platform for *building* AI apps. Copilot in Azure is a *consumer* of AI inside Azure.

## Talking points (VAR lens)

- **Zero-cost AI for Azure customers.** The fact that it's included makes it an easy "have you tried...?" conversation with any Azure customer. Adoption is uneven — many ops teams still haven't enabled it in admin policies.
- **Tenant scoping matters.** Tenant admins can disable Copilot in Azure or restrict it to specific subscription scopes. For regulated customers (financial services, healthcare), the scope policy is typically the first conversation.
- **Naming churn risk.** This product was "Copilot for Azure" through most of 2024; renamed to "Microsoft Copilot in Azure" in 2025. Customer documentation may still use the old name; aliases list reflects both.

## External links

- [Microsoft Copilot in Azure documentation](https://learn.microsoft.com/en-us/azure/copilot/)
- [Copilot in Azure overview](https://azure.microsoft.com/en-us/products/copilot/)
