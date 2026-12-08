# CSV and JSON Data Converter: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Entry point | `cli.js` | Passes node:fs/promises. Provided. |
| Logic | `convert.js` | parseCsv, toCsv, inferValue, typeRecords, columnTypes, runCli. Your work. |
| Test stand-in | `memory-fs.js` | Provided. |
| Browser terminal | `index.html + app.js` | Provided. |

## Data flow

```text
convert a.csv b.json → readFile → parseCsv → typeRecords → JSON.stringify → writeFile · convert a.json b.csv → JSON.parse → toCsv → writeFile
```

## Testing strategy

- Logic: `tests/convert.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
