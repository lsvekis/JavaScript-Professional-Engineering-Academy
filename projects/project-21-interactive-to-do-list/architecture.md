# Interactive To-Do List: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Form, filter buttons, list and count. |
| State | `todos.js` | Pure functions: add, toggle, remove, filter, count. Your work. |
| View and events | `app.js` | render(), event listeners, save and load. Your work. |

## Data flow

```text
Event → state = addTodo / toggleTodo / removeTodo(state, …) → saveTodos(state) → render() from state and the current filter
```

## Testing strategy

- Logic: `tests/todos.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
