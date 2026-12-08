# Public API Explorer: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Request form, preview, response panel, history. |
| Data | `practice-api.js` | API_BASE and apiFetch (offline copy for downloads). Provided. |
| Logic | `explorer.js` | URLs, status text, sending, body shape, history. Your work. |
| View and events | `app.js` | Preview, response panel, history buttons. Your work. |

## Data flow

```text
Edit → buildUrl(path, query) → preview · Send → sendRequest(url) → { status, headers, body } → renderResponse + addToHistory → renderHistory
```

## Testing strategy

- Logic: `tests/explorer.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
