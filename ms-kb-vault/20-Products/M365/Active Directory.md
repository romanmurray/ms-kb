---
type: product
suite: M365
category: identity
status: ga
pillars: [Windows]
deployment-model: [on-prem]
in-skus: [Windows-Server-Datacenter, Windows-Server-Standard]
aliases: [AD, AD DS, ADDS, Active Directory Domain Services, Windows Server Active Directory, on-prem AD]
related:
  - "[[Microsoft Entra ID]]"
  - "[[Microsoft Defender for Identity]]"
  - "[[Hybrid Identity with Entra Connect]]"
  - "[[Windows 11 Enterprise]]"
  - "[[Microsoft Configuration Manager]]"
  - "[[Microsoft Intune]]"
tags: [product, m365, identity, on-prem, windows-server, active-directory]
url: https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ad-ds-getting-started
---

# Active Directory

> **On-premises identity and authentication platform for Windows Server environments** — the Kerberos/NTLM-based directory that still underpins most enterprise IT after 25 years. Delivered as **Active Directory Domain Services (AD DS)**, a server role in Windows Server (no separate license; included with every Windows Server CAL). **Not the same as [[Microsoft Entra ID]]** — AD is on-prem, Entra is cloud, and the April 2023 Azure AD → Entra ID rebrand was specifically meant to end the naming confusion. Most Microsoft customers run **both** (AD on-prem, synced to Entra via [[Hybrid Identity with Entra Connect|Entra Connect]]); "cloud-only, no AD" is aspirational for most medium/large enterprises and takes years of app-modernization work to achieve.

## What it is

Active Directory is a family of identity services that ship as **server roles** in [[Windows Server]]. The name refers broadly to the directory product line; in a current customer conversation it usually means **AD DS** (Domain Services), the core directory + authentication service.

### The AD role family

| Role | What it does | Current relevance |
|---|---|---|
| **AD DS** (Domain Services) | The directory + Kerberos/NTLM authentication backbone. Domain controllers, forests, trusts, Group Policy, computer + user objects. | **Core.** Still deployed almost everywhere. The "AD" in most conversations. |
| **AD CS** (Certificate Services) | Enterprise PKI — issues and manages X.509 certificates for Windows domains. | Still widely deployed; major attack target. Microsoft Cloud PKI is Microsoft's cloud-native alternative path. |
| **AD FS** (Federation Services) | On-prem SAML/WS-Fed identity provider. Federates AD logins to cloud apps. | **Deprecated direction** — Microsoft's guidance is migrate to [[Microsoft Entra ID]] federation. AD FS remains supported but not strategic; 2026 is peak "decommission AD FS" year for most customers. |
| **AD LDS** (Lightweight Directory Services) | Standalone LDAP directory (no Kerberos) for apps needing LDAP without full AD. | Niche. Rarely net-new. |
| **AD RMS** (Rights Management Services) | On-prem document rights management. | **Effectively retired.** [[Microsoft Purview Information Protection]] is the successor; most customers migrated years ago. |

### What AD DS provides

- **Identity store** — user, group, computer, service account, contact, and OU objects stored in the directory database on every domain controller
- **Authentication** — Kerberos (primary) and NTLM (legacy fallback) for Windows logons, network share access, and Kerberos-aware apps
- **Authorization** — security groups + ACLs on resources; group memberships evaluated at login to produce the Kerberos TGT + service tickets
- **Group Policy (GPO)** — policy-based configuration management for domain-joined Windows machines; still the dominant management surface for on-prem Windows even as [[Microsoft Intune]] takes over cloud-joined endpoints
- **DNS integration** — AD-integrated DNS zones are typical; domain controllers often host DNS for the domain
- **Trusts** — cross-forest and cross-domain trust relationships for multi-org access
- **Replication** — multi-master replication across all domain controllers in a domain; DCs converge on the same directory state

### What changed recently

- **Windows Server 2025 (GA 2024)** — notable AD DS additions: **Delegated Managed Service Accounts (dMSA)** for improved service-account protection; **32K pagedown support** in LDAP; schema extensions for modern attributes. dMSA adoption is a real 2026 hygiene project — it replaces manually-managed service accounts with machine-managed ones that rotate automatically.
- **AD FS deprecation pressure** — Microsoft Learn and Entra documentation now consistently steer customers to Entra ID federation rather than AD FS for net-new deployments. Existing AD FS is supported, not actively invested in.
- **Kerberos + NTLM security tightening** — NTLM is being progressively restricted (Windows 11 Enterprise increasingly blocks NTLM by default in 2025/2026 builds); Kerberos has PAC signature requirements that broke older apps in 2022–2023.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Active Directory (AD DS)** (this note) | On-prem directory + Kerberos/NTLM auth; server role on Windows Server domain controllers | [[Microsoft Entra ID]] | **The single most common customer confusion.** AD is **on-prem**, runs on domain controllers, uses **Kerberos/NTLM**, stores objects in an **NTDS.dit** database, applies **Group Policy** to domain-joined machines. Entra ID is **cloud**, runs as a Microsoft-hosted service, uses **OAuth 2.0 / OIDC / SAML**, integrates with M365 and 50,000+ SaaS apps, applies **Conditional Access** (not GPO). The 2023 Azure AD → Entra ID rebrand was specifically meant to end this confusion. Don't say "AAD" or "Azure AD" — those names are deprecated. Don't call on-prem AD "AAD" either — it never was. |
| **[[Microsoft Entra ID]]** | Microsoft's cloud identity platform | AD | See above row. Most enterprise customers run **both** (AD on-prem + Entra in cloud, synced via [[Hybrid Identity with Entra Connect|Entra Connect]]). |
| **Entra Domain Services (Entra DS)** | Managed AD-like directory in Azure — Microsoft-hosted domain controllers customers can join Azure VMs to | AD | A **managed** flavor of AD hosted in Azure, for legacy apps that require Kerberos/LDAP/Group Policy but whose owning team doesn't want to run DCs. Different product, different licensing, different use case. Rarely the right answer for general hybrid identity — [[Hybrid Identity with Entra Connect|Entra Connect]] is the default path. |
| **Active Directory Certificate Services (AD CS)** | Separate AD role for enterprise PKI | AD DS | Often deployed alongside AD DS but a distinct role with its own operational and security considerations. Common attack target (Certified Pre-Owned / ESC1–ESC11 vulnerabilities); see [[Microsoft Defender for Identity]] for the AD CS sensor. |
| **Active Directory Federation Services (AD FS)** | On-prem SAML/WS-Fed IdP | AD DS | Separate role. **Deprecated direction** — Entra ID federation replaces it for net-new deployments. Existing AD FS continues to work but Microsoft is not investing. |
| **Microsoft Cloud PKI** | Cloud-native PKI managed via Intune | AD CS | Microsoft's cloud alternative to AD CS for customers managing endpoints via [[Microsoft Intune]]. Doesn't replace AD CS for servers and legacy app scenarios but covers the modern endpoint + user certificate use case. Ships as part of [[Microsoft Intune Suite]]. |
| **Microsoft Entra ID Protection** | Risk-based Conditional Access signals for Entra | AD | See [[Microsoft Entra ID Protection]]. Cloud-only; no on-prem AD equivalent (MDI fills the on-prem identity-threat role). |
| **Azure AD / AAD** | Old name for Entra ID | AD | **Rebranded April 2023.** Not a current product name. Partner materials and older docs still use it; correct to "Microsoft Entra ID" or "Entra ID" in all new conversations. |

**Rule of thumb:** if it authenticates with Kerberos, reads Group Policy, or joins a "domain," it's **AD**. If it authenticates with OAuth/OIDC/SAML tokens, reads Conditional Access policies, or is "tenant"-scoped, it's **Entra ID**. Most mid-size and enterprise customers still have both.

## Architecture

- **Domain controllers** — Windows Server machines running the AD DS role. Typically 2+ per site for redundancy; large customers run dozens across global sites.
- **Forest / domain / OU hierarchy** — a forest is the top-level security boundary; domains partition the forest; Organizational Units (OUs) organize objects within a domain for delegated admin and Group Policy scoping.
- **FSMO roles** — five single-master operation roles (Schema Master, Domain Naming Master, RID Master, PDC Emulator, Infrastructure Master) held by specific DCs. Most customers only interact with FSMOs during DC replacement.
- **Sites and subnets** — topology metadata that drives replication and client DC selection by IP.
- **Schema** — the directory schema defines object classes and attributes. Extended by Exchange, Skype for Business legacy, SCCM, and other apps; schema extensions are forest-scoped and permanent.
- **NTDS.dit** — the directory database file on each DC, plus SYSVOL (replicated share holding Group Policy files and logon scripts).

## Licensing and prerequisites

- **No separate Active Directory license.** AD DS ships as a free server role in Windows Server. The license model is:
  - [[Windows Server Datacenter]] or [[Windows Server Standard]] license on the DC hardware (per-core, current model)
  - Windows Server **CALs** (Client Access Licenses) for users or devices accessing any domain-joined resource — per-user or per-device, purchased separately
- **Hybrid customers still pay Windows Server + CALs for on-prem AD**, on top of their M365 or Entra subscriptions. AD is not included in any M365 SKU — it lives outside the M365 license envelope.
- **Hardware footprint** — DCs can run on modest hardware for small domains; large forests require dedicated server-class VMs with careful sizing.
- **[[Microsoft Defender for Identity]]** — sensor license is per-monitored-user (not per-DC); required on every DC for behavioral threat detection. Also sensors for AD FS and AD CS where deployed.

## Where it surfaces

- **Active Directory Users and Computers (dsa.msc)** — the classic MMC snap-in; still the primary admin tool for most AD operations
- **Active Directory Administrative Center (ADAC)** — PowerShell-based modern admin UI (Windows Server 2012+); fine-grained password policy, AD Recycle Bin, dynamic access control
- **Group Policy Management Console (GPMC)** — GPO creation, editing, linking, and modeling
- **PowerShell — ActiveDirectory module** — the production admin surface for any scripted AD management
- **DNS Manager** — AD-integrated DNS zones live on DCs
- **[[Microsoft Defender for Identity]]** — MDI's sensor reads AD authentication traffic + events for behavioral threat detection; the primary security-monitoring surface for AD in 2026
- **[[Hybrid Identity with Entra Connect|Entra Connect]] / Entra Cloud Sync** — the sync engine pulls AD users, groups, and device objects into [[Microsoft Entra ID]]; admins typically run both tools during hybrid operations
- **Microsoft Entra Connect Health** — cloud service that monitors on-prem AD DS, AD FS, and Entra Connect health signals

## Recommended companions

- **[[Microsoft Entra ID]]** — the cloud identity counterpart; nearly every enterprise AD deployment syncs to Entra via [[Hybrid Identity with Entra Connect|Entra Connect]]
- **[[Microsoft Defender for Identity]]** — ITDR for AD behavioral threats (Kerberoasting, DCSync, Golden Ticket, Pass-the-Hash); sensor per DC + AD CS + AD FS
- **[[Hybrid Identity with Entra Connect]]** — the sync architecture note that pairs on-prem AD with Entra ID
- **[[Microsoft Entra ID Protection]]** — cloud-side risk signals on synced users; complements MDI's on-prem behavioral detection
- **[[Microsoft Configuration Manager]]** — legacy endpoint management; tightly integrated with AD DS for device discovery and GPO-based deployment, co-managed with [[Microsoft Intune]]
- **[[Microsoft Intune]]** — for cloud-joined or co-managed endpoints; Intune + Entra replaces GPO + AD for modern endpoint scenarios
- Microsoft Cloud PKI (via [[Microsoft Intune Suite]]) — cloud PKI alternative to AD CS for Intune-managed endpoints

## VAR positioning

- **AD is not going away in the 2026 enterprise.** Despite a decade of "cloud-first" rhetoric, the vast majority of Microsoft mid-market and enterprise customers still run on-prem AD DS and will continue to for years. Legacy apps using Kerberos, file-server authentication, Group Policy, and domain-joined Windows endpoints are all AD-bound. **Don't position AD retirement as a near-term project** unless the customer has committed to a multi-year app-modernization program.
- **The #1 customer confusion is "we have Entra ID, do we still need AD?"** For any customer with on-prem Windows servers, domain-joined endpoints, or apps using Kerberos/LDAP: yes. [[Microsoft Entra ID]] is cloud identity for SaaS; AD is on-prem identity for Windows infrastructure. They are complementary, not substitutes. [[Hybrid Identity with Entra Connect|Entra Connect]] bridges the two.
- **AD DS licensing is invisible to customers and frequently under-counted.** Windows Server + CAL economics aren't on the M365 contract — they're separate volume-licensing or Software Assurance items, often bought years ago and not revisited. When sizing a customer's true Microsoft identity spend, include Windows Server + CALs; they're a non-trivial line item for any AD-dependent shop. Customers who "don't have a Microsoft identity bill" usually have one buried in their server VL contract.
- **AD FS decommissioning is a live 2026 services engagement.** Microsoft's guidance consistently steers customers away from AD FS toward Entra ID federation. Most AD FS deployments are 5+ years old, managed by the team that set them up and now rotated off. Typical services engagement: (1) inventory the SAML/WS-Fed apps still authenticating via AD FS; (2) migrate each to Entra ID federation (or upgrade the app to OIDC); (3) decommission AD FS. This is a quarters-long project for most customers; quote services explicitly.
- **AD CS is the hottest security engagement this year.** The "Certified Pre-Owned" research (SpecterOps, 2021 and subsequent) surfaced a class of AD CS misconfigurations (ESC1 through ESC11) that enable trivial privilege escalation to domain admin. Most customer AD CS deployments were installed by someone no longer on the team, running with default settings. **Inventory every CA, apply the PKI-hardening remediations, deploy the [[Microsoft Defender for Identity|MDI]] AD CS sensor.** Real services work; real value.
- **The dMSA migration is Microsoft's endorsed service-account hardening path.** Windows Server 2025 added **Delegated Managed Service Accounts** as the successor to classic gMSAs (Group Managed Service Accounts). Customers with dozens-to-hundreds of manually-managed service accounts (passwords rotated annually if at all, documented in a spreadsheet somewhere) should migrate service accounts to dMSAs. Real hygiene work; real breach-prevention value.
- **"Cloud-only, no AD" is a decision, not a default.** A small but growing cohort of customers (mostly startups + greenfield enterprises) genuinely run no on-prem AD — they use [[Microsoft Entra ID]] for all identity, [[Microsoft Intune]] for endpoints, cloud-native apps exclusively. For these customers AD truly isn't needed. For everyone else — mid-market and enterprise with a Windows-server footprint — cloud-only is an aspirational multi-year migration, not a realistic current state. **Diagnose before prescribing.**
- **Competitive landscape:** AD DS has no real third-party competitor in the Windows enterprise-directory category. Adjacent and complementary products:
  - **OpenLDAP / FreeIPA** — open-source directory alternatives; used mostly in Linux-heavy shops; no meaningful Windows-domain-management capability
  - **JumpCloud** — cloud-native directory / device management platform; competes where the customer has rejected both AD and Entra (rare in the Microsoft-shop customer base)
  - **Okta Workforce Identity** — cloud IDP; competes with [[Microsoft Entra ID]] for the cloud-identity role, not with AD for the on-prem-directory role
  - **Semperis Directory Services Protector** — AD-specific configuration monitoring + recovery; **complementary** to AD, not competitive. Customers with strict AD uptime requirements often buy Semperis alongside the Microsoft stack.
  - **Quest Active Roles** — AD delegated administration + workflow. Niche but sticky in large customers where it's already embedded; competes with native AD tooling for administrative governance, not with AD itself.
- **Positioning vs Microsoft's own cloud alternatives:** For customers asking "can we retire AD by moving to [[Microsoft Entra ID]]?" the honest answer is "eventually, not soon." Entra ID covers cloud + SaaS + modern Windows endpoints well; it does not cover Kerberos-dependent line-of-business apps, file-server authentication, domain-joined on-prem Windows Server infrastructure, or GPO-based configuration management. Most enterprise customers retain AD for those surfaces indefinitely — or until they complete the multi-year work to eliminate every Kerberos-bound workload. Frame the migration as **"reduce AD scope"** rather than **"retire AD."**

## Related

- [[Microsoft Entra ID]] — cloud identity counterpart; paired with AD via [[Hybrid Identity with Entra Connect|Entra Connect]] in most enterprise deployments
- [[Microsoft Defender for Identity]] — ITDR sensor monitoring AD authentication traffic + AD FS + AD CS for behavioral threats
- [[Hybrid Identity with Entra Connect]] — the sync architecture that bridges on-prem AD and Entra ID
- [[Windows 11 Enterprise]] — domain-joined endpoint OS; co-managed with [[Microsoft Intune]] for modern scenarios
- [[Microsoft Configuration Manager]] — legacy endpoint management; AD-integrated; co-managed with Intune
- [[Microsoft Intune]] — cloud endpoint management; replaces GPO for cloud-joined devices

## External links

- [Active Directory Domain Services overview (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ad-ds-getting-started)
- [What's new in AD DS (Windows Server 2025)](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/whats-new-active-directory-domain-services)
- [Hybrid identity deployment options (Microsoft Entra)](https://learn.microsoft.com/en-us/entra/identity/hybrid/)
- [Active Directory Certificate Services overview](https://learn.microsoft.com/en-us/windows-server/identity/ad-cs/active-directory-certificate-services-overview)
