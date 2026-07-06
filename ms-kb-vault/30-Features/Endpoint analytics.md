---
type: feature
category: endpoint
aliases: [Intune Endpoint Analytics, Advanced Endpoint Analytics]
provided-by:
  - "[[Microsoft Intune]]"
included-in:
  - "[[Microsoft Intune Plan 1]]"
  - "[[Microsoft Intune Suite]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 F1]]"
  - "[[Microsoft 365 F3]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Enterprise Mobility + Security E3]]"
  - "[[Enterprise Mobility + Security E5]]"
related-features:
  - "[[Mobile Device Management]]"
  - "[[Configuration Profiles]]"
tags: [feature, intune, endpoint, analytics]
url: https://learn.microsoft.com/en-us/intune/analytics/endpoint-analytics-overview
---

# Endpoint analytics

> Telemetry and reporting for Windows device health — startup performance, app reliability, Windows Update compliance, battery health, anomaly detection against baseline. **Two-tier capability:** base Endpoint analytics ships in Microsoft Intune Plan 1 (every Intune-including SKU); Advanced Endpoint Analytics ships in [[Microsoft Intune Suite]] and, since July 1, 2026, in the [[Microsoft 365 E3]] / [[Microsoft 365 E5]] baseline. The Advanced tier adds anomaly detection, performance forecasting, and application-impact insights that the base tier lacks.

## Provided by

- [[Microsoft Intune]] — base Endpoint analytics ships in Microsoft Intune Plan 1; Advanced Endpoint Analytics is one of the Intune Suite capability set that entered the M365 E3 / E5 baseline on July 1, 2026.

## Related features

- [[Mobile Device Management]] — Windows devices must be Intune-enrolled (or co-managed with Configuration Manager) to report telemetry. macOS has partial support; iOS and Android are out of scope for endpoint-analytics telemetry.
- [[Configuration Profiles]] — the data backplane for surfacing configuration drift affecting startup performance and reliability.

## Included in licenses

Split by tier — base Endpoint analytics is universal across Intune-including SKUs; Advanced Endpoint Analytics is Intune Suite and, since July 1, 2026, the M365 E3 / E5 baseline.

**Base Endpoint analytics — every Intune-including SKU:**

- 🎫 [[Microsoft Intune Plan 1]] standalone
- 🎫 [[Microsoft 365 Business Premium]]
- 🎫 [[Microsoft 365 F1]] / [[Microsoft 365 F3]]
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5]] / [[Microsoft 365 E7]]
- 🎫 [[Enterprise Mobility + Security E3]] / [[Enterprise Mobility + Security E5]]

**Advanced Endpoint Analytics — Intune Suite, and M365 E3 / E5 baseline since July 1, 2026:**

- 🎫 [[Microsoft Intune Suite]] ($10/user/month standalone)
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5]] — since July 1, 2026 (see packaging shift below)

**July 2026 packaging shift — Advanced Endpoint Analytics entered M365 E3 and E5.** Microsoft's Dec 4, 2025 packaging announcement folded Intune Suite capabilities into [[Microsoft 365 E3]] and [[Microsoft 365 E5]] on July 1, 2026 (rollout completing by August 1, 2026, with 30-day advance Message Center notices per tenant). Both E3 and E5 gained Intune Plan 2 use rights, Remote Help, **Advanced Endpoint Analytics**, and Microsoft Tunnel for MAM. E5 additionally gained Endpoint Privilege Management (EPM), Enterprise App Management, and Microsoft Cloud PKI. Standalone Intune Suite continues to sell alongside for Intune-but-not-E3/E5 tenants. **VAR impact:** customers on M365 E3 / E5 who attached Intune Suite primarily for Advanced Endpoint Analytics get it at no additional cost since July 2026 — drop the redundant Suite attach at renewal.

## External links

- [Endpoint analytics overview (Microsoft Learn)](https://learn.microsoft.com/en-us/intune/analytics/endpoint-analytics-overview)
- [Advanced Endpoint Analytics (Microsoft Learn)](https://learn.microsoft.com/en-us/intune/analytics/advanced-analytics-overview)
- [Microsoft 365 packaging and pricing updates FAQ (Microsoft Licensing)](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates-FAQ)
