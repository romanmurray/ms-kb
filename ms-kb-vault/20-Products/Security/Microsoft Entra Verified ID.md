---
type: product
suite: Security
category: verifiable-credentials
pillars: [Security]
deployment-model: [cloud]
in-skus: [Entra-Suite, M365-E7]
aliases: [Verified ID, Entra Verified ID]
part-of:
  - "[[Microsoft Entra Suite]]"
related:
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Entra Suite]]"
  - "[[Microsoft Entra External ID]]"
  - "[[Conditional Access]]"
  - "[[Microsoft Entra ID P2]]"
included-in:
  - "[[Entra Suite]]"
prerequisites:
  - "[[Microsoft Entra ID]]"
tags: [product, security, identity, verifiable-credentials, decentralized-identity]
url: https://www.microsoft.com/en-us/security/business/identity-access/microsoft-entra-verified-id
---

# Microsoft Entra Verified ID

> **Issue, verify, and revoke W3C-standard verifiable credentials.** Lets organizations issue tamper-evident digital credentials (employment verification, professional licensure, training completion, KYC attestation) that users hold in a wallet and present to any verifier — independent of any central identity authority. **Free** with any Entra ID subscription up to 50k transactions/month; **Face Check** biometric-match verification is premium (in [[Entra Suite]] or pay-as-you-go). Niche but strategically-important in the Entra family — the decentralized-identity leg of the stool.

## What it is

Microsoft Entra Verified ID is Microsoft's implementation of the W3C Verifiable Credentials (VC) standard. Organizations act as an **issuer** (vouching for something about a subject), a **holder** (the user, in their wallet), or a **verifier** (checking a presented credential against the issuer's public key). The credential is cryptographically signed by the issuer and held by the subject — not stored in the verifier's database — so verification works without the verifier calling back to the issuer's systems, and the subject chooses what to present.

### Core concepts

- **Verifiable credential** — a tamper-evident, cryptographically signed attestation (e.g., "this person is employed by Contoso as a nurse since 2023-03-01")
- **Issuer** — the org that signs and issues credentials (any tenant with Verified ID configured)
- **Holder / wallet** — user keeps credentials in Microsoft Authenticator or a standards-compliant wallet
- **Verifier** — any org / app that wants to validate a presented credential (checks the signature against the issuer's public DID)
- **Revocation** — issuers can revoke credentials; verifiers can check revocation status
- **Face Check (premium)** — biometric liveness + face match against the credential photo, preventing photo-of-credential replay attacks

### Typical use cases

- **Onboarding new employees / contractors** — prove "employed by X" + "completed training Y" via one or two VC presentations, replacing document uploads and portal logins
- **Helpdesk identity proofing** — verify "this caller is who they say they are" via a VC + Face Check, reducing social-engineering risk
- **Professional licensure** — nurses, doctors, attorneys carry a credential issued by their licensing body; verifying employers check presentations in seconds
- **KYC / age verification** — customer proves eligibility without handing over a full ID document

## Cost model

- **Baseline: FREE** with any [[Microsoft Entra ID]] subscription — **up to 50,000 transactions/month** (a transaction = issuance, verification, or revocation)
- **Above 50k transactions/month:** [[Microsoft Entra ID P1]] or [[Microsoft Entra ID P2]] license required on the issuer tenant
- **Face Check (biometric match):** premium feature; **8 Face Check verifications / seat / month** included in [[Entra Suite]] (pooled at tenant level); additional verifications are pay-as-you-go
- **No separate standalone Verified ID SKU** — it's either bundled with Entra ID or Face Check usage is metered

## Not the same as

| | What it is | When to use |
|---|---|---|
| **Microsoft Entra Verified ID** (this note) | W3C verifiable credentials — issue / verify / revoke | Onboarding, licensure, KYC, identity proofing across trust boundaries |
| **Passkeys / FIDO2** | Passwordless sign-in using cryptographic keys | Replace passwords on sign-in; NOT verifiable-credential territory |
| **[[Microsoft Entra External ID]]** | Customer Identity Access Management (CIAM) | Let external customers sign in with social / local accounts; not a VC platform |
| **Identity-proofing services** (Jumio, Onfido, Persona) | Initial document-based identity verification | One-time identity proofing; Verified ID can consume their output as a VC for ongoing re-use |

**Rule of thumb:** Passkeys = "**how** you sign in." Verified ID = "**claims about you** that can be re-presented without calling back to the issuer." Different problem domains — customers often confuse them because both feel "passwordless-adjacent."

## Where it surfaces

- **Microsoft Entra admin center** → Verified ID (credential templates, issuance APIs, verification APIs)
- **Microsoft Authenticator** — default wallet for storing and presenting credentials (also supports standards-compliant third-party wallets)
- **Custom apps** — Verified ID REST APIs for issuance / verification flows embedded in HR portals, onboarding flows, helpdesk tools
- **Microsoft Graph API** — programmatic credential management

## Prerequisites

- [[Microsoft Entra ID]] tenant (free tier covers up to 50k transactions; P1 / P2 required above)
- Domain verification for the issuer (proves the issuing org owns the domain claimed in the credential)
- Issuer key management via Azure Key Vault
- Verifier integration — custom app or third-party platform capable of issuing VC presentation requests

## VAR positioning

- **The hardest Entra Suite component to pitch — but highest-ceiling.** Verified ID is niche in 2026 (most customers aren't ready to deploy VCs at scale) but strategically important: every Entra Suite quote includes it, and customers who eventually deploy VCs will do so on whatever they already own. Discipline: **don't over-sell the immediate use case**; do plant the flag for future optionality.
- **The two highest-value concrete use cases in 2026:** (1) **helpdesk identity proofing with Face Check** — eliminates the "let me unlock your MFA" social-engineering vector that caused the MGM / Caesars breaches. Face Check is the single most-sellable Verified ID feature in the current threat landscape. (2) **contractor / frontline-worker onboarding** — issue a "proof of employment + training completion" VC, reducing onboarding cycles from days to minutes.
- **Cost framing:** Verified ID is functionally free at most customer transaction volumes — so the Suite math for Verified ID is "basically zero marginal cost." Position as a free adjunct to the Internet Access / Private Access / ID Governance value drivers in the Entra Suite pitch.
- **Ecosystem risk:** W3C VC adoption is real but uneven. Relying parties (other orgs verifying your credentials) need to exist for the ecosystem to compound. Microsoft, Workday, LinkedIn, and several US states are the prominent issuers / verifiers in 2026. For customers asking "who will verify our credentials?", scope the answer to their existing partners and the issuers / verifiers Microsoft publishes case studies on.
- **Competitive landscape:** Ping Identity Verify (launched 2024), Okta / Auth0 are building VC capabilities, IBM and various decentralized-identity startups (Dock, SpruceID, Trinsic) compete in the VC category. Microsoft's advantage is **tenant-native integration + Authenticator as wallet + Face Check + free at baseline volume**. For customers not already on Entra, VCs alone aren't the anchor — but for Entra shops, Verified ID is the path of least resistance.

## Related

- [[Microsoft Entra ID]] — base tenant where Verified ID runs
- [[Microsoft Entra Suite]] — parent bundle that includes Face Check allowance
- [[Microsoft Entra External ID]] — sibling CIAM product for external customer identities (different problem)
- [[Conditional Access]] — CA can consume Verified ID claim satisfaction as a policy condition (e.g., "user must present valid employment VC")
- [[Microsoft Entra ID P2]] — needed beyond 50k transactions/month

## External links

- [Microsoft Entra Verified ID product page](https://www.microsoft.com/en-us/security/business/identity-access/microsoft-entra-verified-id)
- [Verified ID pricing (Microsoft Azure)](https://azure.microsoft.com/en-us/pricing/details/microsoft-entra-verified-id/)
- [Verified ID documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/verified-id/)
- [Face Check introduction (Microsoft Entra Blog)](https://techcommunity.microsoft.com/blog/microsoft-entra-blog/face-check-with-microsoft-entra-verified-id/)
