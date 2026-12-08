# Project 57: E-Commerce Management Platform

Level 6 (Application Development Mastery) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-57-e-commerce-management-platform/

Run a fictional online shop's back office: watch stock and restock low items, price orders with promotions, shipping and tax, move orders through pending → paid → shipped → delivered (or cancelled and refunded) with stock reserved and returned automatically, and read the sales report.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Inventory | Track stock and reserve it all-or-nothing. | browser page |
| 2 | Pricing with promotions | Price orders with promotion strategies, shipping and tax. | browser page |
| 3 | Order lifecycle and reports | Move orders through their states and report sales. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-57-e-commerce-management-platform/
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

- **Totals are off by a cent.** Keep cents as whole numbers and round each discount and the tax once.
- **Stock goes negative.** Check every item before changing any stock.
- **An order skips from pending to shipped.** Every status change must go through transition, which checks FLOW.

## Extension challenges

1. Add a 'buy 2, get 1 free' promotion as a new strategy.
2. Record who changed each order and when.
3. Export the sales report as CSV.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
