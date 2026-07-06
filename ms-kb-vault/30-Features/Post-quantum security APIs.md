---
type: feature
category: security
in-skus: [Windows-11-Enterprise-E3]
aliases: [PQC, Post-quantum cryptography, Quantum-resistant cryptography]
provided-by:
  - "[[Windows 11 Enterprise]]"
included-in:
  - "[[Windows 11 Enterprise E3]]"
  - "[[Windows 11 Enterprise E5]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
related-features:
  - "[[Encryption at rest and in transit]]"
tags: [feature, windows, security, cryptography]
url: https://learn.microsoft.com/en-us/windows/win32/seccng/cng-portal
---

# Post-quantum security APIs

> Quantum-resistant cryptography exposed to applications on Windows — the NIST-standardized post-quantum algorithms (ML-KEM key encapsulation, ML-DSA signatures) ship in Microsoft's SymCrypt cryptographic library and surface to developers through the Cryptography API: Next Generation (CNG). Microsoft began rolling PQC support to Windows Insiders in 2025; **"post-quantum security APIs" was added to the [[Windows 11 Enterprise E3]] packaging in the July 2026 wave** (rollout completing by August 1, 2026). For compliance-driven customers this is a crypto-agility roadmap talking point, not a feature to demo — applications and certificate chains adopt the algorithms over time.

## Provided by

- [[Windows 11 Enterprise]] — PQC algorithms ship in the SymCrypt library and surface to applications through CNG (Cryptography API: Next Generation).

## Related features

- [[Encryption at rest and in transit]] — today's classical-cryptography baseline; the PQC APIs are the migration path as protocols and certificate chains move to quantum-resistant algorithms.

## Included in licenses

- 🎫 [[Windows 11 Enterprise E3]] — added in the July 2026 packaging wave
- 🎫 [[Windows 11 Enterprise E5]] — inherits the E3 feature set
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5]] — via the bundled Windows 11 Enterprise entitlement

## External links

- [Cryptography API: Next Generation (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/win32/seccng/cng-portal)
