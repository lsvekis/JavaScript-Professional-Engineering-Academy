# Workflow Automation Designer: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Rule list, builder form, ticket table, log, import/export box. |
| Engine | `workflow.js` | Strategies, matching, validation, the runner, import/export. Your work. |
| View | `app.js` | Renders rules and results and forwards events. Your work. |

## Data flow

```text
Run → runWorkflow(rules, TICKETS) → for each ticket, for each rule: matches? → applyActions → log · stop? → next ticket → renderTable + summary + log
```

## Testing strategy

- Logic: `tests/workflow.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
