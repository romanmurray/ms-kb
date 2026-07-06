---
type: moc
tags: [moc, roles]
---

# Roles MOC

Parent: [[🏠 Home]]

> License selection by persona. Use these to build customer recommendations — each role note carries the typical license stack, key products, and common gotchas for that buyer profile. The quick-mapping table below is the cheat sheet.

## Knowledge & productivity workers

The bulk of most enterprise deals. License sizing here drives the dominant per-seat economics.

- [[Information Worker]] — the default knowledge-worker persona. Business Premium for SMB, M365 E3/E5 for enterprise.
- [[Executive]] — usually full E5 + Copilot. The "give them everything" tier.

## IT, security & engineering

Technical buyers and operators. These personas often need higher-tier security entitlements (Entra ID P2, Defender XDR) regardless of base SKU.

- [[IT Administrator]] — admin-tier persona; PIM-managed; often needs E5 for governance even when bulk users are on E3.
- [[Security Analyst]] — SOC role; M365 E5 + [[Microsoft Security Copilot]] is the canonical stack.
- [[Developer]] — E3/E5 base + [[GitHub Copilot]] + [[Visual Studio]] subscription. Often the only role with a Visual Studio attach.

## Customer-facing roles

Personas where Dynamics 365 attaches alongside the M365 base. The role-specific Copilot capability used to ship as a standalone SKU; it's now bundled into the base [[Microsoft 365 Copilot]] license per the October 2025 consolidation.

- [[Sales Professional]] — M365 Copilot (with Sales capabilities) + [[Dynamics 365 Sales]].
- [[Customer Service Agent]] — M365 Copilot (with Service capabilities) + [[Dynamics 365 Customer Service]] / [[Dynamics 365 Contact Center]].

## Frontline workers

Distinct sizing motion — most-cost-sensitive seat type, usually outnumbers knowledge-worker seats in retail/manufacturing/healthcare. Don't size frontline like an info worker.

- [[Frontline Worker]] — [[Microsoft 365 F1]] / [[Microsoft 365 F3]]; Copilot rare; consider [[Microsoft 365 Copilot Chat]] for AI access without the $30 per-seat license.

## Quick mapping

| Persona | Typical SKU | Notes |
|---|---|---|
| Frontline | [[Microsoft 365 F3]] | Add Copilot rarely; consider [[Microsoft 365 Copilot Chat]] |
| Info worker (SMB) | [[Microsoft 365 Business Premium]] | Best value <300 seats |
| Info worker (Enterprise) | [[Microsoft 365 E3]] + [[Microsoft 365 Copilot]] | Or [[Microsoft 365 E5]] for security |
| Frontier knowledge worker | [[Microsoft 365 E7]] | When agents are in scope |
| Executive | [[Microsoft 365 E5]] + Copilot | Often gets full stack |
| Developer | E3/E5 + [[GitHub Copilot]] + [[Visual Studio\|Visual Studio Subscription]] | |
| Security analyst | [[Microsoft 365 E5]] + [[Microsoft Security Copilot]] | |
| Salesperson | E3/E5 + [[Microsoft 365 Copilot]] (Sales capabilities included) + [[Dynamics 365 Sales]] | |
| Customer service agent | E3/E5 + [[Microsoft 365 Copilot]] (Service capabilities included) + [[Dynamics 365 Customer Service]] | |

## Reference

- [Microsoft 365 plans for enterprise](https://www.microsoft.com/en-us/microsoft-365/business/compare-all-plans)
- [Microsoft 365 frontline plans](https://www.microsoft.com/en-us/microsoft-365/enterprise/frontline)
