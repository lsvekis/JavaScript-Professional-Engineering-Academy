# Contact Management System: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Data | `data.js` | Fictional contacts. Provided. |
| Logic | `contacts.js` | Add, find, remove, search, sort, group, validate. Your work. |
| Wiring | `app.js` | Keeps the current list, renders it and handles the form. Provided. |

## Data flow

```text
Form → normalizeContact → validateContact(list) → errors? show : addContact → searchContacts → sortContacts → render; counts → companyCounts
```

## Testing strategy

- Logic: `tests/contacts.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
