# exercise-067-c: A small rendered app

Type C (build independently) · Lesson 67: Rendering interfaces from state

## Objective

Connect events, updates and render.

## Instructions

1. Create `state = { value: 0 }`, an `update(action)` for `inc`, `dec` and `reset`, and a `render()` that sets `#value` and `#note` (`Negative!` when the value is below 0, otherwise empty).
2. Use one delegated listener on `#app`.
3. Click inc, inc, dec, dec, dec, log `#value` and `#note` text, then press **Run Tests**.

## Sample input

+ + - - -

## Expected output

```text
-1 Negative!
```

## Hints

1. const action = event.target.closest("[data-action]")?.dataset.action;
2. if (action === "inc") state.value++;
3. Call render() once at start so the page shows 0.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
