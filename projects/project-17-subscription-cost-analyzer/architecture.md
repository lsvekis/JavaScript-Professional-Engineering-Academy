# Subscription Cost Analyzer: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Data | `data.js` | Fictional subscriptions. Provided. |
| Logic | `subs.js` | Monthly costs, totals, ranking, unused list, savings and validation. Your work. |
| Wiring | `app.js` | Table with cancel checkboxes, threshold and add form. Provided. |

## Data flow

```text
SUBSCRIPTIONS → monthlyCost each → totalMonthly / byCategory / mostExpensive; threshold → unused; ticked names (Set) → savings
```

## Testing strategy

- Logic: `tests/subs.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
