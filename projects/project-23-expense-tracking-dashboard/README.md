# Project 23: Expense Tracking Dashboard

Level 3 (Interactive Web Applications) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-23-expense-tracking-dashboard/

Log expenses with an accessible validated form, then see a dashboard of totals, category bars and budget warnings that updates from state.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Table and dashboard | Render the table and the dashboard from state. | browser page |
| 2 | Accessible form | Validate input and explain every error next to its field. | browser page |
| 3 | Budgets, delete and storage | Warn about budgets, delete expenses and keep them. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-23-expense-tracking-dashboard/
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

- **Errors stay after fixing a field.** Clear every field's message and aria-invalid on each submit, not only the invalid ones.
- **The amount is stored as text.** Convert with Number before storing; the form only gives strings.
- **The largest bar is not 100%.** Divide by the largest total, not by the overall total.

## Extension challenges

1. Filter the table by month.
2. Edit the budgets in the page.
3. Export the expenses as CSV.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
