# Project 43: CSV and JSON Data Converter

Level 5 (Professional JavaScript Engineering) · node · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-43-csv-and-json-data-converter/

A Node.js converter between CSV and JSON that handles the hard parts of CSV: quoted fields, commas and line breaks inside quotes, doubled quotes, Windows line endings, numbers and booleans, and rows with the wrong number of values.

> Runs in Node.js 18 or later: `node cli.js convert people.csv people.json --pretty`.

## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | A real CSV parser | Parse and write CSV correctly, including quoted fields. | browser page |
| 2 | Type inference | Turn strings into numbers, booleans and null without damaging codes such as 007. | browser page |
| 3 | The command line | Convert files in both directions with clear errors. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-43-csv-and-json-data-converter/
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

- **Names with commas split into two columns.** Do not use text.split(','); track whether you are inside quotes.
- **Zip codes lose their leading zero.** Only treat plain decimals without leading zeros as numbers.
- **Excel files show one long line.** Some tools expect \r\n; parseCsv already reads both.

## Extension challenges

1. Add --delimiter ';' for European CSV files.
2. Stream large files line by line with node:readline.
3. Add --select name,age to keep only some columns.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
