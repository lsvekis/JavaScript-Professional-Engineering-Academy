# Project 15: Inventory Management System

Level 2 (Core JavaScript Development) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-15-inventory-management-system/

Track stock levels: adjust quantities safely, value the inventory, flag low stock, build a reorder list and receive shipments.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Find and adjust | Change stock without mutating anything. | browser page |
| 2 | Value and reorder | Value the stock and build the reorder list. | browser page |
| 3 | Shipments and validation | Receive several lines at once, all or nothing. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-15-inventory-management-system/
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

- **Undo is impossible because the old snapshot changed too.** adjustStock must copy the item ({ ...i, qty }) instead of setting i.qty.
- **A shipment with a bad SKU half-applies.** Work on a local current variable and only return it if every line succeeds.
- **The stock value has many decimals.** Round to cents.

## Extension challenges

1. Keep a history array of snapshots and add an Undo button.
2. Add a supplier to each item and group the reorder list by supplier.
3. Show the value of each item as a percentage of the total.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
