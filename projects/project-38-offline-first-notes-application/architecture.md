# Offline-First Notes Application: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Form, connection switch, sync status, notes list. |
| State and sync | `notes.js` | Notes, outbox, compaction, sync, restore. Your work (the fake server is provided). |
| View and events | `app.js` | List, status, form, connection, storage. Your work. |

## Data flow

```text
Change → state = addNote/editNote/deleteNote(state…) → save locally → render · Sync / online → sync(state, server) → compactOutbox → server.push → outbox cleared or kept
```

## Testing strategy

- Logic: `tests/notes.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
