# exercise-075-c: A complete mini app

Type C (build independently) · Lesson 75: Building maintainable browser applications

## Objective

Assemble config, logic, store, components and persistence.

## Instructions

1. Write `startApp(root, storage)` following the structure in the starter.
2. All rules are pure functions; the view only renders and forwards clicks; state is saved after every change.
3. Start it on `#app` with `localStorage`, click Walk and Water, then log the progress text and the number of saved habits. Press **Run Tests**.

## Sample input

click Walk and Water

## Expected output

```text
2/3 done 3
```

## Hints

1. const toggle = (habits, id) => habits.map((h) => (h.id === id ? { ...h, done: !h.done } : h));
2. button.dataset.id = h.id; later Number(button.dataset.id)
3. root.replaceChildren(ul, p) in render; delegate clicks on root.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
