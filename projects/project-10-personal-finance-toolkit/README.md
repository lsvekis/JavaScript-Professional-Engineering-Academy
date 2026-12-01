# Project 10: Personal Finance Toolkit

Level 1 (JavaScript Foundations) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-10-personal-finance-toolkit/

The Level 1 capstone: savings growth with compound interest, loan payments, debt payoff time and a payment schedule, built in four tested stages.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Interest | Calculate simple interest and a compound balance with a loop. | browser page |
| 2 | Loan payment | Calculate a monthly payment and the total interest. | browser page |
| 3 | Payoff and goals | Count months with loops that are guaranteed to stop. | browser page |
| 4 | Validate and schedule | Validate every field and print a payment schedule. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-10-personal-finance-toolkit/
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

- **The page freezes on How long?** monthsToPayOff loops forever when the payment does not cover the interest. Check before the loop and keep the 1200-month limit.
- **The balance is off by a cent.** Round once at the end in compoundBalance, but round each schedule line's values before using them.
- **monthlyPayment is NaN for 0%.** With r = 0 the formula divides by 0; return principal ÷ months instead.

## Extension challenges

1. Add an extra one-off payment to the payoff calculator.
2. Compare paying $150 and $200 a month side by side.
3. Show the full schedule in a table instead of three text lines.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
