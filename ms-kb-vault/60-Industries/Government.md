---
type: industry
aliases: [Public Sector, Federal, SLG, GovCon]
relevant-products:
  - "[[Microsoft Sentinel]]"
  - "[[Microsoft Defender XDR]]"
  - "[[Microsoft Purview]]"
common-licenses:
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft Purview Suite]]"
  - "[[Microsoft Defender Suite]]"
  - "[[Microsoft Sentinel]]"
tags: [industry, regulated, government]
url: https://www.microsoft.com/en-us/industry/government
---

# Government

> US Federal, State & Local (SLG), defense, and defense-industrial-base (DIB). Sovereign clouds with separate compliance boundaries; EU and UK have their own analogs. Pricing premium over commercial; feature parity trails commercial by 3–12 months.

## Sovereign cloud variants (US)

- **Microsoft 365 GCC** — US government community; unclassified-but-sensitive (FBI CJIS, FedRAMP High accredited)
- **Microsoft 365 GCC High** — DoD Impact Level 5 (IL5); ITAR-compliant; validated against DFARS 7012 / NIST 800-171
- **Microsoft 365 DoD** — Impact Level 6 (IL6); restricted to DoD tenants
- **Azure Government** — Azure's corresponding sovereign cloud (GCC and GCC High Azure regions)
- **Microsoft Cloud for Sovereignty** — control plane for regulated public-sector tenants outside the US sovereign clouds

## License differences

- Pricing premium over commercial (often 15–30%+)
- Not all features are at parity — always check the GCC / GCC High service map before promising a feature
- Some features never ship to GCC High (e.g., certain third-party-dependent Copilot integrations)
- Separate tenant, separate identity realm — no cross-tenant federation with commercial by default

## Common license mix

- **Federal civilian / SLG:** [[Microsoft 365 E5]] GCC + [[Microsoft Sentinel]] (consumption)
- **DoD / DIB:** [[Microsoft 365 E5]] GCC High; IL5 workloads land in GCC High Azure regions
- **Classified:** DoD-only; not commercially available

## Regulatory considerations

- **FedRAMP High** — federal cloud authorization baseline (GCC High, Azure Government)
- **DoD Impact Levels (IL2 / IL4 / IL5 / IL6)** — DoD-specific authorization levels
- **DFARS 252.204-7012 + NIST 800-171** — defense-contractor cybersecurity
- **CMMC 2.0** — Cybersecurity Maturity Model Certification; Levels 1–3, flow-down from DoD contracts
- **CJIS** — FBI Criminal Justice Information Services security policy (SLG law enforcement)
- **ITAR / EAR** — export-controlled technical data; US-person-only handling
- **FISMA** — US federal information-systems security management
- **NARA / 44 USC 3301** — federal recordkeeping + retention

## Key concerns

- GCC ≠ GCC High ≠ DoD. Misidentifying the target cloud is the #1 deal-killing error — validate the customer's authorization requirement BEFORE quoting a cloud.
- [[Microsoft 365 Copilot]] availability in sovereign clouds trails commercial — check current GA status in GCC and GCC High at quote time.
- Defense-industrial-base firms flowing down DFARS 7012 / CMMC Level 2 typically MUST be on GCC High; commercial tenants do not satisfy the CUI handling requirement.
- Migration from commercial → GCC High is a tenant re-creation, not an upgrade. Plan identity + data migration as a net-new project.

## External links

- [Microsoft Government](https://www.microsoft.com/en-us/industry/government)
- [Microsoft 365 Government service descriptions](https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-platform-service-description/office-365-us-government/office-365-us-government)
- [Microsoft Azure Government](https://learn.microsoft.com/en-us/azure/azure-government/)
- [Microsoft CMMC acceleration](https://learn.microsoft.com/en-us/azure/compliance/offerings/offering-cmmc)
