---
type: license
suite: M365
sku-family: Frontier
price-usd: 99.00
billing: per-user-per-month
seat-cap: unlimited
aliases: [M365 E7, Frontier Suite, Microsoft 365 Frontier]
includes-licenses:
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 Copilot]]"
  - "[[Microsoft Agent 365]]"
  - "[[Entra Suite]]"
includes-products:
  - "[[Copilot Cowork]]"
  - "[[Microsoft Defender XDR]]"
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Entra Agent ID]]"
  - "[[Entra Internet Access]]"
  - "[[Entra Private Access]]"
  - "[[Microsoft Entra Verified ID]]"
  - "[[Entra ID Governance]]"
includes-features:
  - "[[Agent governance]]"
  - "[[Anthropic Claude in Copilot]]"
  - "[[Identity Protection]]"
  - "[[Privileged Identity Management]]"
  - "[[Endpoint DLP]]"
  - "[[Auto-labeling]]"
  - "[[Customer Lockbox]]"
compatible-addons:
  - "[[Intune Suite]]"
  - "[[Teams Premium]]"
  - "[[Microsoft Defender Experts]]"
  - "[[Teams Phone]]"
best-for-roles:
  - "[[Executive]]"
  - "[[Information Worker]]"
  - "[[IT Administrator]]"
  - "[[Security Analyst]]"
best-for-industries:
  - "[[Financial Services]]"
  - "[[Healthcare]]"
  - "[[Government]]"
tags: [license, m365, enterprise, frontier, copilot, ai]
url: https://www.microsoft.com/en-us/microsoft-365-copilot/frontier-business-users
---

# Microsoft 365 E7 (Frontier Suite)

> The first new enterprise SKU since E5 (2015). Bundles E5 + Copilot + Agent 365 + Entra Suite at $99/user/month. **GA'd May 1, 2026.**

**Price:** $99.00 /user/month (annual commitment)
**Status:** **GA** (in market since 2026-05-01)
**Seat cap:** unlimited
**Channels:** CSP/NCE (primary at launch); EA/MPSA/MCA-E availability TBD per next Product Terms refresh
**Variants:** With Teams / No Teams (EU/EEA)
**Cross-agreement notes:**
- **Not in the April 13, 2026 Product Terms publish** (pre-dates GA). Re-verify Product Terms inclusion + agreement coverage at the next refresh post-2026-05-01.
- E7 inherits all M365 E5 components and use rights, plus the bundled Copilot / Agent 365 / Entra Suite. Cross-agreement notes for E5 (Office Servers Extended Use Rights, Office Pro Plus install rights — both EA/MPSA/OVOVS only, CSP/NCE excluded) likely carry forward — confirm in next Product Terms publish.
- **Academic equivalent:** none announced. Microsoft has not signaled a Frontier-tier academic SKU as part of the E7 launch.

## VAR positioning

- **The big 2026 enterprise sales motion.** E7's primary buyer is an existing M365 E5 customer attaching Copilot at scale, especially if Agent 365 or Entra Suite are next on the roadmap. For any customer running E5 + paid Copilot today and scoping at least one of those add-ons, E7 wins on TCO.
- **TCO math.** [[Microsoft 365 E5|E5]] ($60) + [[Microsoft 365 Copilot|Copilot]] ($30) + [[Microsoft Agent 365|Agent 365]] ($15) + [[Entra Suite]] ($12) = **$117 à la carte vs $99 bundled = ~15% saving**. The bundle discount widened automatically on July 1, 2026 when E5 rose from $57 to $60 — no E7 price change.
- **E7 implicitly inherits the July 1 E5 packaging expansion.** [[Microsoft Security Copilot]] (already in E5 since Jan 1, 2026), full Endpoint Privilege Management, Enterprise Application Management, Microsoft Cloud PKI, and the [[Intune Suite]] component subset all flow through E7 transitively from the E5 base. E7 was not separately listed in the [July 2026 packaging announcement](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates) — it inherits via E5.
- **[[Anthropic Claude in Copilot]] — verify subprocessor status at quote time.** Claude is selectable for grounding workloads in [[Microsoft 365 Copilot]] (and therefore E7). Hosted on AWS/GCP US data centers per Microsoft's April 3, 2026 trust-center disclosure; EU/EFTA/UK customers face a two-toggle gate (one tenant-level, one workload-level) and may hit data-residency conflicts. Confirm against the current Microsoft trust center page before pitching to an EU customer — Anthropic subprocessor status has shifted across three dated stanzas (Sept 2025 / Jan 7 2026 / April 3 2026).
- **Use the Agent 365 governance story to unblock AI-sprawl objections.** Customers worried about agent proliferation, identity for agents, and audit/compliance for AI-generated actions get the bundled answer ([[Microsoft Entra Agent ID]] + [[Microsoft Agent 365]] + [[Agent governance]]) inside E7 — without separate procurement cycles for each surface. Often the unlock for security-conservative buyers who'd otherwise stall a Copilot adoption.
- **Land/expand: pilot Frontier on a 100-500-seat business unit.** Don't jump the whole tenant to E7 day one. The pilot pattern lets the security/compliance team test agent governance under real workload before whole-enterprise migration, and lets finance validate the TCO math against a real attach profile.
- **Counter to Google Gemini Enterprise + Workspace.** Frontier is the "secure, governed, identity-rooted" answer. Google's bundled-AI play has weaker identity (no [[Conditional Access]] equivalent), no agent governance story, and no SSE bundle.
- **Stop-selling signals (post-GA).** Customers buying E5 + standalone Copilot + standalone Agent 365 + standalone Entra Suite at full attach should not see those line items quoted separately on renewals after May 1, 2026 — collapse to E7. Standalone Copilot + Agent 365 stay relevant for customers buying ≤2 of the three Frontier add-ons (Copilot / Agent 365 / Entra Suite) — under that threshold, the bundle math doesn't pay off.
- **Channel and procurement caveats.** CSP/NCE is the only confirmed channel at GA. EA, MPSA, MCA-E are TBD pending Product Terms publish post-GA. Customers on multi-year EAs may not see E7 in their procurement catalog until the next Product Terms refresh — model the renewal timing accordingly.

## Step-down paths

- ⬇ [[Microsoft 365 E5]] + à-la-carte stitching ([[Microsoft 365 Copilot]] $30 + [[Microsoft Agent 365]] $15 + [[Entra Suite]] $12) — same component coverage at a ~15% premium
- ⬇ [[Microsoft 365 E5]] + [[Microsoft 365 Copilot]] only — drop agent governance + modern SSE if those aren't in scope yet
- ⬇ [[Microsoft 365 E5]] alone — drop the AI tier entirely

## Compatible add-ons

- 🎫 [[Intune Suite]] — full Suite (incl. [[Mobile Threat Defense]]) still attachable on top of E7. The component subset E5 includes since July 2026 covers most use cases; standalone Suite is for customers who specifically need MTD.
- 🎫 [[Teams Premium]] — advanced meeting protections, AI-generated meeting features, and webinar capabilities not in E7's base bundle.
- 🎫 [[Microsoft Defender Experts]] — managed-SOC services (Defender Experts for XDR, Defender Experts for Hunting). Layered on top of E7's [[Microsoft Defender XDR|Defender XDR]] base.
- 🎫 Microsoft Calling Plans — PSTN dial-tone for the [[Teams Phone]] PBX inherited from E5. Required for full PSTN voice deployment.

## Includes (licenses)

- [[Microsoft 365 E5]] — full superset; everything in E5 is bundled (E3 + EMS E5 + [[Power BI Pro]] + [[Teams Phone]] PBX + [[Microsoft Defender XDR]] + [[Microsoft Purview]] + [[Microsoft Security Copilot]] since Jan 1, 2026)
- [[Microsoft 365 Copilot]] — also separately quotable as a $30 add-on. Includes [[Anthropic Claude in Copilot]] selectability.
- [[Microsoft Agent 365]] — also separately quotable as a $15 add-on
- [[Entra Suite]] — also separately quotable as a $12 add-on

## Includes (products)

- [[Copilot Cowork]] (research-preview status, not GA)
- All M365 E5 product surfaces flow through transitively: [[Microsoft Defender XDR]], [[Microsoft Entra ID]] P2, full [[Microsoft Purview]] stack, [[Microsoft Security Copilot]] (with E5's bundled SCU allocation), [[Power BI Pro]], [[Teams Phone]] PBX
- [[Microsoft Entra Agent ID]] (GA'd May 1, 2026 alongside E7)
- [[Entra Internet Access]] (SWG)
- [[Entra Private Access]] (ZTNA)
- [[Microsoft Entra Verified ID]]
- [[Entra ID Governance]]

## Includes (key features)

- [[Agent governance]] — lifecycle, identity, compliance for AI agents
- [[Anthropic Claude in Copilot]] — selectable model option for Copilot grounding (verify subprocessor status at quote time)
- Copilot in every Office app + Copilot Chat + Pages + Researcher + Analyst
- Inherits all M365 E5 key features ([[Identity Protection]], [[Privileged Identity Management]], [[Endpoint DLP]], [[Auto-labeling]], [[Customer Lockbox]])

## Best for

- Roles: [[Executive]], [[Information Worker]], [[IT Administrator]], [[Security Analyst]]
- Org size: enterprises committing to AI-first workplace, typically with existing E5 + Copilot footprint
- Industries: regulated ([[Financial Services]], [[Healthcare]], [[Government]]) where agent governance is the unlock for AI adoption

## External links

- [Frontier Suite for Business landing page](https://www.microsoft.com/en-us/microsoft-365-copilot/frontier-business-users)
- [Introducing the Frontier Suite (Official Microsoft Blog, March 9, 2026)](https://blogs.microsoft.com/blog/2026/03/09/introducing-the-first-frontier-suite-built-on-intelligence-trust/)
- [Powering Frontier Transformation with Copilot and Agents (Microsoft 365 Blog, March 9, 2026)](https://www.microsoft.com/en-us/microsoft-365/blog/2026/03/09/powering-frontier-transformation-with-copilot-and-agents/)
