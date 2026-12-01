# Personal Notes Application: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Search box, note list, editor and buttons. |
| State | `notes.js` | Create, update, delete, sort, search, word count. Your work. |
| View and events | `app.js` | renderList, renderEditor, events, storage. Your work. |

## Data flow

```text
Input/click → notes = createNote / updateNote / deleteNote(…, now) → save → renderList() + renderEditor()
```

## Testing strategy

- Logic: `tests/notes.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
