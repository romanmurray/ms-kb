---
type: feature
category: voice
in-skus: [Teams-Phone]
aliases: [Cloud Voicemail, Teams voicemail, Voicemail transcription, Microsoft Cloud Voicemail]
provided-by:
  - "[[Teams Phone]]"
included-in:
  - "[[Teams Phone]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Office 365 E5]]"
related-features:
  - "[[Auto Attendants]]"
  - "[[Call Queues]]"
tags: [feature, teams, voice]
url: https://learn.microsoft.com/en-us/microsoftteams/set-up-phone-system-voicemail
---

# Voicemail with transcription

> Cloud Voicemail service inside [[Teams Phone]] — automatic speech-to-text transcription of voicemail messages, custom greetings, language preferences per user, and delivery to the user's Exchange Online mailbox plus the Teams app voicemail tab. Transcription is included at no additional cost; quality varies by language but English / major European languages are production-grade as of 2026.

## Provided by

- [[Teams Phone]] — the cloud voicemail service is part of Teams Phone. Storage backend is the user's Exchange Online mailbox (universally bundled in any license that includes Teams Phone, so not a separate provider gate).

## Related features

- [[Auto Attendants]] — common terminal route for after-hours menu paths or unattended menu options.
- [[Call Queues]] — common timeout/overflow destination when no agent answers within the wait threshold.

## Included in licenses

- 🎫 [[Teams Phone]] — standalone add-on, $10/user/month
- 🎫 [[Microsoft 365 E5]] — Teams Phone bundled
- 🎫 [[Microsoft 365 E7]] — Teams Phone bundled (via M365 E5)
- 🎫 [[Office 365 E5]] — Teams Phone bundled

⚠ **Transcription quality varies by language.** Microsoft's Cloud Voicemail transcription is language-detected from the recorded message and runs on the Azure Speech backend, which expands its supported-language set as new models ship — Microsoft does not publish a fixed transcription-language count on the `manage-voicemail-policies` page (current Microsoft framing: "transcription is done based on the language detected in the recorded voicemail"). Accuracy is production-grade for English (en-US, en-GB, en-AU, en-CA, en-IN), major European languages (German, French, Spanish, Italian, Dutch, Portuguese), and major Asian languages (Japanese, Mandarin, Korean). Less-resourced languages may show degraded accuracy especially with technical vocabulary, accented speech, or background noise. Voicemails are always retained as audio regardless of transcription quality — transcription is supplementary, not authoritative.

⚠ **Mailbox storage is on Exchange.** Voicemails route to the user's Exchange Online mailbox as audio attachments with the transcription in the message body. Users without a mailbox (some kiosk/F-tier configurations) can't receive voicemail. Verify the target users have full Exchange Online mailboxes during scoping — this catches the rare edge case where Teams Phone is licensed but the underlying mailbox tier doesn't support voicemail delivery.

⚠ **Resource Account voicemail uses a shared mailbox.** When Auto Attendants or Call Queues route to voicemail, the messages land in a shared mailbox tied to the AA/CQ Resource Account, not in any user's mailbox. Distribution is configured at the AA/CQ level (notification email recipients, mailbox access permissions). For high-volume queues, this shared mailbox can outgrow Exchange retention defaults — set explicit retention policy at deployment time.

## VAR positioning

- **Don't undersell transcription.** Voicemail transcription is one of the underrated wins of Teams Phone over legacy PBX systems. Frontline workers can scan voicemail content in the Teams app without playing audio — fast triage, easier prioritization, searchable history. Surface this in cloud-PBX evaluation conversations alongside the AA + Queue migration story.
- **Multi-language deployments.** For organizations with global staff, the per-user language preference setting matters — voicemail recording is transcribed in the recipient's preferred language (not the caller's), so a French user receives French transcription of an English caller. Worth confirming language settings during deployment for multilingual sites.
- **Compliance posture.** Voicemail audio + transcription stored in Exchange inherits the user's mailbox compliance posture — [[Litigation Hold]], retention labels, eDiscovery all apply. For regulated industries (financial services, healthcare), this is a meaningful compliance simplification vs legacy voicemail systems with separate retention machinery.

## External links

- [Set up Cloud Voicemail (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/set-up-phone-system-voicemail)
- [Cloud Voicemail policies (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/manage-voicemail-policies)
- [Voicemail transcription languages (Microsoft Learn)](https://learn.microsoft.com/en-us/microsoftteams/what-are-cloud-auto-attendants)
