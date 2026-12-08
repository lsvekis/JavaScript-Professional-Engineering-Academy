# Professional REST API and Client Application: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| HTTP server | `server.js` | Serves /api/* with handle() and the client files. Provided. |
| API | `api.js` | compose, authenticate, requireRole, validateProject, createProjectStore, createApp. Your work. |
| Client | `index.html + app.js` | Sign-in menu, list, filter, create form, delete buttons, log. Your work (the transport is provided). |

## Data flow

```text
client → api(method, path, body) → handle(req) → errorBoundary → logger → parseBody → router → [authenticate → requireRole] → route → { status, body } → client shows list, field errors or alert
```

## Testing strategy

- Logic: `tests/api.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
