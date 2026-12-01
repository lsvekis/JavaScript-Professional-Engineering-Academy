# Sales Data Processing Engine: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Data | `data.js` | A fictional CSV export as text. Provided. |
| Logic | `sales.js` | CSV parsing, revenue, grouping, ranking and growth. Your work. |
| Wiring | `app.js` | Textarea, group-by control and report tables. Provided. |

## Data flow

```text
CSV text → parseCsv → rows → revenue / uniqueValues / sumBy(key) → ranked; monthlyRevenue → growth → render
```

## Testing strategy

- Logic: `tests/sales.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
