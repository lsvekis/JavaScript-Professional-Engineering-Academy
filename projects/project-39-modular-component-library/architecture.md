# Modular Component Library: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Markup with data-component attributes and an event log. |
| Models | `components.js` | Emitter, TabsModel, DisclosureGroup. Your work. |
| Adapters | `app.js` | mountSwitch, mountTabs, mountAccordion. Your work. |

## Data flow

```text
mount(root) → MOUNTERS[data-component](el) → model = new …Model → model.on('change' / 'toggle', render) · Click / key → model.select / toggle → event → render + bus.emit('log')
```

## Testing strategy

- Logic: `tests/components.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
