# Interactive Shopping Cart: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Product list, cart table, totals, code form. |
| State | `cart.js` | Money, lines, quantities, codes, totals. Your work. |
| View and events | `app.js` | Rendering, events, storage. Your work. |

## Data flow

```text
Click/change → cart = addToCart / setQty / removeFromCart(cart, …) → save → renderCart() + renderTotals()
```

## Testing strategy

- Logic: `tests/cart.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
