---
type: product
suite: D365
category: erp
pillars: [Dynamics-365]
deployment-model: [cloud]
in-skus: [D365-Finance-and-Operations]
aliases: [SCM, D365 SCM, Dynamics 365 SCM]
related:
  - "[[Dynamics 365 Finance]]"
  - "[[Microsoft Cloud for Manufacturing]]"
tags: [product, d365, erp, supply-chain]
url: https://learn.microsoft.com/en-us/dynamics365/supply-chain-management/
---

# Dynamics 365 Supply Chain Management

> Enterprise ERP for manufacturing, inventory, warehouse, transportation, master planning, and procurement. Part of the F&O family (formerly "Dynamics AX"); enterprise-tier — distinct lineage from [[Dynamics 365 Business Central]] (SMB ERP, NAV lineage).

## Tiers
- 🎫 **Dynamics 365 Supply Chain Management** — $210/user/month (paid yearly) — full product: manufacturing execution, warehouse management, inventory, procurement, master planning
- 🎫 **SCM Premium** — $300/user/month (paid yearly) — adds Copilot-driven demand-planning capabilities

> Prices verified against [SCM pricing page](https://www.microsoft.com/en-us/dynamics-365/products/supply-chain-management), April 2026. Licensing details (channels, attach math, cross-agreement notes) on [[40-Licensing/D365/Dynamics 365 Finance and Operations|the F&O license note]].

## Attach pricing
Subsequent qualifying D365 apps for the same user attach at **$30/user/month** (per MCA Product Terms). SCM is almost always deployed alongside [[Dynamics 365 Finance]].

## F&O family
SCM shares infrastructure with the rest of the F&O family:
- [[Dynamics 365 Finance]]
- [[Dynamics 365 Project Operations]]
- [[Dynamics 365 Commerce]]

These are typically licensed together and deployed on a shared Dataverse + F&O backbone.

## Built on
- [[Microsoft Dataverse]]

## Where it surfaces

- **F&O web client** — `*.dynamics.com`; primary admin interface for production planning, master planning, inventory, procurement
- **Warehouse Management mobile app** — Android / Windows-handheld app for warehouse-floor work (receiving, picking, putaway, cycle counts) — runs on ruggedized scanners (Zebra, Honeywell, Datalogic)
- **Production floor execution** — Manufacturing Execution System (MES) integration via partner products and Power Platform connectors; Microsoft does not ship a native MES
- **[[Power BI]]** — pre-built SCM content (inventory aging, supplier scorecards, production-throughput dashboards)
- **[[Microsoft 365 Copilot]] / SCM Copilot** — Premium tier Copilot-driven demand-planning capabilities (per release wave; verify GA at quote time)
- **Outlook / Teams approvals** — purchase-order approvals, vendor onboarding, change-order routing via adaptive cards
- **[[Power Automate]] / [[Power Apps]]** — Dataverse-backed SCM entities accessible for custom approval flows, vendor portals, supplier collaboration apps
- **Electronic Data Interchange (EDI)** — partner-built EDI integrations (TrueCommerce, Cleo, SPS Commerce, ECS) for retail / automotive / aerospace trading-partner connectivity

## Not the same as

| | What it is | Relationship to D365 SCM |
|---|---|---|
| **[[Dynamics 365 Business Central]]** | SMB ERP with light manufacturing in Premium tier | BC handles SMB single-site light manufacturing; SCM is enterprise multi-site / multi-entity. Different product, different codebase |
| **SAP S/4HANA SCM** (manufacturing + EWM) | Enterprise SAP supply chain | The primary enterprise competitor. SAP wins on tier-1 manufacturing reference customers + process-industry depth (chemicals, oil/gas) + SAP-shop ecosystem; SCM wins on Microsoft 365 integration + Copilot + lower TCO outside SAP-shop accounts |
| **Oracle SCM Cloud (Fusion)** | Oracle's enterprise cloud SCM | Direct enterprise competitor. Strong on financial-services + government + Oracle-shop accounts; SCM wins on Microsoft integration + manufacturing-execution flexibility |
| **Blue Yonder (formerly JDA)** | Best-of-breed supply-chain planning + warehouse management | Blue Yonder competes on planning depth (demand, supply, fulfillment optimization) and tier-1 retail reference base. Many enterprises run Blue Yonder for planning + a separate ERP for transactional work; D365 SCM Premium narrows that gap with Copilot-driven demand planning |
| **Kinaxis (RapidResponse)** | Concurrent supply-chain planning platform | Strong in tier-1 manufacturing for what-if scenario modeling. Often a partner-of-record alongside SAP or Oracle ERP; can run alongside D365 SCM with integration |
| **Manhattan Active Supply Chain / Manhattan Active Omni** | Best-of-breed warehouse + omnichannel | Strong in retail and 3PL warehouse implementations. D365 SCM's warehouse-management capability is competitive; Manhattan wins for tier-1 retailers running complex omnichannel allocation |
| **SCM Premium ($300/user/month)** | Adds Copilot-driven demand-planning capabilities | Premium scope was over-stated in earlier versions of this note (claimed advanced WMS + IoT) — actual Premium scope per April 2026 pricing page is **Copilot-driven demand-planning only**. Standard advanced WMS and IoT capabilities are in base SCM |

## VAR positioning

- **Almost always paired with [[Dynamics 365 Finance]].** SCM-only deployments are rare — manufacturing customers need Finance for GL / AP / multi-entity consolidation. Quote Finance + SCM together; the second-app attach at $30/u/mo per [[40-Licensing/D365/Dynamics 365 Finance and Operations|F&O license note]] makes the bundle math work.
- **Premium tier scope confusion is a real R1 lesson.** Earlier framing claimed Premium added advanced WMS + IoT; current pricing-page scope is **Copilot-driven demand planning only**. If a customer asks specifically about advanced WMS or IoT differentiation, verify whether those are now part of standard SCM or have moved to ISV / partner offerings.
- **MES is partner territory.** Microsoft does not ship a native Manufacturing Execution System layer. Mid-market manufacturers can run light shop-floor work in SCM directly; tier-1 manufacturers integrate a third-party MES (Aptean, Aegis, Plex, Apriso, Critical Manufacturing, ProShop). Don't claim parity with SAP MII / Oracle MES.
- **Warehouse Management is a real wedge** — Microsoft has invested heavily in F&O WMS (mobile app, location directives, work templates, wave processing). For 3PLs and complex distribution, this is competitive against Manhattan and Blue Yonder. Lead with the WMS demo for retail / distribution customers.
- **Microsoft Cloud for Manufacturing wrapper** — [[Microsoft Cloud for Manufacturing]] bundles SCM + Azure IoT + Fabric + adjacent manufacturing-specific tooling. Position for tier-1 RFPs against SAP / Oracle. The wrapper is industry orchestration; the core ERP is SCM.
- **ISV ecosystem matters in vertical fits.** Aptean, IQMS (now Dassault DELMIAworks), Plex, IFS — strong in process manufacturing, automotive, aerospace. SCM wins for discrete manufacturing + distribution; vertical-specific complexity often pulls in an ISV or competitor.
- **Implementation is partner-led and substantial.** Tier-1 GSI partners (Avanade, EY, Deloitte, KPMG, HSO, Sikich, RSM, Western Computer) run multi-quarter implementations. Greenfield SCM typically 9–18 months. Quote partner services explicitly.
- **Competitive landscape:** SAP S/4HANA SCM, Oracle SCM Cloud, Infor CloudSuite (process / discrete), IFS Cloud (asset-intensive), Blue Yonder (planning), Kinaxis (planning), Manhattan Active (WMS / omnichannel), QAD (automotive / life sciences). SCM wins on Microsoft 365 + Power Platform integration + Copilot + non-SAP-shop pricing. Loses on tier-1 manufacturing references (SAP) + process-industry depth + planning-only deployments (Blue Yonder, Kinaxis).

## Related
- [[Dynamics 365 Finance]] — almost always bought together
- [[Microsoft Cloud for Manufacturing]] — industry-cloud wrapper for manufacturing-heavy deployments

## External links
- [D365 SCM pricing](https://www.microsoft.com/en-us/dynamics-365/products/supply-chain-management-pricing)
- [D365 SCM docs](https://learn.microsoft.com/en-us/dynamics365/supply-chain-management/)
