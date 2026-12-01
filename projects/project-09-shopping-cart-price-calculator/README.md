# Project 9: Shopping Cart Price Calculator

Level 1 (JavaScript Foundations) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-09-shopping-cart-price-calculator/

A shopping cart that grows with you: from three variables in Stage 1 to a validated, persistent, tested browser application in Stage 10.

> This is the academy's recurring example. Stages 1–2 fit Level 1; Stages 3–4 return in Level 2 (arrays and objects), Stages 5–9 in Level 3 (DOM, events, state, persistence) and Stage 10 in Level 5 (testing). Each stage links to the lessons it uses.

## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Variables and calculations | Calculate the subtotal, discount, tax and total for a fixed cart using variables and arithmetic. | console |
| 2 | Functions | Move each calculation into a named function so it can be reused and tested. | console |
| 3 | Arrays and objects | Represent products and cart lines as objects in arrays, so the cart can hold any products. | console |
| 4 | Array transformations | Rewrite the cart logic as pure functions with map, filter, find and reduce. | console |
| 5 | DOM rendering | Show the products and the cart on a web page, built from data with createElement and textContent. | browser page |
| 6 | Event handling | Let the user add, remove and change quantities with buttons and inputs. | browser page |
| 7 | Application state | Keep everything the page shows in one state object and change it only through actions. | browser page |
| 8 | Input validation | Reject invalid quantities and unknown discount codes with clear, accessible messages. | browser page |
| 9 | Browser persistence | Save the cart so it is still there after a reload, and survive corrupted data. | browser page |
| 10 | Automated testing | Protect the finished cart with unit tests for the logic and acceptance tests for the interface. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-09-shopping-cart-price-calculator/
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

- **The total shows NaN.** A quantity or price is not a number. Log the values; quantities from inputs are strings until you convert them with Number().
- **Clicking Add does nothing.** Check that the listener is on #product-list and that the button has data-add. Log event.target to see what was clicked.
- **The cart does not survive a reload on the website.** Use the Reload Preview button: it keeps the sandbox's storage. Running again with Run App also keeps it; Clear Storage empties it.
- **Opening index.html from disk shows a blank cart.** Keep products.js, cart.js and app.js next to index.html: the page loads them with <script> tags in that order.

## Extension challenges

1. Add a second discount code, BULK20, that only applies when the subtotal is at least $100. Write the boundary tests first.
2. Show a per-line discount when a product has 5 or more items, and keep the totals tests passing.
3. Add an 'Undo last change' button by keeping a history of previous state objects.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
