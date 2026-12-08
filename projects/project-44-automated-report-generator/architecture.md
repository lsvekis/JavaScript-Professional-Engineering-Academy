# Automated Report Generator: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Entry point | `cli.js` | Passes node:fs/promises and process.env. Provided. |
| Logic | `report.js` | filterMonth, totalsBy, money, mdTable, buildReport, runCli. Your work. |
| Test stand-in | `memory-fs.js` | Provided. |
| Browser terminal | `index.html + app.js` | Provided. |

## Data flow

```text
generate --month m → read sales.json → buildReport(sales, { month, title: env.REPORT_TITLE }) → mkdir reports → writeFile reports/m-sales.md
```

## Testing strategy

- Logic: `tests/report.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
