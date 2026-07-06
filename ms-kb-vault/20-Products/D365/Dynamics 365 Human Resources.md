---
type: product
suite: D365
category: erp
pillars: [Dynamics-365]
deployment-model: [cloud]
in-skus: [D365-Finance-and-Operations]
aliases: [D365 HR, Dynamics 365 HR]
related:
  - "[[Dynamics 365 Finance]]"
  - "[[Microsoft Viva Suite]]"
tags: [product, d365, hr]
url: https://learn.microsoft.com/en-us/dynamics365/human-resources/
---

# Dynamics 365 Human Resources

> Core HR — employee records, benefits, leave/absence, compensation, org structure, position management. Core HRIS only; talent acquisition (ATS) and learning management (LMS) are delivered via partner integrations, not built-in.

## Tiers
- 🎫 **Dynamics 365 Human Resources** — $135/user/month (paid yearly) — full HR system for HRBPs, payroll liaisons, and HR administrators
- 🎫 **Human Resources Self Service** — $4/user/month (paid yearly) — manager/employee self-service tier (benefits enrollment, time-off requests, personal info updates) for general employees

> Prices verified April 2026 (per the [[40-Licensing/D365/Dynamics 365 Finance and Operations|F&O license note]], which carries HR pricing alongside the rest of the F&O family). Licensing details (channels, attach math, D365 Plan for Government exclusion, cross-agreement notes) on the same license note.

## Attach pricing
Subsequent qualifying D365 apps for the same user attach at **$30/user/month** (per MCA Product Terms — F&O-family attach rate). HR is frequently paired with [[Dynamics 365 Finance]] for payroll-adjacent workflows.

## Built on
- [[Microsoft Dataverse]]

## Where it surfaces

- **F&O web client** — `*.dynamics.com`; primary HRBP and admin interface for employee records, position management, compensation, benefits configuration
- **Employee Self-Service portal** — employees view pay history, benefits, time-off balances; submit address changes, dependent updates, leave requests
- **Manager Self-Service portal** — managers approve leave / expense / direct-report changes; access team-level reporting
- **Outlook integration** — leave-request approvals route to Outlook adaptive cards; benefits-enrollment reminders deliver via email
- **[[Microsoft Teams]] HR bot / app** — employee questions (PTO balance, benefits lookup, policy queries) route through a Teams app or HR support bot
- **[[Power Apps]] employee experience apps** — partner-built or customer-built apps over Dataverse-stored HR entities (onboarding workflows, internal job board, compensation reviews)
- **[[Viva Connections]] dashboards** — HR-relevant cards (benefits enrollment, payroll calendar, company holidays) surface on the Connections home site
- **[[Power BI]]** — pre-built HR content (headcount, attrition, comp distribution, time-off trends)

## Not the same as

| | What it is | Relationship to D365 HR |
|---|---|---|
| **Workday HCM** | Full-suite HCM (HRIS + Recruiting + LMS + Payroll-via-partner) | Workday is the dominant enterprise HCM. D365 HR is **narrower — core HRIS only**. Customers needing integrated ATS + LMS + payroll typically pick Workday and use Microsoft for Finance / SCM. Pairing Workday HCM with D365 Finance is common |
| **SAP SuccessFactors HCM** | Full-suite HCM (Employee Central + Recruiting + Learning + Compensation) | Direct enterprise competitor. SuccessFactors wins on SAP-shop integration + tier-1 enterprise references; D365 HR wins on Microsoft 365 integration + F&O attach for Microsoft-shop accounts |
| **Oracle HCM Cloud (Fusion)** | Oracle's enterprise cloud HCM | Strong on financial-services + government + Oracle-shop accounts. Same trade-off pattern as SuccessFactors |
| **ADP Workforce Now / ADP Vantage** | SMB-to-mid-market HRIS + payroll | ADP wins on integrated payroll (Microsoft does not ship payroll natively); ADP commonly used in US mid-market alongside D365 HR for HRIS + ADP for payroll |
| **BambooHR** | SMB HRIS | Below D365 HR's typical range; common in sub-200-employee Microsoft-shop accounts where lightweight HRIS is enough |
| **[[Microsoft Viva Suite]] / [[Viva Glint]]** | Employee experience + engagement surveys | Different buyer (HRBP vs manager/leadership). Viva is about listening and engagement; D365 HR is the system of record. **Customers commonly buy both** — they don't substitute |
| **Applicant Tracking Systems (ATS)** | Recruiting / hiring (Greenhouse, Lever, iCIMS, Workday Recruiting, SAP SuccessFactors Recruiting) | D365 HR has no native ATS. Customers integrate a third-party ATS (Greenhouse and iCIMS are the most common Microsoft-shop pairings) into D365 HR for the new-hire handoff |
| **Learning Management Systems (LMS)** | Compliance training + curriculum management (Cornerstone, SAP SuccessFactors LMS, Workday Learning, Saba, Docebo) | D365 HR has no native LMS. [[Viva Learning]] is **discovery, not LMS** — see the Viva Learning note. Customers needing compliance-grade LMS pick a third-party + integrate. |
| **Payroll** | Pay calculation + tax filing + direct deposit (ADP, Paychex, Ceridian Dayforce, Paycor, Workday Payroll, country-specific providers) | Microsoft does not ship payroll. Common partner integrations: ADP, Paychex, Ceridian Dayforce, Paylocity, country-specific providers (e.g., Avalara for global tax). HR is the system of record for employee data; payroll is a separate vendor and integration |

## VAR positioning

- **Don't pitch D365 HR against Workday / SAP SuccessFactors / Oracle HCM head-to-head for full-suite HCM deals.** D365 HR is narrower — core HRIS only. The right framing for Microsoft-shop customers: "use D365 HR for the HRIS system of record + integrate ATS + LMS + Payroll separately." Customers explicitly RFP'ing for full-suite HCM are usually Workday / SuccessFactors selections — D365 HR is not yet competitive in those deals.
- **F&O attach is the typical motion.** D365 HR is rarely standalone — the typical customer is on Finance + SCM and adding HR for benefits-accounting workflow integration with payroll partner. Standalone D365 HR (without F&O) is uncommon and competes against ADP / BambooHR more than enterprise HCM.
- **Self-Service tier ($4/u/mo) is significant cost savings** for general-employee population. On a 1,000-employee deployment, full HR licensing ($135 × 1,000) vs HRBP-team-only full HR + general-employee Self-Service ($135 × 30 + $4 × 970) is $135,000 vs $7,930 — a deal-defining number. Always quote Self-Service for the general population by default.
- **Payroll integration is the most common implementation gap.** Microsoft has no native payroll; customer needs partner integration day one. Quote partner services for ADP / Paychex / Ceridian integration explicitly. "Microsoft handles payroll" is incorrect framing.
- **HR pricing lives in the F&O license note, not a standalone HR license note.** Per [[40-Licensing/D365/Dynamics 365 Finance and Operations|F&O license note]] — HR is part of the F&O license family. If HR ever splits to its own license note (unlikely given the F&O attach mechanics), the cross-reference will need to update.
- **Microsoft Cloud for Healthcare / Financial Services / Manufacturing wrappers** — the industry-cloud wrappers don't add specific HR functionality but the F&O backbone they use includes HR. Don't position the wrappers as "HR-enhanced" — they're not.
- **Talent / Recruiting was previously called "Microsoft Dynamics 365 Talent" and was retired** — Microsoft retired the Talent module in 2019. Customers asking about Microsoft's recruiting product will not find one — direct them to LinkedIn Recruiter (Microsoft-owned but a separate product line) or third-party ATS.
- **Competitive landscape:** Workday HCM, SAP SuccessFactors, Oracle HCM Cloud, ADP Workforce Now, UKG (Ultimate Kronos), BambooHR (SMB), Ceridian Dayforce, Paycom, Paylocity. D365 HR wins on Microsoft 365 integration + F&O attach pricing for Microsoft-shop accounts. Loses on full-suite HCM (Workday / SuccessFactors / Oracle), integrated payroll (ADP, Ceridian), and SMB simplicity (BambooHR).

## Related
- [[Dynamics 365 Finance]] — payroll-adjacent GL postings and benefits accounting
- [[Microsoft Viva Suite]] — employee experience surface layered on M365 identity and HR data

## External links
- [D365 Human Resources pricing](https://www.microsoft.com/en-us/dynamics-365/products/human-resources-pricing)
- [D365 Human Resources docs](https://learn.microsoft.com/en-us/dynamics365/human-resources/)
