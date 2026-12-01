# Personal Workspace Application: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Tabs, panels with forms, search, import/export. |
| State and store | `workspace.js` | createStore, tab logic, items, search, export/import. Your work. |
| View and events | `app.js` | Renders from the store and turns events into new states. Your work. |

## Data flow

```text
Event → store.setState(addItem / removeItem / toggleTask / selectTab(state, …)) → subscribers: render() → renderTabs + renderPanels + renderResults + saveState
```

## Testing strategy

- Logic: `tests/workspace.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
