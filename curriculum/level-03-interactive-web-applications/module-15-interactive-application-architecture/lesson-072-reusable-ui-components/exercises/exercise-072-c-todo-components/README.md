# exercise-072-c: A to-do list from components

Type C (build independently) · Lesson 72: Reusable UI components

## Objective

Compose components with callbacks.

## Instructions

1. Write `TodoItem`, `TodoList` and a small app as the starter describes.
2. Components get everything through parameters; only the app owns state.
3. Click the second checkbox, log `state.map((t) => t.done).join(",")`, then press **Run Tests**.

## Sample input

click Cook

## Expected output

```text
false,true
```

## Hints

1. checkbox.addEventListener("change", () => onToggle(todo.id));
2. document.querySelector("#app").replaceChildren(TodoList(state, { onToggle }));
3. Query the checkboxes again after each render.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
