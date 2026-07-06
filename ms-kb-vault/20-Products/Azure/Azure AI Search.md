---
type: product
suite: Azure
category: ai
pillars: [Azure]
deployment-model: [cloud]
aliases: [Cognitive Search, Azure Cognitive Search]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure AI Foundry]]"
  - "[[Azure OpenAI Service]]"
  - "[[Azure AI Document Intelligence]]"
  - "[[Microsoft Purview DSPM for AI]]"
  - "[[Microsoft Fabric]]"
tags: [product, azure, ai, search, rag, vector]
url: https://learn.microsoft.com/en-us/azure/search/
---

# Azure AI Search

> **Managed search-as-a-service with vector + keyword + hybrid retrieval.** The grounding layer for most RAG / Copilot / custom-AI scenarios in Azure. Indexes structured and unstructured data, runs BM25 keyword search plus vector (dense) and hybrid retrieval, and exposes a REST/SDK query surface. Foundry IQ (the managed RAG layer in [[Azure AI Foundry]]) is built on top of Azure AI Search. Formerly branded **Azure Cognitive Search**; rebranded Azure AI Search in late 2023 to reflect the vector/AI focus.

## What it is

Azure AI Search is a PaaS search engine specifically designed for enterprise retrieval at scale. Its dominant use case in 2026 is RAG: storing enterprise documents/data as vector embeddings + BM25 keyword indexes, running hybrid retrieval at query time, and feeding top-k chunks as grounding context into an LLM ([[Azure OpenAI Service]] or Foundry-hosted models). Before the gen-AI era it was a general-purpose site/product search; most new deployments now treat RAG as the primary workload.

### Core capabilities

- **Vector search** — dense embeddings (usually from [[Azure OpenAI Service]] `text-embedding-3-small/large`); HNSW index for low-latency nearest-neighbor
- **BM25 keyword search** — classic lexical retrieval; still critical for exact-match terms (product IDs, part numbers)
- **Hybrid retrieval** — combines vector + keyword with RRF (Reciprocal Rank Fusion); typically beats either alone on enterprise RAG
- **Semantic ranker** — Microsoft-hosted re-ranking model for top-k refinement; distinct pricing tier
- **Integrated vectorization** (built-in skillset) — chunk, embed, and index in a single pipeline, using [[Azure AI Document Intelligence]] for doc parsing + AOAI for embeddings
- **Indexers + skillsets** — pull from [[Azure Blob Storage]], SQL, Cosmos DB, SharePoint Online, etc.; apply cognitive skills (OCR, entity extraction, translation) during indexing
- **Security trimming** — per-document ACLs honored at query time; critical for tenant-grounded RAG where users must only see what they're permissioned to

## Pricing model

**Tier-based subscription,** not per-query. Customer picks a tier (Basic, S1, S2, S3, Storage-Optimized L1/L2) and pays a monthly rate for the reserved capacity. Semantic ranker is metered separately per-query-unit.

- **Free tier** — development / small prototypes only; multitenant shared service, 50 MB total index storage, one free service per Azure subscription
- **Basic** — production-eligible at small scale; 15 GB partition (services created after April 2024 and at higher per-tier vector quotas)
- **Standard tiers (S1 / S2 / S3)** — production workloads; scale by storage + partitions + replicas
- **S3 High Density (S3 HD)** — multi-tenancy hosting mode for large numbers of small indexes (up to 3,000 indexes per service); same per-unit price as S3 but no indexer support — push-only ingestion
- **Storage-Optimized (L1 / L2)** — large corpora with lower query throughput; partition sizes up to 2 TB (L2)
- **Semantic ranker** — extra per-query-unit charge; often optional depending on whether hybrid retrieval alone meets quality bar

**Typical project spend:** TODO — verify against Microsoft's Azure AI Search pricing page. Sizing depends on (a) corpus size, (b) query volume, (c) desired latency / replica count, (d) whether semantic ranker is enabled. Small RAG POCs commonly start at Basic tier (~hundreds of $/month); production enterprise RAG with tens of GB of data and sub-second latency reaches thousands–tens-of-thousands monthly.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure AI Search** (this note) | Managed enterprise search with vector + keyword + hybrid | [[Microsoft Search]] / SharePoint search | Azure AI Search is a **generic search engine** you point at any corpus via indexers + SDK. Microsoft Search is an M365-admin surface for searching SharePoint/OneDrive/Teams/mailboxes with a Graph-native security model. Different customers, different buyers. |
| **SharePoint / Microsoft Search** | In-M365 search across SharePoint, OneDrive, Teams | Azure AI Search | Above. |
| **Elasticsearch / OpenSearch** | Self-hosted or vendor-hosted search with vector support | Azure AI Search | Feature-peer. Elastic's strength is operational depth (aggregations, SIEM use cases, observability pipelines). Azure AI Search's strength is PaaS managed operation + native integration with AOAI / Foundry / Document Intelligence. |
| **Pinecone / Weaviate / Milvus / pgvector** | Vector-only or vector-first databases | Azure AI Search | These are vector-native; weaker on BM25 hybrid retrieval. Azure AI Search's differentiator is strong hybrid (vector + BM25 + semantic ranker) out of the box. For pure vector workloads these alternatives can be cheaper. |
| **Foundry IQ** | Managed RAG layer in [[Azure AI Foundry]] | Azure AI Search | Foundry IQ is **built on** Azure AI Search. IQ adds chunking, embedding orchestration, eval hooks, and response generation. Customers using Foundry IQ are using AI Search underneath — it's not an either/or. |
| **Azure Cognitive Search** (old name) | Same product, pre-rebrand | — | Renamed in late 2023 to Azure AI Search to reflect vector/hybrid focus. `Cognitive Search` alias preserves the old name. |

**Rule of thumb:** if the customer is building an enterprise RAG chatbot on Azure → AI Search is the default retrieval layer. If they're building a consumer product search with complex aggregations → consider Elastic. If they're already on Databricks and want vector-native → they may pick Databricks Vector Search instead.

## Where it surfaces

- **Azure portal** → Azure AI Search resource blade; index/indexer/skillset authoring
- **ai.azure.com** — Foundry portal surfaces AI Search deployments for RAG flows
- **REST API + SDKs** (Python, .NET, JavaScript, Java) — `azure-search-documents`
- **Azure CLI + ARM / Bicep** — for provisioning and IaC
- **Integrated with [[Azure OpenAI Service]]'s "Your Data" feature** — AOAI's native RAG uses AI Search as the retrieval backend

## Recommended companions

- [[Azure OpenAI Service]] — for embeddings (`text-embedding-3-*`) and response generation
- [[Azure AI Document Intelligence]] — for parsing PDFs, images, forms into indexable chunks during indexer runs
- [[Azure Storage]] / Cosmos DB / [[Azure SQL]] — source systems feeding the indexers
- [[Microsoft Purview DSPM for AI]] — **GA today** — can discover and classify AI Search indexes that back AI apps for governance purposes, via the Azure AI subscription connector pattern
- [[Microsoft Entra ID]] — Managed Identity access to source systems and per-document security trimming
- [[Azure Monitor]] — query latency, indexer failure, throughput telemetry

## VAR positioning

- **The RAG backbone position.** For any customer building "ChatGPT on our data" on Azure, AI Search is the default retrieval layer. The conversation is rarely "should we use AI Search?" and almost always "which tier, and how do we size it?" — that's a services + consumption-optimization opportunity.
- **Hybrid retrieval + semantic ranker is the quality wedge.** Customers running homegrown RAG (pgvector + LangChain) often have quality complaints — missed keyword matches, weak re-ranking. AI Search's hybrid + semantic ranker on the customer's data typically produces visibly better top-k. Lead with a live comparison demo.
- **Integrated vectorization shortens the build.** The built-in skillset that chunks + embeds + indexes in a single pipeline cuts the stitched-it-ourselves timeline meaningfully — a Python script calling Document Intelligence + AOAI embeddings + AI Search index in series. VAR services motion: model and tune the skillset for the customer's specific corpus.
- **Foundry IQ is the upsell path.** For customers maturing beyond single-source RAG into multi-source + evaluation + agent integration, move to Foundry IQ on top of AI Search. It's the same retrieval backbone with more orchestration around it. Quote both together when the customer's horizon goes past POC.
- **Competitive landscape:**
    - **Elasticsearch / Elastic Cloud** — operational depth, hybrid search mature; wins in SIEM / observability / complex-aggregation use cases; weaker native AOAI integration.
    - **Pinecone** — vector-native managed service; simpler if the workload is vector-only; weaker BM25 hybrid.
    - **Weaviate / Milvus / Qdrant** — open-source vector DBs; strong for self-hosted or cost-sensitive scenarios.
    - **pgvector + PostgreSQL** — "just put vectors in Postgres"; cheapest path, weaker at enterprise scale + hybrid retrieval.
    - **Databricks Vector Search / Mosaic Retrieval** — for customers whose data gravity is Databricks Lakehouse.
    - **AWS Kendra / OpenSearch Service** — AWS-native equivalents in their respective shops.
- **Positioning vs. those:** Azure AI Search's differentiator is **native integration with the Microsoft AI stack** — AOAI embeddings + Document Intelligence + Foundry IQ + Entra-based security trimming, all provisioned against the same subscription. For Microsoft-shop customers that bundle saves multi-week integration work. Where AI Search loses: AWS-heavy or pure-vector workloads often pick Kendra/Pinecone for simpler fit.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure AI Foundry]] — platform; Foundry IQ is built on AI Search
- [[Azure OpenAI Service]] — embeddings source + generation model for RAG
- [[Azure AI Document Intelligence]] — doc parsing during indexer skillset runs
- [[Microsoft Purview DSPM for AI]] — governance over AI Search indexes backing AI apps (GA today, via Azure AI connector)
- [[Microsoft Fabric]] — data platform customers often pair Fabric + AI Search for enterprise-data RAG

## External links

- [Azure AI Search documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/search/)
- [Azure AI Search pricing](https://azure.microsoft.com/en-us/pricing/details/search/)
- [What's new in Azure AI Search](https://learn.microsoft.com/en-us/azure/search/whats-new)
- [Retrieval Augmented Generation (RAG) in Azure AI Search](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview)
