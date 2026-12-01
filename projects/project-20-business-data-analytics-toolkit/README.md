# Project 20: Business Data Analytics Toolkit

Level 2 (Core JavaScript Development) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-20-business-data-analytics-toolkit/

The Level 2 capstone: join orders to customers, total revenue by month, country, customer and product, and filter everything by date range and country with closures.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Totals and join | Total each order and join orders to customers. | browser page |
| 2 | Grouping | Total revenue by any grouping function. | browser page |
| 3 | Rankings | Rank customers and products and measure repeat business. | browser page |
| 4 | Filters and KPIs | Filter every report with a closure and summarise it. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-20-business-data-analytics-toolkit/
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

- **The unknown customer crashes the join.** byId.get returns undefined: use c?.name ?? 'Unknown'.
- **The filter ignores the dates.** ISO dates compare correctly as text; check you return the combined condition from the inner function.
- **Revenue shows 825.0000001.** Round totals to cents as you add them.

## Extension challenges

1. Add a 'compare with previous period' figure to each KPI.
2. Group revenue by product within each country.
3. Flag orders whose customer is missing and suggest which customer they may belong to.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
