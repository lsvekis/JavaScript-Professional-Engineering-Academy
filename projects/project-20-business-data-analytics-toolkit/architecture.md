# Business Data Analytics Toolkit: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Data | `data.js` | Fictional customers and orders. Provided. |
| Logic | `analytics.js` | Totals, join, grouping, rankings, repeat rate, filters and KPIs. Your work. |
| Wiring | `app.js` | Filter form, KPI tiles and report tables. Provided. |

## Data flow

```text
ORDERS + CUSTOMERS → enrichOrders → createFilter(options) → filter → kpis / revenueBy(month) / revenueBy(country) / customerStats / topProducts → render
```

## Testing strategy

- Logic: `tests/analytics.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
