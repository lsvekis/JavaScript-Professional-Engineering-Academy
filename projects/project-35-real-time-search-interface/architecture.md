# Real-Time Search Interface: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Search box, status, results listbox, selection. |
| Search | `search.js` | Catalogue, matching, ranking, debounce, service, highlighting. Your work. |
| View and events | `app.js` | Results, debounced input, cancellation, keyboard. Your work. |

## Data flow

```text
Input → debounce 150 ms → abort previous → service(query, signal) 200 ms → renderResults(list, query) · Keys → moveSelection → aria-activedescendant
```

## Testing strategy

- Logic: `tests/search.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
