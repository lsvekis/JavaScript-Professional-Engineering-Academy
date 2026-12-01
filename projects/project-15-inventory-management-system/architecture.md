# Inventory Management System: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Data | `data.js` | Fictional stock. Provided. |
| Logic | `inventory.js` | Find, adjust, value, low stock, reorder list, shipments. Your work. |
| Wiring | `app.js` | Keeps the current snapshot and renders it. Provided. |

## Data flow

```text
Adjust form → adjustStock(items, sku, delta) → ok? new snapshot : error → render; Receive → receiveShipment → render; lowStock → reorderList
```

## Testing strategy

- Logic: `tests/inventory.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
