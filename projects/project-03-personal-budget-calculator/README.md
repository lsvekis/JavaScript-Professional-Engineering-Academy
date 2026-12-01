# Project 3: Personal Budget Calculator

Level 1 (JavaScript Foundations) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-03-personal-budget-calculator/

Turn an hourly wage and monthly expenses into a budget: what is left, a status, the 50/30/20 split and how long a savings goal will take.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Income and expenses | Calculate monthly income, total expenses and what remains. | browser page |
| 2 | Status and the 50/30/20 rule | Classify the budget and split income with the 50/30/20 rule. | browser page |
| 3 | Savings goal and validation | Count the months to a goal with a loop and reject impossible amounts. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-03-personal-budget-calculator/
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

- **The page freezes after Calculate.** monthsToGoal loops forever when the monthly saving is 0 or negative. Return -1 before the loop.
- **Totals show 0.30000000000000004.** Round with roundMoney before returning.
- **Everything shows $NaN.** A function returned undefined. Check every function has a return statement.

## Extension challenges

1. Add a second income source (a monthly allowance) to the income.
2. Show what share of income each expense uses.
3. Let the user choose another rule, such as 70/20/10, and test it.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
