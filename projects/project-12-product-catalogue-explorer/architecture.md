# Product Catalogue Explorer: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Data | `data.js` | Fictional products. Provided. |
| Logic | `catalogue.js` | Filters, search, sort, pipeline and statistics. Your work. |
| Wiring | `app.js` | Builds the filter object from the controls and renders the cards. Provided. |

## Data flow

```text
Controls → { category, maxPrice, inStock, query, sort } → applyFilters(PRODUCTS, options) → render cards + priceStats + categoryCounts
```

## Testing strategy

- Logic: `tests/catalogue.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
