# Project 1: Interactive Tip Calculator

Level 1 (JavaScript Foundations) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-01-interactive-tip-calculator/

A tip calculator that splits a bill fairly: you write and test the logic, the page is provided.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Calculate the tip | Write calculateTip so the app can show the tip for a bill. | browser page |
| 2 | Total and split | Add the total and each person's share, rounding the share up to the next cent. | browser page |
| 3 | Validate and finish | Reject impossible input with clear messages, then test the whole app. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-01-interactive-tip-calculator/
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

- **The result shows $NaN.** A function returned undefined or a value is text. Check every function has a return statement; run the logic tests to see which one.
- **Per person is one cent too high for some totals.** total * 100 can be slightly above a whole number (floating point). Round it with Math.round before Math.ceil.
- **Calculate shows nothing and no error.** Open the console panel: an error in tip.js stops app.js too. Fix the first error reported.

## Extension challenges

1. Add tip buttons for 10%, 15% and 20% that fill the tip field.
2. Show how much each person tips as well as what they pay in total.
3. Round each share to the nearest 5 cents for cash, and add tests for the new rounding rule.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
