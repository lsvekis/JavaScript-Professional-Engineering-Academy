# Multi-Service Data Dashboard: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Stats, products table, team, service check, request log. |
| Data | `practice-api.js` | API_BASE, PRACTICE_DATA and apiFetch. Provided. |
| Client | `dashboard.js` | HttpError, requestJson, withRetry, createCache, ApiClient, productStats. Your work. |
| View and events | `app.js` | Rendering, buttons, request log. Your work. |

## Data flow

```text
Load → client.getJson(path) → cache? → withRetry(requestJson) → cache.set + log → render · Check → withRetry(flaky, onRetry → list) → result
```

## Testing strategy

- Logic: `tests/dashboard.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
