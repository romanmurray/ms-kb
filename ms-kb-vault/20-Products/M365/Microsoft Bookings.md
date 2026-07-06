---
type: product
suite: M365
category: productivity
pillars: [Office-365]
deployment-model: [cloud]
in-skus: [M365-Business-Basic]
aliases: [Bookings, Microsoft Bookings, Bookings with me]
part-of:
  - "[[Microsoft 365]]"
related:
  - "[[Exchange Online]]"
  - "[[Microsoft Teams]]"
  - "[[Microsoft Outlook]]"
included-in:
  - "[[Microsoft 365 Business Standard]]"
  - "[[Microsoft 365 Business Premium|Premium]]"
  - "[[Microsoft 365 E3]]"
  - "[[Microsoft 365 E5|E5]]"
  - "[[Microsoft 365 E7|E7]]"
  - "[[Office 365 E3]]"
  - "[[Office 365 E5|E5]]"
tags: [product, m365, scheduling]
url: https://learn.microsoft.com/en-us/microsoft-365/bookings/
---

# Microsoft Bookings

> Online appointment scheduling for organizations and individuals. Customer-facing booking pages, staff calendar coordination, and Teams-meeting auto-creation. Two flavors: organizational **Bookings** (shared calendar, staff, services) and personal **Bookings with me** (individual scheduling page).

## What it is

Bookings is a scheduling layer on top of [[Exchange Online]] calendars. The booking calendar is itself an Exchange resource mailbox; staff calendars are read for availability, and confirmed appointments write back as calendar events. Two product flavors:

- **Bookings (organizational)** — shared booking calendar with multiple staff, services, business hours, and a customer-facing booking page. Used by service-business scenarios (clinics, salons, advisory firms, IT service desks, customer success teams).
- **Bookings with me** — personal scheduling page on outlook.office.com, accessible at `outlook.office.com/bookwithme/...`. Used for individual scheduling (1:1 customer calls, internal meetings). Roughly the Microsoft analog of Calendly. Generally available; tenant-policy-gated.

Both flavors auto-create a [[Microsoft Teams]] meeting link if the appointment is online; in-person appointments capture the address.

## Licensing prerequisites

- Bookings requires the user have an **Exchange Online mailbox**; F1 (no mailbox) is excluded.
- Bookings is **not** included in [[Microsoft 365 Business Basic]] or [[Office 365 E1]] in current Microsoft documentation; bundled into Business Standard and above. Verify against current Service Description if a customer is on a lower tier.
- Tenant admin can disable Bookings or Bookings with me independently via M365 admin center.

## Part of

- ⬆ Suite: [[Microsoft 365]]

## Included in licenses

- 🎫 [[Microsoft 365 Business Standard]] / [[Microsoft 365 Business Premium|Premium]]
- 🎫 [[Microsoft 365 E3]] / [[Microsoft 365 E5|E5]] / [[Microsoft 365 E7|E7]]
- 🎫 [[Office 365 E3]] / [[Office 365 E5|E5]]

## Integrates with

- [[Exchange Online]] — booking calendar IS an Exchange resource mailbox; staff availability comes from staff Exchange calendars
- [[Microsoft Teams]] — Virtual Appointments app surfaces Bookings inside Teams; auto-creates Teams meeting links for online appointments
- [[Microsoft Outlook]] — confirmed appointments appear in staff Outlook calendars; cancellations / reschedules sync
- Microsoft 365 admin center — service config, staff assignment, business hours

## Virtual Appointments in Teams

Bookings is the engine behind the **Virtual Appointments** experience in [[Microsoft Teams]] — a customer-service-oriented surface where a service business (healthcare, financial services, retail) lets customers book + join a Teams meeting from a single SMS link. Premium Virtual Appointments features (SMS notifications, lobby branding, post-appointment surveys) require [[Teams Premium]] add-on.

## Talking points

- Bookings is bundled in Business Standard and above — for SMB customers on Business Basic considering an external scheduler (Calendly, Acuity), an upgrade path to Business Standard ships Bookings as a side effect.
- The Bookings vs Bookings-with-me distinction matters: Bookings is the **shared** scheduling calendar (multi-staff, services), Bookings-with-me is the **individual** scheduling page. Customers asking for "Microsoft's Calendly" want Bookings-with-me.
- Premium Virtual Appointments (SMS, branded lobby, survey) is a [[Teams Premium]] attach lever in healthcare and FSI; basic Virtual Appointments are included.
- F1 frontline workers can't host Bookings appointments (no mailbox); they CAN be guests on staff calendars.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Bookings (this note)** | Organizational shared scheduling calendar | Bookings with me | Multi-staff, multi-service, customer-facing page; backed by an Exchange resource mailbox. |
| **Bookings with me** | Personal individual scheduling page | Bookings (organizational) | Single-user, on outlook.office.com; the Calendly analog. Tenant-policy-gated. |
| **FindTime / Scheduling Poll** | Outlook add-in to find meeting times across attendees | Bookings | FindTime is internal-meeting consensus-building (poll multiple times); Bookings is customer-facing self-service scheduling. |
| **Calendly / Acuity** | Third-party schedulers | Bookings | Bookings' differentiator is bundle economics + Exchange/Teams integration + Virtual Appointments in Teams. Calendly's edge is broader integration ecosystem and longer feature maturity. |

## External links

- [Microsoft Bookings help & learning](https://support.microsoft.com/bookings)
- [Bookings service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/bookings-service-description)
- [Virtual Appointments with Microsoft Teams](https://learn.microsoft.com/en-us/microsoft-365/frontline/virtual-appointments)
