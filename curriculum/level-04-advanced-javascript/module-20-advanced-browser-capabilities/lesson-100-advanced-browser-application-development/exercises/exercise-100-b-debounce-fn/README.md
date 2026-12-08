# exercise-100-b: Write debounce

Type B (complete the implementation) · Lesson 100: Advanced browser application development

## Objective

Implement a reusable debounce helper.

## Instructions

1. Write `debounce(fn, ms)` with a timer variable inside it (a closure).
2. Clear the previous timer on each call.
3. Press **Run Tests**.

## Sample input

four calls

## Expected output

```text
["abc", "abcd"]
```

## Hints

1. function debounce(fn, ms) { let timer; return (...args) => { ... }; }
2. clearTimeout(timer);
3. timer = setTimeout(() => fn(...args), ms);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
