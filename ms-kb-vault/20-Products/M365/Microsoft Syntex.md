---
type: product
suite: M365
category: content-ai
pillars: [Office-365]
deployment-model: [cloud]
aliases:
  - Syntex
  - SharePoint Syntex
  - Microsoft SharePoint Syntex
  - SharePoint Premium
  - Document Processing for Microsoft 365
part-of:
  - "[[Microsoft 365]]"
  - "[[SharePoint Online]]"
  - "[[OneDrive for Business]]"
related:
  - "[[SharePoint Online]]"
  - "[[OneDrive for Business]]"
  - "[[Microsoft 365 Copilot]]"
  - "[[Microsoft Purview]]"
  - "[[Power Apps]]"
vendor: Microsoft
status: ga
tags: [product, m365, content-ai, sharepoint, rebranded]
url: https://learn.microsoft.com/en-us/microsoft-365/documentprocessing/
---

# Microsoft Syntex

> **AI content services for SharePoint.** Heavily rebranded — originally **SharePoint Syntex** (2020), then **Microsoft Syntex** (2022), absorbed into the **SharePoint Premium** brand (2024), and as of **October 2025** the document-processing feature set is marketed as **"Document Processing for Microsoft 365."** Same engine throughout — OCR, AI-assisted document classification and metadata extraction, content assembly, taxonomy tagging, image processing, and translation — but pricing model flipped from **per-user licensing** (historical, retired) to **pay-as-you-go via Azure billing at per-service transaction rates** — ranging from $0.001/transaction (OCR, image tagging) to $0.15/transaction (content assembly), with specialty meters for document translation ($15/million characters) and eSignature ($2/request). Through **June 2026**, Microsoft provides a monthly free-capacity allocation on eligible services for customers with pay-as-you-go billing configured — a soft promotional runway for evaluation. Core differentiator: integration with [[Microsoft 365 Copilot]] — Syntex-extracted metadata makes SharePoint content dramatically more groundable for Copilot answers.

## What it is

A collection of AI-powered content-processing services that run over SharePoint and OneDrive content. Designed for high-volume document workflows where humans would otherwise spend hours on classification, metadata entry, or data extraction. Primary capabilities:

- **Document understanding / classification** — AI models (prebuilt or custom-trained) that identify document types (invoice, contract, receipt, lease) and route/tag accordingly
- **Structured and prebuilt form processing** — extract specific fields from invoices, receipts, IDs, contracts (many models ship prebuilt, trained by Microsoft; customers can train custom models via Power Apps / AI Builder integration)
- **Content assembly** — generate documents (contracts, NDAs, offer letters, quotes) from templates using SharePoint list / Dataverse data; replaces manual mail-merge workflows
- **Optical Character Recognition (OCR)** — at-scale text extraction from scanned documents and images, making them searchable and Copilot-groundable
- **Image processing** — tag images with Microsoft-generated metadata (what's in the image), making visual content searchable
- **Taxonomy tagging** — apply SharePoint managed-metadata terms automatically based on document content
- **Translation** — at-scale document translation using Azure AI Translator

**Integration with Copilot:** this is the reason Syntex matters in 2026. Copilot grounds its answers on SharePoint content; content with rich, accurate metadata (what kind of document, when, for whom, about what) returns dramatically better Copilot answers than generic text. Syntex is the tool that puts that metadata on content at enterprise scale without requiring humans to tag millions of documents manually. The Copilot readiness conversation almost always surfaces Syntex eventually.

## Part of

- ⬆ Suite: [[Microsoft 365]]
- 📦 Operates on content stored in [[SharePoint Online]] and [[OneDrive for Business]]
- 💰 Sold via **pay-as-you-go billing** (Azure subscription required, consumption metered); **no per-user license SKU anymore** — Microsoft retired that pricing model
- 📦 Packaged features also appear within the **SharePoint Premium** brand umbrella — same engine, Microsoft-side organizational labeling

## Included in licenses

<!-- Populated by enrich.py from reverse links. This is a pay-as-you-go service — "included in licenses" is effectively the Azure subscription tied to the M365 tenant, not a specific M365 SKU. Customers still need M365 licensing for SharePoint Online access; Syntex transactions are billed separately. -->

## Pricing model (current, 2026)

- **No per-user SKU.** Microsoft retired the $5/user/month Syntex SKU during the SharePoint Premium transition.
- **Pay-as-you-go, variable per service**, billed through an Azure subscription attached to the tenant:
  - **OCR** / **image tagging**: $0.001/transaction
  - **Autofill columns** / **unstructured document processing**: $0.005/transaction
  - **Prebuilt document processing**: $0.01/transaction
  - **Structured / freeform document processing** / **taxonomy tagging**: $0.05/transaction
  - **Content assembly**: $0.15/transaction
  - **Document translation**: $15.00/million characters
  - **eSignature**: $2.00/request (up to 10 recipients)
- **Free monthly capacity through June 2026** on eligible services for tenants with pay-as-you-go billing enabled. This is the evaluation runway — customers can turn Syntex on and see real results without committing to billing.
- **Billing landing zone:** Azure subscription; not M365 admin portal. This surprises customers who expect to find Syntex charges on their M365 invoice.

## Integrates with

- [[SharePoint Online]] — primary content surface; Syntex runs *on* SharePoint libraries and lists
- [[OneDrive for Business]] — can process OneDrive content with the same engine
- [[Microsoft 365 Copilot]] — Syntex-extracted metadata improves grounding quality for Copilot answers dramatically (the killer integration)
- [[Microsoft Purview]] — Syntex classification results can drive Purview sensitivity and retention labels automatically
- Power Automate — form-processing results trigger downstream flows; contract-generation flows invoke content assembly
- AI Builder / [[Power Apps]] — custom document models built in AI Builder are callable from Syntex processing

## Talking points (VAR lens)

- **Syntex is the "make Copilot actually work well" investment.** Customers piloting Copilot and getting lukewarm responses almost always have a content-metadata problem — documents in SharePoint with no labels, no types, no structure. Syntex at pay-as-you-go pricing is the right tool to fix it, but the conversation is nuanced: the cost is not per-seat, it's per-document-processed, so customers need to inventory document volumes before quoting. **This is a common failure mode**: customers expect a per-seat price and instead hit Azure consumption metering.
- **The June 2026 free-capacity runway is the right demo vehicle.** For any customer evaluating Copilot (or already running Copilot pilots), turning Syntex on now via pay-as-you-go lets them process content at no cost through June 2026 and see the Copilot quality improvement. Set the expectation that the meter starts running in July 2026 — scope the pilot accordingly.
- **Multiple brand names confuse everyone.** Customers who bought "SharePoint Syntex" in 2021, "Microsoft Syntex" in 2023, got communications about "SharePoint Premium" in 2024, and now see "Document Processing for Microsoft 365" in the 2026 admin center are rightly confused. **Same product, same engine.** When a customer says any of those names, treat them as synonymous. VAR value-add is translating across the rebrands.
- **Pay-as-you-go billing is Azure, not M365 — explicitly price this.** The customer's monthly M365 invoice won't show Syntex charges; those hit the Azure subscription. Customers without an Azure subscription attached to the M365 tenant need one set up before Syntex transactions can be metered. This is a common "why isn't Syntex working?" question — answer is almost always "billing isn't wired up."
- **Custom document models have a talent prerequisite.** Prebuilt models (invoices, receipts, IDs) are turnkey. Custom models (customer-specific document types — e.g., a firm's specific contract templates) require training work in AI Builder. Customers often assume "AI" means no training required — Syntex's prebuilt models are magic, custom models are effort. Set that expectation up front.
- **OCR at scale is a real Syntex use case — don't underestimate it.** Customers with large archives of scanned PDFs (legal, healthcare, financial services) often have decades of content that's visually searchable only. Syntex OCR at **$0.001/page** makes the entire archive searchable and Copilot-groundable in a single sprint — at that price, a 10-million-page archive is $10,000 total, well within a project budget. This is often the "we want Copilot to see our old stuff" project.
- **Content assembly replaces mail-merge and contract-generation tools.** A surprising number of mid-market customers have homegrown Word/Excel-macro contract generation, or use Conga Composer / DocuSign Gen as a third-party tool. Syntex content assembly is the Microsoft-native answer and integrates with Power Automate flows — a clean displacement conversation when the customer is renewing a Conga/DocuSign Gen seat or fighting macro maintenance.

## External links

- [Document Processing for Microsoft 365 (current docs)](https://learn.microsoft.com/en-us/microsoft-365/documentprocessing/)
- [Pay-as-you-go pricing for Syntex services](https://learn.microsoft.com/en-us/microsoft-365/documentprocessing/syntex-pay-as-you-go-services)
- [SharePoint Premium blog (rebranding announcement)](https://techcommunity.microsoft.com/blog/sharepoint_premium_blog/introducing-sharepoint-premium-%E2%80%93-the-future-of-ai-powered-content-management-and/3981076)
- [SharePoint Syntex service description (legacy)](https://learn.microsoft.com/en-us/office365/servicedescriptions/sharepoint-syntex-service-description/sharepoint-syntex-service-description)
