# exercise-100-c: A complete product search

Type C (build independently) · Lesson 100: Advanced browser application development

## Objective

Combine debouncing, cancellation, states and accessibility.

## Instructions

1. Write the handler, `render` helpers and the `requests` counter above the demo.
2. Use `encodeURIComponent` for the term.
3. Press **Run Tests**.

## Sample input

p, pe, pen, zzz

## Expected output

```text
Type at least 2 letters
1 result(s) | Gel pens - $3.25
No products match zzz
requests: 3
```

## Hints

1. let requests = 0, controller, timer; at the top.
2. The demo types "pe" and waits, so "pe" is one request; then "pen" is another; "zzz" is the third.
3. results.replaceChildren(...items) clears and fills the list in one step.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
