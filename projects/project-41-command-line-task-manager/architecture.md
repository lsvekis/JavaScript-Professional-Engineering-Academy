# Command-Line Task Manager: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Entry point | `cli.js` | Reads process.argv, passes node:fs/promises, prints the output, sets process.exitCode. Provided. |
| Logic | `tasks.js` | parseOptions, formatTask, applyCommand, runCli. Your work. |
| Test stand-in | `memory-fs.js` | In-memory node:fs/promises for the browser terminal and tests. Provided. |
| Browser terminal | `index.html + app.js` | Runs the same commands on the website. Provided. |

## Data flow

```text
argv → runCli(argv, { fs }) → load tasks.json → applyCommand(tasks, argv) → { tasks, output, code } → save when changed → print output, exit code
```

## Testing strategy

- Logic: `tests/tasks.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
