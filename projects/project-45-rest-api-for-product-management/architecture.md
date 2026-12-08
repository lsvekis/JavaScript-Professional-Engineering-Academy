# REST API for Product Management: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| HTTP server | `server.js` | node:http adapter around handle(). Provided. |
| API | `api.js` | ROUTES, matchRoute, validateProduct, createStore, handle. Your work. |
| API console | `index.html + app.js` | Sends requests to handle() on the website. Provided. |

## Data flow

```text
request → matchRoute(ROUTES, method, path) → 404 / 405 / route → parse JSON body → validateProduct → store → { status, headers, body }
```

## Testing strategy

- Logic: `tests/api.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
