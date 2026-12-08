# Tested Shopping Cart Service: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Entry point | `cli.js` | Passes node:fs/promises. Provided. |
| Pricing | `cart.js` | formatCents, priceCode, totals. Your work. |
| Cart service | `cart.js` | createCart({ catalog }) with injected dependencies. Your work. |
| Browser terminal | `index.html + app.js` | Provided. |

## Data flow

```text
add → cart.add(id, qty) → catalog.get(id) → checks → items · checkout → totals(items, { code, today }) → priceCode → shipping → tax → receipt
```

## Testing strategy

- Logic: `tests/cart.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
