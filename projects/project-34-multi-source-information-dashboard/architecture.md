# Multi-Source Information Dashboard: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Toolbar, health line, widget grid. |
| Data | `practice-api.js` | API_BASE and apiFetch. Provided. |
| Sources | `sources.js` | SOURCES, toWidget, fetchJson with timeout, loadAll, health. Your work. |
| View and events | `app.js` | Skeleton, widgets, health, refresh. Your work. |

## Data flow

```text
Refresh → renderSkeleton() → loadAll(withOutage(SOURCES, choice)) → allSettled(fetchJson + toWidget) → renderWidgets + renderHealth
```

## Testing strategy

- Logic: `tests/sources.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
