# Project 17: Subscription Cost Analyzer

Level 2 (Core JavaScript Development) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-17-subscription-cost-analyzer/

Compare subscriptions billed weekly, monthly and yearly on one monthly basis, find the expensive and unused ones and see what cancelling would save.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Monthly costs | Put every subscription on a monthly basis and total them. | browser page |
| 2 | Categories and ranking | Total by category and rank by cost. | browser page |
| 3 | Unused and savings | Find unused subscriptions and price the saving. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-17-subscription-cost-analyzer/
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

- **NewsDaily shows $2.50 a month.** Weekly prices are multiplied by 52 and divided by 12.
- **The yearly total is off by a few cents.** Multiply the rounded monthly total by 12, as the requirements say, and round again.
- **Ticking a box does nothing.** savings needs a Set; check you call cancelled.has(name).

## Extension challenges

1. Add a 'last price increase' date and flag recent increases.
2. Show each subscription's share of the total as a bar.
3. Suggest switching monthly plans to yearly when the yearly price is cheaper.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
