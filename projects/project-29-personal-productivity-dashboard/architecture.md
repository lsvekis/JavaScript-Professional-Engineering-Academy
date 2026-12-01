# Personal Productivity Dashboard: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Settings panel and the widget area. |
| State | `dashboard.js` | Widget data, settings, order, validation. Your work. |
| Components | `app.js` | card() and the widget functions, settings, events, storage. Your work. |

## Data flow

```text
Event → state = { ...state, settings / order / water / tasks: new value } → saveState → renderSettings() + renderDashboard() (each visible widget built by its component function)
```

## Testing strategy

- Logic: `tests/dashboard.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
