---
type: architecture
deployment-model: [cloud]
aliases: [Copilot Deployment]
uses-products:
  - "[[Microsoft 365 Copilot]]"
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Intune]]"
  - "[[Microsoft Purview]]"
  - "[[Copilot Studio]]"
  - "[[Microsoft Agent 365]]"
  - "[[Viva Insights]]"
suggested-licenses:
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft Purview Suite]]"
  - "[[Microsoft 365 Copilot]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
tags: [architecture, copilot, ai]
url: https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-overview
---

# Copilot Readiness Pattern

> Pre-deployment checklist to avoid oversharing, hallucination, and ROI failure for [[Microsoft 365 Copilot]].

## Phase 1 — Identity & access hygiene

- [[Conditional Access]] with [[Multi-Factor Authentication]]
- Disable legacy auth
- Audit [[SharePoint Online]] and [[OneDrive for Business]] sharing posture (Restrict sharing, default link types)

## Phase 2 — Information protection

- Deploy [[Sensitivity Labels]] (default labels, mandatory labeling)
- Enable [[Auto-labeling]] for SharePoint sites holding sensitive data
- [[Purview DLP]] policies on sensitive data types

## Phase 3 — Pilot

- 100–300 users, 90 days
- Measure with Copilot Dashboard in [[Viva Insights]]
- Use [[Microsoft Purview DSPM for AI|DSPM for AI]]

## Phase 4 — Scale

- Roll out by department, lead with high-ROI personas ([[Information Worker]], [[Sales Professional]], [[Executive]])
- Build agents in [[Copilot Studio]]; govern with [[Microsoft Agent 365]]

## Suggested licensing

- 🎫 [[Microsoft 365 E3]] minimum + [[Microsoft Purview Suite]] + [[Microsoft 365 Copilot]]
- Or: [[Microsoft 365 E5]] + Copilot
- Aspirational: [[Microsoft 365 E7]]

## External links

- [M365 Copilot product page](https://www.microsoft.com/en-us/microsoft-365/copilot)
- [Copilot Adoption Hub](https://adoption.microsoft.com/en-us/copilot/)
