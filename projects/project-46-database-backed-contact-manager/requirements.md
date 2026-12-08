# Database-Backed Contact Manager: requirements

## Problem

When storage code, rules and command handling are mixed together, changing the database means rewriting everything. Layering fixes that: the database layer only reads and writes, the repository knows how to find contacts, and the service decides what is allowed. Each layer is passed the one below it, so tests can swap any of them.

## User stories

- As a user, I want to keep contacts in a file I can back up.
- As a user, I want to be stopped from adding the same person twice.
- As a developer, I want to replace the JSON file with a real database without touching the rules.

## Functional requirements

1. A contact has a name (2–60 characters), an email (stored in lower case) and an optional phone of 7–15 digits.
2. contacts.json holds { contacts, nextId }; a missing file is an empty database.
3. The repository lists contacts by name, finds by email, searches name and email, inserts with the next id and removes by id.
4. The service refuses a second contact with the same email (ignoring case).
5. Commands: add "Name" email [phone], list, find <text>, remove <id>, help; failures exit with code 1.

## Acceptance criteria

- [ ] add "Dana Lee" DANA@example.com prints 'Added #3 Dana Lee <dana@example.com>'.
- [ ] Adding ada@example.com again prints 'A contact with that email already exists.'
- [ ] find example prints every contact; find ben prints one.
