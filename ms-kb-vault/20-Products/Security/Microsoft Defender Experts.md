---
type: product
suite: Security
category: managed-services
status: ga
pillars: [Security]
deployment-model: [cloud]
aliases: [Defender Experts, MDX, Defender Experts for XDR, Defender Experts for Hunting, Defender Experts Suite]
part-of:
  - "[[Microsoft Security]]"
  - "[[Microsoft Defender XDR]]"
related:
  - "[[Microsoft Defender XDR]]"
  - "[[Microsoft Defender for Endpoint]]"
  - "[[Microsoft Defender for Cloud]]"
  - "[[Microsoft Security Copilot]]"
tags: [product, security, managed-service, mxdr, defender]
url: https://www.microsoft.com/en-us/security/services
---

# Microsoft Defender Experts

> **Microsoft's managed detection and response (MDR/MXDR) service family, delivered by Microsoft security analysts on top of the customer's [[Microsoft Defender XDR]] tenant.** Not a license SKU — a services engagement, contact-sales, custom-quoted. Umbrella brand covers two offerings: **Defender Experts for XDR** (24/7 managed XDR — Microsoft analysts triage, investigate, and respond to incidents across MDE, MDO, MDI, MDCA, and Entra ID) and **Defender Experts for Hunting** (proactive threat hunting, built into MDE P2 and included with the XDR service). An add-on, **Defender Experts for Servers**, extends coverage to [[Microsoft Defender for Cloud]] workloads. All three can be bought individually or bundled as the **Microsoft Defender Experts Suite**.

## The three offerings

| Offering | What it is | How it's sold |
|---|---|---|
| **Defender Experts for XDR** | Full managed XDR service — Microsoft analysts monitor the customer's Defender XDR incident queue 24/7, triage alerts, investigate incidents, and execute response actions (or guide the customer's SOC to act). Includes proactive hunting, Ask Defender Experts (on-demand analyst access), live dashboards/reports, quarterly service check-ins. | Separate contract from Defender XDR licensing; contact Microsoft Security team via [customer interest form](https://aka.ms/IWantDefenderExperts). Priced per-seat; quote varies by scope. |
| **Defender Experts for Hunting** | Human threat hunters running proactive hunting over the customer's Defender XDR data, surfacing threats missed by automated detection. No managed response. | **Included in [[Microsoft Defender for Endpoint]] P2** as "Endpoint Attack Notifications" and in the Defender Experts for XDR service. Rarely sold standalone. |
| **Defender Experts for Servers** | Extends Defender Experts for XDR coverage to server workloads protected by [[Microsoft Defender for Cloud]]. | Add-on to Defender Experts for XDR; same contract path. |

The bundle — **Microsoft Defender Experts Suite** — packages all three under one agreement. For customers with 500+ seats and/or cloud workloads, the service includes named **Security Delivery Experts (SDXs)** who partner with the customer's SOC.

## What it covers

Defender Experts for XDR operates on the customer's Defender XDR signals, meaning coverage depth follows licensing:

- **[[Microsoft Defender for Endpoint]]** — endpoint alerts and EDR data (requires MDE P2 for full value)
- **[[Microsoft Defender for Office 365]]** — email/collab alerts (requires MDO P2 for investigation depth)
- **[[Microsoft Defender for Identity]]** — identity attack detections
- **[[Microsoft Defender for Cloud Apps]]** — SaaS threat signals
- **[[Microsoft Entra ID]]** — cloud identity risk (Entra ID Protection signals)
- **[[Microsoft Defender for Cloud]]** — cloud workload signals (requires the Servers add-on)

Customers with thin Defender licensing see thin Defender Experts value. The prerequisite conversation is **"light up the full Defender XDR stack first, then add managed service"** — not the other way around.

## Where it fits vs third-party MSSPs

- **Defender Experts = Microsoft analysts on Microsoft's product.** Depth of product expertise is the differentiator — the team ships patches and knows the detection content the way no MSSP can.
- **Third-party MSSPs (Arctic Wolf, eSentire, Expel, Rapid7 MDR, CrowdStrike Falcon Complete)** — often *run on top of* Defender XDR for their Microsoft-shop customers. Not direct competitors for every deal; Microsoft and MSSP partners compete and collaborate depending on the account shape.
- **Where Defender Experts wins:** customers who want single-vendor accountability for both tooling and service, customers with deep Microsoft-stack commitment, customers whose compliance framework benefits from Microsoft-first-party service coverage.
- **Where MSSPs win:** customers with mixed-vendor security stacks (Defender XDR alongside CrowdStrike endpoint or Splunk SIEM), customers with established MSSP relationships, customers wanting more flexible SLA terms than Microsoft's standard contract.

## VAR positioning

- **Position as the SOC answer for MDE P2 customers without internal capability.** MDE P2 unlocks EDR + hunting + AIR — real SOC tools that go unused without SOC capability. For customers who lack that capability, the choices are (a) hire analysts, (b) contract an MSSP, (c) buy Defender Experts. The pitch is **"Microsoft's own analysts, using Microsoft's product, under one vendor relationship."**
- **Mandatory prereq: Defender XDR depth.** Don't quote Defender Experts to a customer without full Defender XDR licensing. The service value tracks directly with signal coverage; quoting it on an MDE-only customer leaves most of the service's capabilities unused.
- **Custom-quote motion.** Because pricing is contact-sales, bake a quote-turnaround into any engagement timeline. For smaller customers, partner MSSPs often deliver faster and cheaper.
- **No price on the public page.** Expect the customer to ask. The honest answer is "per-seat pricing scales with scope; Microsoft quotes after scoping the tenant." Frame it against the **all-in cost of building an equivalent 24/7 SOC internally** ($1-3M/year loaded for even a small follow-the-sun team) — the comparison usually lands in favor of managed service for mid-market.

## Related

- [[Microsoft Defender XDR]] — the service operates on the customer's XDR tenant
- [[Microsoft Defender for Endpoint]] — Endpoint Attack Notifications (the Hunting capability) is built into MDE P2
- [[Microsoft Defender for Cloud]] — covered via the Servers add-on
- [[Microsoft Security Copilot]] — Microsoft analyst productivity tool; indirectly relevant (internal use by the Experts team)

## External links

- [Defender Experts for XDR overview (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-xdr/dex-xdr-overview)
- [Microsoft Security services page](https://www.microsoft.com/en-us/security/services)
- [Defender Experts for Hunting (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-xdr/defender-experts-for-hunting)
- [Customer interest form](https://aka.ms/IWantDefenderExperts)
