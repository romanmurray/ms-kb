---
type: product
suite: Power-Platform
category: low-code
pillars: [Power-Platform]
deployment-model: [cloud]
aliases: [Power Apps Portals, Power Portals]
tags: [product, power-platform, low-code, external-facing]
url: https://learn.microsoft.com/en-us/power-pages/
---

# Power Pages

> External-facing low-code websites built on [[Microsoft Dataverse]]. Successor to Power Apps Portals — same underlying engine, repackaged with a sharper maker experience and cleaner licensing.

## Why it matters for VARs

Any Power Platform customer who wants partner/customer/community portals ends up here. The common alternative — building a Dataverse-backed portal in Power Apps — doesn't actually work (Power Apps licensing is per authenticated internal user; external access requires Pages). This note is the one to reach for when the ask is "can a customer/partner access Dataverse from the outside."

## Licensing model

Per-site per-month with separate meters for **authenticated** vs **anonymous** users. Each site buys a base capacity; overages ride user packs.

- 🎫 **Authenticated users site** — ~$200/site/month for the first 100 monthly authenticated users. Additional auth-user packs add capacity in increments. Authenticated = user signs in with an identity provider (external Entra, Microsoft account, LinkedIn, Google, custom OIDC).
- 🎫 **Anonymous users site** — ~$75/site/month for the first 500 monthly anonymous users. Additional anon-user packs add capacity. Anonymous = public browsing, no sign-in required.
- **Capacity add-ons** — additional user packs and page-view packs for high-traffic sites.

Re-verify base rates and user-pack increments at quote time — Microsoft has re-priced Pages capacity tiers multiple times since the Portals→Pages rebrand.

## Sized per site, billed per tenant

Each environment can host multiple sites; each site is metered independently. Dev/test sites don't consume production capacity.

## Built on

- [[Microsoft Dataverse]] — every Pages site is backed by a Dataverse environment. Capacity impacts show up on the [[Microsoft Dataverse]] meter too.
- [[Power Platform Connectors]] — premium connectors inside a Pages site require the site's capacity tier to include them (varies by SKU).

## Where this sits vs alternatives

- **Internal-only portal** → just use [[Power Apps]] with internal licenses; don't buy Pages.
- **External partner/customer portal with Dataverse data** → Pages is the only supported path.
- **Marketing site or pure content** → SharePoint Online or a real CMS is cheaper than Pages.
- **Pre-2022 Power Apps Portals customers** → automatic migration path to Pages; no license re-purchase needed.

## External links

- [Power Pages docs](https://learn.microsoft.com/en-us/power-pages/)
- [Power Pages pricing](https://www.microsoft.com/en-us/power-platform/products/power-pages/pricing)
