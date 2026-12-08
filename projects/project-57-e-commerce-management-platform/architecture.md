# E-Commerce Management Platform: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Inventory, orders, detail, report. |
| Domain | `shop.js` | Inventory, promotions, pricing, transitions, report. Your work. |
| View | `app.js` | Renders state and forwards events. Your work. |

## Data flow

```text
Pay → transition(order, 'paid', products) → reserveStock (enough?) → new order + products → save → render inventory, orders, report
```

## Testing strategy

- Logic: `tests/shop.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
