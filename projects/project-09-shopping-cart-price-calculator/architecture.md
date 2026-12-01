# Shopping Cart Price Calculator: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Data | `products.js` | Product records (editable). |
| Logic | `cart.js` | Pure functions: addItem, removeItem, setQuantity, lineItems, totals. No DOM access, so it runs in Node tests. |
| State | `app.js` | One state object, changed only by update(action) through reducer(). |
| Presentation | `app.js` | render(state) rebuilds the cart table and summary with textContent. |
| Persistence | `app.js` | saveState / loadState with JSON in localStorage (validated on load). |

## Data flow

```text
User event → update(action) → reducer(state, action) → new state → saveState → render(state)
```

## Testing strategy

- Logic: `tests/cart.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
