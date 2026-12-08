# Project 44: Automated Report Generator

Level 5 (Professional JavaScript Engineering) · node · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-44-automated-report-generator/

A Node.js report generator: point it at sales.json and a month and it writes reports/2026-03-sales.md with totals, a comparison with the previous month and Markdown tables by region and product. The title comes from an environment variable.

> Runs in Node.js 18 or later: `node cli.js generate --month 2026-03`. Set REPORT_TITLE to change the title.

## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Filter and total | Pick a month's sales and total them by any field. | browser page |
| 2 | Build the Markdown report | Format money, build tables and write the report text. | browser page |
| 3 | Generate files with configuration | Write reports/<month>-sales.md with the title from the environment. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-44-automated-report-generator/
  README.md            this file
  requirements.md      problem, user stories, requirements, acceptance criteria
  architecture.md      layers, files and data flow
  prompts.md           AI development prompts
  project.json         canonical metadata (the website is built from it)
  starter/             where you begin
  checkpoints/         stage-NN-*/starter, complete, tests.json
  solution/            the finished application
  tests/               Node.js unit tests (node --test)
  sample-data/         fictional data used by the project
```

## Troubleshooting

- **Totals show 380.94000000000005.** Round money to cents after adding (round2).
- **The report says 'NaN%'.** The previous month had no sales; report that instead of dividing by zero.
- **REPORT_TITLE is ignored.** cli.js passes process.env as env; read env.REPORT_TITLE in runCli.

## Extension challenges

1. Add --format html that wraps the report in a simple page.
2. Generate every month at once with generate --all.
3. Add a chart of daily revenue as a Markdown bar of █ characters.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
