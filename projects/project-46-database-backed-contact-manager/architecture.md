# Database-Backed Contact Manager: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Entry point | `cli.js` | Passes node:fs/promises. Provided. |
| Validation | `contacts.js` | validateContact. Your work. |
| Database | `contacts.js` | createJsonDb(fs, file): read, write, update. Your work. |
| Repository | `contacts.js` | createContactRepo(db): queries. Your work. |
| Service | `contacts.js` | createContactService(repo): rules. Your work. |
| Browser terminal | `index.html + app.js` | Provided. |

## Data flow

```text
add → service.add(input) → validateContact → repo.findByEmail → repo.insert → db.update(read → change → write contacts.json)
```

## Testing strategy

- Logic: `tests/contacts.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
