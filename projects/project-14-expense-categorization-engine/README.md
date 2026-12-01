# Project 14: Expense Categorization Engine

Level 2 (Core JavaScript Development) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-14-expense-categorization-engine/

Turn raw bank transactions into categories with keyword rules, then total them by category and month and find what is still uncategorised.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Categorise | Tag transactions with keyword rules. | browser page |
| 2 | Totals | Total by category and by month, and rank categories. | browser page |
| 3 | Uncategorised and new rules | Find what is left and add rules safely. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-14-expense-categorization-engine/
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

- **Totals show 105.49999999999999.** Round each total to cents after adding.
- **Adding a rule changes RULES in data.js.** Return [...rules, newRule]; never push onto the original.
- **'Cafe' and 'cafe' both become rules.** Compare keywords in lower case.

## Extension challenges

1. Let a rule match an amount range as well as a keyword.
2. Show a percentage of the total next to each category.
3. Import transactions pasted as CSV text.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
