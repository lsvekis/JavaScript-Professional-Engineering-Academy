# Recipe and Ingredient Organizer: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Data | `data.js` | Fictional recipes with nested ingredient lists. Provided. |
| Logic | `recipes.js` | Ingredient sets, searches, pantry checks, scaling and the shopping list. Your work. |
| Wiring | `app.js` | Pantry checkboxes, recipe cards and the shopping list. Provided. |

## Data flow

```text
Pantry checkboxes → pantry array → makeable / missingFor per recipe → cards; selected recipes → shoppingList; servings → scaleRecipe
```

## Testing strategy

- Logic: `tests/recipes.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
