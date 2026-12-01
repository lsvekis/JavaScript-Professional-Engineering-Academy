# Project 12: Product Catalogue Explorer

Level 2 (Core JavaScript Development) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-12-product-catalogue-explorer/

Filter, search, sort and summarise a product catalogue with a pipeline of array methods driven by one filter object.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Filters | Write the three filters. | browser page |
| 2 | Search and sort | Search names and sort a copy. | browser page |
| 3 | Pipeline and statistics | Combine everything in one pipeline and summarise the result. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-12-product-catalogue-explorer/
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

- **A maximum price of 0 shows everything.** Check maxPrice == null, not !maxPrice, because 0 is falsy.
- **The original order changes after sorting.** sort mutates: copy with [...products] first.
- **The average shows many decimals.** Round to cents in priceStats.

## Extension challenges

1. Add a minimum rating filter.
2. Paginate the results six at a time.
3. Remember the chosen filters in the URL query string.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
