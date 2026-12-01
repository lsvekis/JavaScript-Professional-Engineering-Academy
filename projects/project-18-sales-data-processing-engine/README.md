# Project 18: Sales Data Processing Engine

Level 2 (Core JavaScript Development) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-18-sales-data-processing-engine/

Parse a CSV sales export, total revenue by any column, rank the results and measure month-over-month growth.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Parse the export | Turn CSV text into objects and calculate revenue. | browser page |
| 2 | Group and rank | Total revenue by any column and rank it. | browser page |
| 3 | Month over month | Measure how revenue changes each month. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-18-sales-data-processing-engine/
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
  screenshots/         captured from the solution by the browser tests
```

## Troubleshooting

- **Every unit count is text such as '10'.** CSV values are strings: convert units and unitPrice with Number.
- **A blank last line becomes an empty row.** Filter out empty lines after trimming.
- **Months come out in the wrong order.** Sort the month keys; ISO dates sort correctly as text.

## Extension challenges

1. Support quoted values that contain commas.
2. Group by two columns, such as region and product.
3. Export the grouped table as CSV text.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
