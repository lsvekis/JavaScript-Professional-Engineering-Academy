# Project 28: Interactive Shopping Cart

Level 3 (Interactive Web Applications) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-28-interactive-shopping-cart/

A shopping cart rendered from state: add products, change quantities, remove lines, apply a discount code with rules, and see shipping and totals update. Saved in localStorage.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Products and cart | Join the cart with the products and draw both, with exact money. | browser page |
| 2 | Add, change and remove | Change the cart through buttons and number inputs. | browser page |
| 3 | Codes, shipping and saving | Apply discount rules, add shipping and save the cart. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-28-interactive-shopping-cart/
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

- **Totals show values like 35.980000000000004.** Keep prices in cents and only divide by 100 in formatMoney.
- **Typing a quantity does nothing.** Listen for change on #cart-body; the inputs are replaced on every render.
- **A code still applies after removing items.** renderTotals checks the code again against the new subtotal.

## Extension challenges

1. Add a BUY2GET1 code for notebooks.
2. Show how much more to spend for free shipping.
3. Keep the accepted code in storage too.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
