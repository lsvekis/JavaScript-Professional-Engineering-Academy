# Project 34: Multi-Source Information Dashboard

Level 4 (Advanced JavaScript) · browser+external-api · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-34-multi-source-information-dashboard/

One screen, four services: weather, stock, team and tasks load in parallel with a timeout each, show loading and error states per widget, and report overall health. An outage switch lets you watch one source fail on its own.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Shape the widgets | Turn each source's JSON into a headline and a detail, and show loading cards. | browser page |
| 2 | Parallel loading with timeouts | Load every source at once, each with its own timeout and error. | browser page |
| 3 | Health and outages | Report health and simulate an outage. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-34-multi-source-information-dashboard/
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

- **One failed source blanks the whole dashboard.** Use Promise.allSettled and render each result on its own.
- **The timeout never fires.** Pass { signal: controller.signal } to fetch, and call controller.abort() from setTimeout.
- **A timer keeps running after a fast response.** Clear it in finally so it runs on success and failure.

## Extension challenges

1. Retry a failed source once before showing the error.
2. Refresh automatically every 60 seconds and pause when the tab is hidden.
3. Let the user choose the weather city.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
