---
type: product
suite: Azure
category: ai
pillars: [Azure]
deployment-model: [cloud]
aliases: [Azure Speech, Speech Services, Cognitive Services Speech]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Azure OpenAI Service]]"
  - "[[Azure AI Foundry]]"
  - "[[Microsoft Teams]]"
  - "[[DAX Copilot]]"
tags: [product, azure, ai, speech, stt, tts]
url: https://learn.microsoft.com/en-us/azure/ai-services/speech-service/
---

# Azure AI Speech

> **Speech-to-text, text-to-speech, translation, and speaker recognition as a managed API.** Real-time + batch transcription, 100+ locales for STT, neural TTS with hundreds of prebuilt voices + custom-voice training, speech translation, and speaker recognition/diarization. Underpins [[Microsoft Teams]] live captions, [[DAX Copilot]] clinical transcription, and Copilot voice surfaces across M365. Standalone API for customers building non-Microsoft-surface voice apps.

## What it is

Speech is a group of voice-related APIs under the Azure AI services umbrella. The three primary surfaces:

### Speech-to-text (STT)

- **Real-time transcription** — streaming speech → text with sub-second latency; 100+ locales
- **Batch transcription** — async processing of pre-recorded audio; typically cheaper per-hour than real-time
- **Fast transcription** — high-throughput batch mode for large archives (announced 2024)
- **Custom Speech** — fine-tune base STT models on customer-specific vocabulary (medical terms, product names, industry jargon); substantially improves accuracy on specialized content
- **Speaker diarization** — identifies who spoke when in multi-speaker recordings
- **Conversation transcription** — multi-speaker transcripts with per-speaker labels

### Text-to-speech (TTS)

- **Neural TTS** — hundreds of prebuilt voices across 150+ locales; natural prosody
- **Custom Neural Voice** — train a synthetic voice on 30+ minutes of recorded speaker audio; requires Microsoft approval (responsible-AI gate)
- **SSML support** — fine-grained control over prosody, pitch, emotion, style
- **Personal Voice** — consumer-oriented voice cloning; limited to specific scenarios under RAI policy

### Voice Live (real-time voice agents)

- **Voice Live API** — managed speech-to-speech for low-latency voice agents; combines speech recognition, generative-AI dialog, and TTS in a single interface so developers don't have to chain STT → LLM → TTS themselves. Avatar output and action triggers built in. Common scenarios: contact-center bots, in-car assistants, voice-enabled tutors, HR voice tools
- **Text-to-speech avatar** — synthesize a photorealistic talking avatar from text + voice; real-time and batch modes
- **LLM speech** (preview) — LLM-enhanced STT model with deeper contextual understanding, multilingual support, and prompt-tuning; shares fast-transcription inference performance

### Additional capabilities

- **Speech translation** — real-time speech-to-speech or speech-to-text translation across 100+ languages
- **Speaker recognition** — voice-biometric identification / verification
- **Pronunciation assessment** — scored feedback for language learning

## Pricing model

**Consumption-based by modality,** priced per-hour (STT/translation) or per-character (TTS). Custom model training + hosting priced separately.

- **Real-time STT** — per audio-hour
- **Batch STT** — per audio-hour; cheaper than real-time
- **Fast transcription** — per audio-hour, separate SKU
- **TTS (standard neural)** — per 1M characters
- **Custom Neural Voice** — training cost + per-character usage with custom-voice premium
- **Translation** — per audio-hour or per character for text-side
- **Speaker recognition** — per transaction

**Typical project spend:** TODO — verify against Microsoft's Speech pricing page. Contact-center-sized STT workloads (thousands of agent-hours/month) commonly run thousands–tens-of-thousands monthly; enterprise meeting transcription via Teams is bundled and not directly Speech-billed.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure AI Speech** (this note) | Speech API services (STT, TTS, translation, speaker ID) | [[DAX Copilot]] | DAX Copilot is a **clinical-vertical product** built on Speech (medical transcription with ambient listening). DAX = packaged clinician SKU ($$); Speech = raw API. Don't quote Speech when the customer wants DAX — DAX has clinical workflow + EHR integration + regulatory posture Speech alone doesn't. |
| **[[DAX Copilot]]** | Clinical ambient documentation SKU | Speech | See above. |
| **[[Microsoft Teams]]** live captions / meeting transcripts | Teams-native speech features | Speech | Teams surfaces Speech under the hood, but Teams customers don't provision Speech separately — the capability is bundled in Teams licensing. Customers asking "how much for Teams transcripts?" — that's licensing, not a Speech deal. |
| **Whisper (OpenAI)** | OpenAI's open-source STT model | Azure AI Speech | Different underlying models. Whisper (available via [[Azure OpenAI Service]]) is single-model STT focused on generality + translation. Azure Speech is a managed service with customization, diarization, speaker ID, real-time streaming. Some customers run both — Whisper for research / large-batch, Speech for production real-time. |
| **AWS Transcribe / Polly, Google STT/TTS** | Competing cloud speech APIs | Speech | Feature peers — see VAR positioning. |

**Rule of thumb:** if the customer wants a turnkey clinical or customer-service vertical solution → DAX Copilot or a partner-built solution. If they want to build voice into their own app → Speech API. If they need real-time multi-speaker streaming at scale → Speech's real-time STT + diarization.

## Where it surfaces

- **Azure portal** → Speech resource blade
- **Speech Studio** (`speech.microsoft.com`) — interactive authoring for custom speech / custom voice / pronunciation assessment
- **REST API + SDKs** — Python, C#, Java, JavaScript, Objective-C, Swift, Go, C++
- **Speech CLI** — command-line tool for batch workflows
- **Embedded in [[Microsoft Teams]]** — live captions, meeting transcripts, Teams Calling transcription

## Recommended companions

- [[Azure OpenAI Service]] — pair Speech STT with AOAI for voice-to-LLM pipelines (speech → text → LLM → response → TTS)
- [[Azure AI Foundry]] — agents built in Foundry use Speech for voice interfaces
- [[Azure AI Content Safety]] — moderate TTS output or transcribed inputs
- [[Azure Storage]] — batch transcription inputs/outputs

## VAR positioning

- **Voice-enabled-Copilot is the 2026 wedge.** Customers building "talk to Copilot" interfaces or voice-first agents need Speech underneath. When positioning Foundry or AOAI for voice use cases, Speech is a required companion. Quote both as a bundle.
- **Contact-center transcription is the volume deal.** Customer service recording transcription — either for compliance (call recording) or for coaching (agent-quality review) — is a steady high-volume workload. Azure Speech + Custom Speech (domain-tuned models) typically outperforms generic STT on customer-service audio. VAR motion: volume-commitment pricing + Custom Speech model training as services.
- **DAX Copilot is a separate product for healthcare.** Customers in healthcare asking about "clinical transcription" should usually land on DAX Copilot, not raw Speech. DAX has EHR integration, clinical-vocabulary tuning, and regulatory posture (HIPAA / Epic integration) that Speech alone lacks. Don't conflate.
- **Custom Neural Voice is a high-touch deal.** Training a synthetic voice on a customer's brand voice-talent requires Microsoft's RAI approval, ~30+ min of recording, and licensed rights to the voice-talent's audio. Small deal volume but high per-deal ACV; consulting + voice-talent coordination + voice hosting.
- **Competitive landscape:**
    - **AWS Transcribe / Polly** — AWS-native equivalents; Transcribe is mature but narrower language coverage; Polly strong in TTS voice quality.
    - **Google Cloud STT / TTS (WaveNet)** — WaveNet voices are quality-competitive; Google's STT strong on code-switching / multilingual.
    - **Deepgram** — specialized STT vendor; often beats cloud giants on accuracy for contact-center audio; aggressive pricing.
    - **AssemblyAI** — developer-friendly STT with built-in diarization, sentiment, topic detection; strong for media/podcast transcription.
    - **ElevenLabs** — consumer/creator TTS with best-in-class voice cloning; narrower enterprise controls.
    - **OpenAI Whisper** (via [[Azure OpenAI Service]] or direct) — single-model STT, strong for research / multi-language batch.
- **Positioning:** Azure Speech's differentiator is **integration with Microsoft surfaces** — Teams, M365, Power Platform, Copilot. For a customer already on Microsoft voice infrastructure (Teams Phone, Teams meetings), Azure Speech avoids cross-cloud stitching. Where it loses: best-in-breed pure-play vendors (Deepgram, AssemblyAI, ElevenLabs) often beat it on specific dimensions — language coverage, accuracy on niche audio, voice quality.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Azure OpenAI Service]] — voice-to-LLM pipelines; Whisper also available in AOAI
- [[Azure AI Foundry]] — voice-enabled agents built in Foundry
- [[Microsoft Teams]] — surfaces Speech for live captions / transcripts
- [[DAX Copilot]] — clinical-vertical SKU built on Speech

## External links

- [Azure AI Speech documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/)
- [Azure AI Speech pricing](https://azure.microsoft.com/en-us/pricing/details/cognitive-services/speech-services/)
- [Speech Studio](https://speech.microsoft.com/)
- [Custom Neural Voice overview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/custom-neural-voice)
