---
type: industry
aliases: [NPO, Charity, NGO]
relevant-products:
  - "[[Microsoft Cloud for Nonprofit]]"
  - "[[Dynamics 365 Sales]]"
  - "[[Dynamics 365 Customer Insights]]"
common-licenses:
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 Business Premium]]"
tags: [industry, nonprofit]
url: https://www.microsoft.com/en-us/nonprofits
---

# Nonprofit

> Qualified nonprofits receive discounted and donated Microsoft licenses via Microsoft Philanthropies. Smaller IT teams, tight budgets, donor data + volunteer management are the defining workloads.

## Nonprofit-specific offers

- **Microsoft 365 Business Basic for Nonprofit** — donated (free) for qualified orgs up to 300 seats
- **Microsoft 365 Business Premium for Nonprofit** — steeply discounted (historically ~$5.50/u/mo). Nonprofit pricing adjusts proportionally with commercial pricing, holding the 60–75% discount — the July 2026 commercial increases moved most nonprofit figures (Business Premium's commercial price was unchanged, but verify the current nonprofit figure at quote time)
- **Microsoft 365 E1 / E3 / E5 grants or discounts** — available at nonprofit pricing; grants cover a subset of seats
- **Dynamics 365 grants** — donated seats for qualifying Dynamics apps (limits apply)
- **Azure sponsored credits** — grant credits per calendar year for qualifying nonprofits
- **[[Microsoft Cloud for Nonprofit]]** — Common Data Model for Nonprofits on Dataverse (constituent profile, donor management, volunteer engagement, program delivery)

## Common license mix

- **Small NPO (<25 staff):** donated Business Basic + selectively paid Business Premium for leadership
- **Mid-size NPO:** Business Premium nonprofit-discounted for most staff; E3/E5 nonprofit-priced for IT + compliance-sensitive roles
- **Large NPO / INGO:** Enterprise SKUs at nonprofit pricing; often GCC for US-federal-grant work

## Key products

- [[Microsoft Cloud for Nonprofit]] — unified data model
- [[Dynamics 365 Sales]] — donor relationship management
- [[Dynamics 365 Customer Insights]] — donor segmentation and campaigns
- [[Microsoft Teams]] — volunteer coordination + remote staff
- Microsoft Power Apps — volunteer apps, event registration

## Regulatory considerations

- **Sector-dependent** — nonprofits in healthcare inherit HIPAA; nonprofits in education inherit FERPA; international NGOs may fall under GDPR + local-jurisdiction laws
- **IRS 501(c)(3) / equivalent status** — eligibility for Microsoft's nonprofit offers (TechSoup-validated in most markets)
- **Donor privacy** — state-level charitable-solicitation laws; donor-intent and anonymity agreements
- **PCI DSS** — if accepting donor card payments directly (most orgs offload to payment processors)
- **OFAC / sanctions screening** — for INGOs with international grants or disbursements

## Key concerns

- Eligibility validation happens through Microsoft's nonprofit hub (TechSoup partnership). Each org must maintain current validation to keep donated seats.
- Donated seats are a discrete allocation — additional seats must be nonprofit-priced or commercial-priced; nonprofits routinely mix donated + discounted + commercial SKUs.
- Grants / sponsored Azure credits are per calendar year and do not roll over — track consumption actively.
- Nonprofit data estates frequently combine donor CRM + fundraising + program delivery data; [[Microsoft Cloud for Nonprofit]] standardizes this on Dataverse, but many NPOs still use third-party donor databases (Raiser's Edge, Salesforce NPSP).

## External links

- [Microsoft for Nonprofits](https://www.microsoft.com/en-us/nonprofits)
- [Microsoft Cloud for Nonprofit](https://www.microsoft.com/en-us/industry/nonprofit)
- [TechSoup nonprofit validation](https://www.techsoup.org/)
- [Nonprofit offers + eligibility](https://learn.microsoft.com/en-us/nonprofits/)
