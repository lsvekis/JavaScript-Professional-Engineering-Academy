# Project 47: Tested Shopping Cart Service

Level 5 (Professional JavaScript Engineering) · node · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-47-tested-shopping-cart-service/

A cart service built test-first: prices in whole cents, discount codes with minimums and expiry dates, tax, stock checks against a catalog that tests replace with a fake, and a clock that tests control. The command line keeps the cart in cart.json.

> Runs in Node.js 18 or later: `node cli.js add 1 2` then `node cli.js checkout --code SAVE10`.

## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Pricing rules, test first | Write the money and discount rules with the tests leading. | browser page |
| 2 | A cart with an injected catalog | Add products through a catalog that tests can replace. | browser page |
| 3 | Totals and checkout | Compute tax, shipping and totals and run the whole flow from the command line. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-47-tested-shopping-cart-service/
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

- **Totals are off by a cent.** Keep cents as integers and round only when you take a percentage.
- **An expired code still works in tests.** Pass today in; never call new Date() inside priceCode.
- **The fake catalog is never used.** The cart must call the catalog it was given, not PRODUCTS directly.

## Extension challenges

1. Add a code that gives 20% off one product only.
2. Write a regression test for a bug you introduce on purpose.
3. Reserve stock while the item is in the cart.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
