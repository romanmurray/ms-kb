---
type: product
suite: Azure
category: ai
pillars: [Azure]
deployment-model: [cloud]
aliases: [Form Recognizer, Document Intelligence, Azure Document Intelligence]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure AI Search]]"
  - "[[Azure AI Foundry]]"
  - "[[Microsoft Syntex]]"
  - "[[Power Automate]]"
tags: [product, azure, ai, ocr, documents]
url: https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/
---

# Azure AI Document Intelligence

> **Structured data extraction from documents** — invoices, receipts, contracts, tax forms, IDs, business cards, and custom forms. Pre-built models for common doc types plus custom training for customer-specific forms. Central role in enterprise RAG pipelines: parses PDFs, images, and scanned docs into structured chunks that feed [[Azure AI Search]] and downstream LLM grounding. Formerly branded **Form Recognizer**; rebranded Azure AI Document Intelligence in 2023.

## What it is

Document Intelligence goes beyond plain OCR. Where [[Azure AI Vision]]'s Read API extracts raw text from images, Document Intelligence extracts **structure** — line items, key-value pairs, tables, signatures, layout geometry. That structure is what makes downstream processing useful: pushing invoice line-items into an ERP, feeding contract clauses into a legal review workflow, or chunking long PDFs for RAG in a way that preserves section boundaries.

### Model types

- **Pre-built models** — invoice, receipt, business card, ID (passport/driver's license), W-2, 1098, 1099, health insurance card, contract, pay stub, bank statement, mortgage forms. Each is trained on industry-common layouts and ready to use with no customer data
- **Layout model** — general-purpose; extracts tables, selection marks, and layout geometry from any document
- **Read model** — raw OCR (overlaps with Vision Read API; Document Intelligence Read adds page-level structure)
- **Custom models** — trained on customer's own forms (5 samples minimum for template-based; 50+ for neural custom)
- **Add-on capabilities** — query fields, barcodes, formula detection, font detection

The **General Document model** present in earlier 3.x versions was deprecated in the `2023-10-31` preview and is **not in v4.0**; customers needing key-value pair extraction now use the Layout model with the General document add-on, or pre-built models for known doc types.

### Where it plugs into enterprise AI

- **RAG pipelines** — indexed into [[Azure AI Search]] via Integrated Vectorization skillsets; Document Intelligence does the parse + structure step before embedding
- **Power Automate flows** — connector for invoice/receipt automation
- **SharePoint Syntex** — Syntex embeds Document Intelligence for M365-surface document understanding
- **Foundry skillsets** — agents built in Foundry use Document Intelligence for doc-heavy workflows

## Pricing model

**Per-page consumption.** Rates vary by model type (pre-built > custom > layout > read). Custom training is priced separately from inference.

- **Pre-built models** — per 1K pages; invoice/receipt at standard rate, ID docs at higher rate
- **Layout / Read / General Document** — per 1K pages; lower rate than pre-built domain models
- **Custom models** — per 1K pages inference + separate training cost
- **Add-on features** — query fields, barcodes, formula/font — priced per-invocation on top of base model

**Typical project spend:** TODO — verify against Microsoft's Document Intelligence pricing page. Page-volume sizing is the primary variable. Low-volume back-office automation (tens of thousands of pages/month) runs hundreds of dollars; high-volume ingest (millions of pages/month for ERP or claims processing) reaches tens of thousands monthly.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure AI Document Intelligence** (this note) | Structured extraction from documents (forms, invoices, contracts) | [[Azure AI Vision]] OCR / Read API | Vision does **raw OCR** (text from image). Document Intelligence adds **structure** — tables, key-value pairs, layout, domain-specific fields. For enterprise document processing, Doc Intel. For "read text from a photo," Vision. |
| **[[Azure AI Vision]]** Read API | Raw OCR for images | Document Intelligence | Above. |
| **[[Microsoft Syntex]]** | M365-surface AI for SharePoint document libraries | Document Intelligence | Syntex embeds Document Intelligence plus adds SharePoint-native content-type generation and sensitivity-label automation. Syntex = M365 surface, Doc Intel = Azure API. Syntex deals are SharePoint-admin buyers; Doc Intel deals are Azure-developer buyers. |
| **Form Recognizer** (old name) | Same product, pre-rebrand | — | Renamed Document Intelligence in 2023. `Form Recognizer` alias preserves the old name. |
| **AWS Textract / Google Document AI** | Competing cloud document-extraction services | Document Intelligence | Feature-peers. See VAR positioning for comparisons. |

**Rule of thumb:** if the use case is "extract fields from invoices/receipts/forms into a downstream system" → Document Intelligence. If it's "index enterprise PDFs for a RAG chatbot" → Document Intelligence as part of AI Search's indexer skillset. If it's "read a phone number off a photo" → Vision is overkill-less.

## Where it surfaces

- **Azure portal** → Document Intelligence resource blade
- **Document Intelligence Studio** (`documentintelligence.ai.azure.com`) — interactive UI for testing pre-built models, training custom models, labeling data
- **REST API + SDKs** — Python, .NET, Java, JavaScript
- **Azure AI Search indexer skillsets** — built-in skill for parsing docs during index build
- **Power Automate** — native connector

## Recommended companions

- [[Azure AI Search]] — most Document Intelligence deployments feed into AI Search for RAG
- [[Azure Storage]] — input/output storage for doc processing pipelines
- [[Power Automate]] — for business-process automation on extracted data
- [[Microsoft Syntex]] — for M365-surface deployments instead of Azure-API deployments

## VAR positioning

- **Back-office automation is the repeatable deal.** Invoice processing, expense-receipt automation, insurance-claims intake, contract-onboarding — these are high-ROI, well-scoped projects. Typically bundled with Power Automate + a downstream system (Dynamics 365 Finance, SAP, etc.). VAR margin: services to set up the flow + tune custom models for customer-specific forms.
- **RAG-pipeline enabler is the 2025–26 deal.** Every "Copilot on our docs" project needs a doc-parsing step. Document Intelligence + AI Search's Integrated Vectorization is the shortest path. Often embedded in a broader Foundry or AOAI + AI Search deal as a line item, not the headline product.
- **Syntex-vs-Doc-Intel decision is buyer-driven.** Same underlying technology, different buyers. SharePoint admins / M365-surface buyers get Syntex. Azure-developer / API-first buyers get Document Intelligence. Don't position them as competitive — they're the same thing packaged for two audiences.
- **Competitive landscape:**
    - **AWS Textract** — direct equivalent in AWS shops; comparable feature set.
    - **Google Document AI** — strong at complex docs (multi-page contracts, regulatory filings); Google's vision research edge shows.
    - **Rossum / Hypatos / Instabase** — specialist invoice/doc-automation vendors; stronger vertical domain coverage; more expensive, better pre-packaged workflows.
    - **Kofax TotalAgility** — enterprise RPA + document capture; legacy but entrenched.
    - **Amazon Textract + A2I (Augmented AI)** — human-in-the-loop review for low-confidence extractions.
- **Positioning:** Document Intelligence's differentiator is **native integration into the Microsoft stack** — AI Search, Power Automate, Syntex, D365, Copilot. For a customer already on Microsoft's data platform, Doc Intel avoids cross-cloud glue. Where it loses: customers with complex custom-form portfolios sometimes pick Rossum/Hypatos for deeper vertical-workflow packaging.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure AI Search]] — typical downstream consumer for RAG pipelines
- [[Azure AI Foundry]] — agents built in Foundry use Document Intelligence for doc-heavy workflows
- [[Microsoft Syntex]] — M365-surface wrapper around Document Intelligence
- [[Power Automate]] — business-process automation on extracted data

## External links

- [Azure AI Document Intelligence documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/)
- [Document Intelligence pricing](https://azure.microsoft.com/en-us/pricing/details/ai-document-intelligence/)
- [Document Intelligence Studio](https://documentintelligence.ai.azure.com/)
- [Pre-built models overview](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/overview)
