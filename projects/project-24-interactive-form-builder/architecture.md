# Interactive Form Builder: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Field form, field list, preview and JSON box. |
| State | `builder.js` | Add, move, remove, slug ids, import validation. Your work. |
| View and events | `app.js` | Field list, preview, events, export and import. Your work. |

## Data flow

```text
Builder events → fields = addField / moveField / removeField(fields, …) → renderFields() + renderPreview(); preview submit → missing required; Export → JSON.stringify; Import → parseDefinition
```

## Testing strategy

- Logic: `tests/builder.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
