# Project 49: Web Performance Diagnostics Toolkit

Level 5 (Professional JavaScript Engineering) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-49-web-performance-diagnostics-toolkit/

A diagnostics page for a fictional website's load: it summarizes request timings (median and 95th percentile), lists concrete fixes for heavy or blocking resources, checks a performance budget and benchmarks two ways of building a string on your own machine.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Timing statistics | Summarize request times with the median and the 95th percentile. | browser page |
| 2 | Audit and budget | Turn the resource list into advice and check it against a budget. | browser page |
| 3 | Measure code | Benchmark two implementations with an injected clock. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-49-web-performance-diagnostics-toolkit/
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

- **The p95 equals the maximum.** With 8 samples the nearest-rank 95th percentile is the 8th value; that is correct for small lists.
- **Benchmark numbers jump around.** Compare medians over many runs, and run the benchmark a few times.
- **The budget says NaN.** Read the inputs with Number() and keep them whole numbers.

## Extension challenges

1. Read real timings from performance.getEntriesByType('resource') on your own page.
2. Add a Largest Contentful Paint check with PerformanceObserver.
3. Export the audit as Markdown for a pull request.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
