# Project 54: Interactive Code Review Dashboard

Level 6 (Application Development Mastery) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-54-interactive-code-review-dashboard/

Review a fictional pull request: the dashboard parses a unified diff, runs review rules over the added lines (debug output, loose equality, TODOs, secrets, innerHTML), scores the risk, lets you dismiss findings with a reason and writes the review decision as Markdown ready to paste.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Parse the diff | Turn a unified diff into files and numbered added lines. | browser page |
| 2 | Rules and risk | Run review rules made by a factory and score the risk. | browser page |
| 3 | Dismiss and decide | Record dismissals with reasons and write the review decision. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-54-interactive-code-review-dashboard/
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

- **Line numbers are off by one.** Only '+' and ' ' lines move the new-file line number; '-' lines do not.
- **'===' is flagged as loose equality.** The pattern must refuse a third '=' on either side.
- **Dismissals disappear after a reload.** Save the dismissed object after every change and validate it when loading.

## Extension challenges

1. Add a rule for var declarations.
2. Paste any diff into a textarea and review it.
3. Export the findings as JSON for a CI job.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
