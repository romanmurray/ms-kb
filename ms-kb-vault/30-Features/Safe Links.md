---
type: feature
category: email-security
in-skus: [Defender-O365-Plan-1]
aliases: [Safe Links policy, ATP Safe Links]
provided-by:
  - "[[Microsoft Defender for Office 365]]"
included-in:
  - "[[Microsoft Defender for Office 365 Plan 1]]"
  - "[[Microsoft Defender for Office 365 Plan 2]]"
  - "[[Microsoft 365 Business Premium]]"
  - "[[Microsoft 365 E5]]"
  - "[[Microsoft 365 E7]]"
  - "[[Office 365 E5]]"
  - "[[Microsoft Defender Suite]]"
  - "[[Microsoft 365 E3]]"
  - "[[Office 365 E3]]"
  - "[[Office 365 E1]]"
  - "[[Microsoft 365 Business Basic]]"
  - "[[Microsoft 365 Business Standard]]"
related-features:
  - "[[Safe Attachments]]"
  - "[[Anti-phishing]]"
  - "[[Exchange Online Protection]]"
  - "[[Real-time detections]]"
  - "[[Threat Explorer]]"
tags: [feature, defender, email]
url: https://learn.microsoft.com/en-us/defender-office-365/safe-links-about
---

# Safe Links

> Time-of-click URL rewriting and scanning for email and Microsoft Teams chat / channel messages, plus an Office-apps protection mode that scans links inside Word / Excel / PowerPoint / OneNote / Visio. MDO P1+ feature; the URL Checks subset arriving for entry-tier SKUs in July 2026 is a Safe-Links-lite, not full Safe Links. Customers regularly miss the Office-apps-specific toggle, the (deliberate) absence of SharePoint / OneDrive internal-link wrapping, and the system-failure fallback behavior.

## Provided by

- [[Microsoft Defender for Office 365]] — MDO P1 entry point; bundled in MDO P2 and the E5 / Defender Suite tiers.

## Related features

- [[Safe Attachments]] — paired sandbox-detonation protection; the other Plan 1 prevention pillar.
- [[Anti-phishing]] — MDO's user / domain impersonation + mailbox intelligence layer.
- [[Exchange Online Protection]] — baseline anti-spam / anti-spoof on every mailbox; Safe Links is the URL-rewrite upgrade above EOP.
- [[Real-time detections]] / [[Threat Explorer]] — investigation surfaces showing Safe Links verdicts post-delivery.

## What it covers

Safe Links has **three distinct policy areas**, each enabled separately:

- **Safe Links for email** — URLs in inbound (and per-policy outbound) Exchange email are rewritten to a `safelinks.protection.outlook.com` redirector. At click time, the redirector scans the destination and either passes through, warns the user, or blocks. **Per-policy scoped to recipient users / groups / domains.**
- **Safe Links for Teams** — URLs in [[Microsoft Teams]] chat, channel posts, and meeting chat are scanned at click time (links are not rewritten in the Teams UI; scanning happens in-flight when the user clicks). Per-tenant global toggle. **Off by default in Built-in protection** before tenant-policy customization — customers must opt in.
- **Safe Links for Office 365 apps** — URLs in [[Word]] / [[Excel]] / [[PowerPoint]] / [[OneNote]] / Visio (Windows / Mac / mobile / web) are scanned at click time. Per-tenant global toggle. **Off by default in Built-in protection.**

Each area is a **separate policy decision**. Customers who enable email-only often don't realize Teams and Office-apps coverage are gated behind separate admin actions.

## URL-rewriting limitations

Safe Links rewrites links in plaintext / HTML email bodies and Teams text, but several content classes are **not covered** — important to surface in any quote so customer security teams understand the gap:

- **Rich Text Format (RTF) email** — not rewritten. Internal Outlook RTF traffic between staff using legacy formats bypasses Safe Links rewriting.
- **S/MIME signed or encrypted email** — not rewritten. Signing breaks the rewrite invariant; encrypted bodies are unreadable to the gateway. Customers using S/MIME for compliance need to understand Safe Links does not protect those messages.
- **Internal SharePoint / OneDrive shared links** — generally not rewritten when shared inside the tenant. Microsoft's design assumes those URLs point to first-party Microsoft services; rewriting would break SSO / native-app behavior. **External recipients receiving SharePoint share links from inside the tenant get the full Safe Links treatment via inbound email scanning.**
- **Email distribution-list expansion** — Safe Links applies to envelope recipients; sub-list expansion behavior depends on EOP / transport-rule configuration. Verify per-tenant.

## System-failure fallback (`AllowClickThrough` / fail-open vs fail-closed)

When the Safe Links service can't reach the destination scanner (transient backend issue, blocklist refresh in progress, etc.), policy controls the user experience:

- **Default (recommended)** — block click-through with a warning page advising the user to wait + retry. This is **fail-closed for the user-experience layer** even when the backend is degraded.
- **`AllowClickThroughOverride` policy** — admin-configurable; when enabled, users see the warning page but can override and proceed. Convenience for power users; reduces protection. **Most regulated customers leave this off.**

In a backend outage, **safelinks.protection.outlook.com URLs do not resolve** — clicked links produce browser errors. Microsoft's redundancy keeps the service ~99.99%; transient ~minutes-scale outages occasionally surface as user-reported "broken links."

## July 2026 packaging shift

Since **July 1, 2026** (tenant rollout completing by August 1, 2026 with 30-day Message Center notices), [[Microsoft 365 E3]] and [[Office 365 E3]] include MDO P1 at no additional cost — full Safe Links is now a standard E3 feature. [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard]] / [[Office 365 E1]] gained a **URL Checks** subset (a Safe-Links-lite capability) — narrower than full Safe Links (no per-policy scoping, no Office-apps coverage, no Teams toggle), but covers the headline phishing-link click-time scanning case for entry-tier SKUs. The standalone MDO P1 attach motion has narrowed to Exchange-standalone tenants and customers who need the full Safe Links capability stack beyond URL Checks.

## Included in licenses

- 🎫 [[Microsoft Defender for Office 365 Plan 1]] / [[Microsoft Defender for Office 365 Plan 2]]
- 🎫 [[Microsoft 365 Business Premium]] (MDO P1 bundled)
- 🎫 [[Microsoft 365 E3]] / [[Office 365 E3]] (MDO P1 bundled since July 2026)
- 🎫 [[Microsoft 365 E5]] / [[Microsoft 365 E7]] (MDO P2 bundled)
- 🎫 [[Office 365 E5]] (MDO P2 bundled)
- 🎫 [[Microsoft Defender Suite]] (MDO P2 bundled)
- 🎫 URL Checks subset only: [[Office 365 E1]] / [[Microsoft 365 Business Basic]] / [[Microsoft 365 Business Standard]] (since July 2026)

## Talking points

- **The Teams + Office-apps toggles are off by default.** Built-in protection covers email; Teams and Office-apps protection require per-tenant global enables. **Most under-tuned MDO deployments have one or both off.** Free to flip on for licensed tenants; high-value services hook.
- **Safe Links does not rewrite SharePoint / OneDrive internal-shared links.** Customers seeing first-party Microsoft URLs in inbound email may assume those bypass Safe Links — they don't (inbound scanning still applies). The "no rewrite" is for outbound + internal-tenant share-link traffic, where Microsoft assumes trust.
- **URL Checks (July 2026) is not Safe Links.** Customers reading the July 2026 packaging announcement may assume URL Checks for E1 / Business Basic / Business Standard ≈ Safe Links. **It's narrower** — no Office-apps coverage, no Teams toggle, no per-policy scoping. Position MDO P1 attach for entry-tier customers needing full Safe Links capability.
- **S/MIME and RTF gaps are real.** Customers in regulated industries using S/MIME for sender authentication still need Safe Links + Anti-phishing as layered defense; URL rewriting alone doesn't cover S/MIME-protected messages. Compliance teams should know the gap exists.
- **AllowClickThroughOverride is the warning-bypass policy** — leave it off for most customers; reserve enable for heavily-trained user groups with high false-positive volume. Most regulated customers default to fail-closed.

## External links

- [Safe Links in Microsoft Defender for Office 365 (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/safe-links-about)
- [Set up Safe Links policies (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/safe-links-policies-configure)
- [Safe Links for Teams (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/safe-links-about#safe-links-settings-for-microsoft-teams)
- [Preset security policies (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/preset-security-policies)
