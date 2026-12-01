# Contact Management System: requirements

## Problem

A small team keeps its contacts in a spreadsheet and loses track of duplicates and typos. They want a contact list they can search, sort by any column, group by company and add to, with checks that stop a contact without a valid email or with an email that is already used.

## User stories

- As a team member, I want to type 'north' and see everyone at Northwind.
- As a team member, I want to be told when an email is already in the list.
- As a developer, I want functions that never mutate their inputs so the page cannot get out of sync.

## Functional requirements

1. Add a contact with the next id, returning a new array.
2. Find a contact by email (ignoring capitals) and remove one by id.
3. Search name, email and company, ignoring capitals.
4. Sort by name or company without changing the original array.
5. Count contacts per company.
6. Validate name and email, reject duplicate emails, and tidy the input (trim, lower-case email).

## Acceptance criteria

- [ ] Searching 'contoso' shows Ben Liu and Elena Rossi.
- [ ] Adding 'Fay Ito, fay@tailspin.example' shows 6 contacts.
- [ ] Adding a contact with amara@northwind.example shows 'That email is already in your contacts.'
