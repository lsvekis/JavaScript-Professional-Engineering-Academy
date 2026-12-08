# Customer Relationship Management System: requirements

## Problem

CRMs are where business rules pile up: which pipeline moves are allowed, what a deal is worth before it closes, who has gone quiet. Putting storage behind a repository, the rules in a service and the date behind an injected clock keeps each rule testable and lets the storage change later (localStorage today, an API tomorrow) without touching the rules.

## User stories

- As a salesperson, I want to see my pipeline as columns.
- As a salesperson, I want a list of customers I have not spoken to for two weeks.
- As a manager, I want a realistic forecast, not just the total of every deal.

## Functional requirements

1. Repositories return copies, assign ids (c5, d7, …) and refuse unknown ids.
2. Contacts need a name and a valid, unique email.
3. Deals move only lead → qualified → proposal → won, with lost possible from any open stage and proposal able to go back to qualified; every move is recorded with the date.
4. Forecast: open pipeline, weighted forecast (lead 10%, qualified 30%, proposal 60%) and won value.
5. Follow-ups: open deals with no contact for 14 days or more, oldest first, relative to the chosen 'today'.
6. Search by deal, company or contact; everything is saved.

## Acceptance criteria

- [ ] The forecast shows Open $26,900, Weighted $9,590 and Won $6,000.
- [ ] Follow-ups list Support plan (48 days), Online ordering (26 days) and Booking system (14 days).
- [ ] Booking system can only move to qualified or lost.
- [ ] A contact with the email mira@example.com is refused: 'That email is already a contact.'
