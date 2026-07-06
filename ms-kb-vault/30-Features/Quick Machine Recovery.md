---
type: feature
category: endpoint
in-skus: [Windows-11-Enterprise-E3]
aliases: [QMR, Quick machine recovery, Remote Remediation]
provided-by:
  - "[[Windows 11 Enterprise]]"
included-in:
  - "[[Windows 11 Enterprise E3]]"
  - "[[Windows 11 Enterprise E5]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5]]"
related-features:
  - "[[Configuration Profiles]]"
  - "[[Windows Autopilot]]"
tags: [feature, windows, endpoint, resiliency]
url: https://learn.microsoft.com/en-us/windows/configuration/quick-machine-recovery/
---

# Quick Machine Recovery

> Boot-failure self-healing for Windows 11 — a device that can't boot enters the Windows Recovery Environment, connects to the network, scans Windows Update for a cloud remediation, applies it, and reboots without IT touching the machine. The OS capability ships in Windows 11 24H2 (build 26100.4700+); cloud remediation defaults ON for unmanaged Home/Pro devices and OFF for enterprise-managed devices until IT enables it. **"QMR for commercial" was added to the [[Windows 11 Enterprise E3]] packaging in the July 2026 wave** (rollout completing by August 1, 2026) — the managed-configuration surface for fleet-wide recovery policy.

## Provided by

- [[Windows 11 Enterprise]] — the OS capability; enterprise-managed configuration via the Intune Settings Catalog ("Remote Remediation" category) or the RemoteRemediation CSP (cloud remediation, auto remediation, retry intervals, recovery-network Wi-Fi credentials).

## Related features

- [[Configuration Profiles]] — QMR fleet policy deploys through the Intune Settings Catalog.
- [[Windows Autopilot]] — sibling device-lifecycle capability: Autopilot covers provisioning and reset; QMR covers boot-failure remediation in the field.

## Included in licenses

- 🎫 [[Windows 11 Enterprise E3]] — "QMR for commercial" added in the July 2026 packaging wave
- 🎫 [[Windows 11 Enterprise E5]] — inherits the E3 feature set
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5]] — via the bundled Windows 11 Enterprise entitlement

## External links

- [Quick machine recovery (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/configuration/quick-machine-recovery/)
