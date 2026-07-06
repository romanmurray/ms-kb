---
type: product
suite: Azure
category: ai
pillars: [Azure]
deployment-model: [cloud]
aliases: [Azure Vision, Computer Vision, Cognitive Services Vision]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure AI Document Intelligence]]"
  - "[[Azure AI Search]]"
  - "[[Azure AI Foundry]]"
tags: [product, azure, ai, vision, ocr]
url: https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/
---

# Azure AI Vision

> **Image and video analysis as a managed API** — OCR via the Read API, image tagging and captioning, object detection, dense captioning, video analysis, and Florence-based multimodal embeddings. Formerly part of the broader **Azure Cognitive Services / Computer Vision** family; rebranded to Azure AI Vision alongside the 2023 Azure AI services consolidation, and now nested under Microsoft's **Foundry Tools** umbrella. **Image Analysis 4.0 has been deprecated and retires September 25, 2028** — Microsoft is steering customers to replacement services for each scenario (Document Intelligence for OCR, the dedicated Face service for face scenarios, Cohere/SigLIP embeddings in Foundry for image embeddings, GPT-series models or Content Understanding for general analysis). Face recognition capabilities are separately gated under Microsoft's **Limited Access** responsible-AI policy (not open to all customers).

## What it is

Azure AI Vision covers the image/video side of Azure AI services. Two broad surfaces:

### Image analysis (Vision 4.0 / Florence-based) — deprecated, retires Sept 25, 2028

The Image Analysis 4.0 API and its Florence-based capabilities continue to operate until the **September 25, 2028** retirement date, but Microsoft has stopped major investment and is steering customers toward replacement services. The **Background Removal / Segment API** retired earlier on **March 31, 2025**.

- **Read API (OCR)** — extract plain text from images / scanned pages; multilingual; general-purpose OCR. **Replacement path:** Document Intelligence Read model
- **Image tags** — classify image content against a large taxonomy (objects, scenes, activities)
- **Dense captions** — region-by-region captions describing what's in specific parts of an image
- **Smart crops** — AI-driven cropping for thumbnails
- **Object detection** — identify and locate objects within an image. **Replacement path for general analysis:** GPT-series models or Azure Content Understanding in Foundry Tools
- **Florence-2 / Florence foundation models** — multimodal embeddings for image retrieval / search. **Replacement path for image embeddings:** Cohere Embed v4 or SigLIP in Foundry

### Video analysis

- **Video summarization + indexing** — frame extraction, scene detection, transcript alignment (complemented by [[Azure AI Speech]] for audio-side transcription)
- **Spatial analysis** (preview historically; verify current status) — counting people, detecting interactions in video streams; often used for retail/industrial scenarios under RAI approval

### Face API (now a separate service; Limited Access)

Face has split off into its own service alongside Image Analysis's deprecation. The dedicated Face service is now the canonical home for face scenarios, including detection, identification, and verification. Microsoft's Image Analysis migration guidance points face workloads to it directly.

- **Face detection** — locate faces in images (generally available)
- **Face identification / verification** — matching faces across images (**Limited Access** — requires Microsoft approval; restricted to specific use cases per Microsoft's responsible-AI policy)
- **Face attributes** — age, emotion, and similar attribute estimation were previously available and have been **retired or restricted** under the same RAI policy (verify current availability before quoting)

## Pricing model

**Per-transaction consumption,** priced per 1K transactions. Rates vary by feature (Read API, image analysis, Face API, etc.). Video analysis priced per-minute.

- **Read API (OCR)** — per 1K transactions
- **Image analysis** — per 1K transactions; bundle of tagging + captioning + object detection
- **Face API** — per 1K transactions (when approved for access)
- **Video analysis** — per video-minute

**Typical project spend:** TODO — verify against Microsoft's Vision pricing page. Low-volume use cases (thousands of images/day) run hundreds of dollars monthly; enterprise-scale image-catalog processing or live-video analysis reaches thousands–tens-of-thousands monthly.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure AI Vision** (this note) | General image/video analysis — OCR, tagging, captioning, objects | [[Azure AI Document Intelligence]] | Vision OCR extracts **raw text** from images. Document Intelligence extracts **structure** (tables, key-value pairs, layout) from documents. For enterprise document workflows, Document Intelligence. For "read text from a photo / receipt without structure," Vision Read. |
| **[[Azure AI Document Intelligence]]** | Structured extraction from forms/docs | Vision | Above. |
| **Azure Custom Vision** | Separate managed service for training custom image-classification / object-detection models | Azure AI Vision | Different product. Custom Vision is model-training-focused (customer brings labeled images, trains a custom classifier). Azure AI Vision uses pre-trained foundation models — no training step. |
| **Azure Video Indexer** | Dedicated video-indexing service with deeper NLP + Speech integration | Vision's video analysis | Video Indexer is a higher-level product built on Vision + Speech + NLP. For deep video understanding (media archives, broadcast workflows), Video Indexer. For point-in-time image or short-video analysis, Vision directly. |
| **Face API (still available)** | Face detection + identification | Facial-recognition services generally | Face API's detect + identify capabilities are under Microsoft's **Limited Access** policy — not every customer can use them. Certain attribute APIs (emotion, age) have been retired. **Verify current availability + approval path before including in a quote.** |

**Rule of thumb:** for enterprise document processing → Document Intelligence. For image search / catalog / tagging / content moderation → Vision. For video analytics at scale → Video Indexer. For custom image classification → Custom Vision. For facial recognition → Face API with RAI approval process.

## Where it surfaces

- **Azure portal** → Azure AI Vision / Computer Vision resource blade
- **Vision Studio** (`portal.vision.cognitive.azure.com`) — interactive playground
- **REST API + SDKs** — Python, .NET, JavaScript, Java, Go
- **Azure AI Search indexer skillsets** — OCR + image-tagging skills for enriching image-heavy indexes
- **Power Platform** — AI Builder connector for low-code image analysis

## Recommended companions

- [[Azure AI Search]] — index image content via Vision-powered skillsets for searchable catalogs
- [[Azure AI Document Intelligence]] — usually the right choice instead of Vision for business documents
- [[Azure Storage]] — source image storage for batch workflows
- [[Azure AI Foundry]] — multimodal agents use Vision for image-understanding steps

## VAR positioning

- **Vision is rarely the headline product in a deal.** Most Vision consumption lands as a line item in a broader AI project — image-enriched search index, moderation pipeline for user-generated content, shelf-checking retail solution, content-catalog tagging. VAR motion: position as an enabler, attach services to integrate it into the customer's downstream system.
- **Facial recognition is a high-friction conversation.** When a customer asks about face recognition (access control, employee badging, customer identification), be upfront about the **Limited Access** gate — it's not a standard turn-on. Microsoft's RAI review is a real step; some use cases are approved, some denied. If the customer's use case is borderline (especially anything resembling surveillance or emotion-attribute analysis), the conversation is likely a no. Set expectations early — bringing Face API into a deal and then finding out the RAI review blocks it is a credibility hit.
- **Image-catalog search is the retail/media wedge.** Retail customers with large SKU-image libraries, media companies with digital-asset archives, marketing teams with brand-asset catalogs — all benefit from Vision-powered tagging + dense captioning feeding AI Search. This is a repeatable services motion: Vision API calls + AI Search index + a thin search UI.
- **OCR choice: Vision Read vs Document Intelligence** is the first filter. Customers who think they need OCR often actually need Document Intelligence. Triage: does the customer have invoices/forms/contracts with structure? → Document Intelligence. Do they have arbitrary images with text to extract? → Vision Read.
- **Competitive landscape:**
    - **AWS Rekognition** — direct equivalent; comparable OCR, image analysis, face detection; similar RAI restrictions on face attributes.
    - **Google Cloud Vision** — strong OCR especially on dense/complex layouts; very strong on landmark/logo detection.
    - **Clarifai** — pure-play image AI with fine-grained custom-model training; strong for vertical applications.
    - **Roboflow** — developer-focused computer vision platform; strong for teams training + deploying custom object-detection models.
    - **AssemblyAI / Twelve Labs** for video understanding specifically.
- **Positioning:** Azure AI Vision's differentiator is **native integration into the Azure AI + M365 surfaces** — AI Search skillsets, Foundry agents, Power Platform AI Builder. For Microsoft-stack customers, it avoids cross-cloud stitching. Where it loses: best-in-breed image AI vendors (Clarifai, Roboflow) often have deeper custom-model training or vertical-specific capabilities.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure AI Document Intelligence]] — the structured-document sibling; usually the right product for business documents
- [[Azure AI Search]] — typical downstream consumer for image-catalog indexing
- [[Azure AI Foundry]] — multimodal agents built in Foundry use Vision for image-understanding steps

## External links

- [Azure AI Vision documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/)
- [Azure AI Vision pricing](https://azure.microsoft.com/en-us/pricing/details/cognitive-services/computer-vision/)
- [Vision Studio](https://portal.vision.cognitive.azure.com/)
- [Face API Limited Access policy](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/limited-access-identity)
