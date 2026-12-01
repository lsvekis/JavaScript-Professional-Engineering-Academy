# Kanban Task Board: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Add form, three columns, live region. |
| State | `board.js` | Add, find, move, remove, counts, WIP limit. Your work. |
| View and events | `app.js` | Columns, buttons, announcements, storage. Your work. |

## Data flow

```text
Click → moveCard / removeCard / addCard(board, …) → ok? board = result, save, render : announce error
```

## Testing strategy

- Logic: `tests/board.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
