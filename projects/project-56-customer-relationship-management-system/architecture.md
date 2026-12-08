# Customer Relationship Management System: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Board, forecast, follow-ups, contacts, forms. |
| Repositories, service, reports | `crm.js` | createRepository, validateContact, canMove, createCrm, forecast, followUps, searchDeals. Your work. |
| View | `app.js` | Renders and forwards events. Your work. |

## Data flow

```text
Form → validate → repository.add · Move select → crm.moveDeal (canMove? history + lastContact = clock()) → save → render board, forecast, follow-ups
```

## Testing strategy

- Logic: `tests/crm.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
