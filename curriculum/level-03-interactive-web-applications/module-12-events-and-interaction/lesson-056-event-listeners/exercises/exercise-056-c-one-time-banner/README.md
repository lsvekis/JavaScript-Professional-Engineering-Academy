# exercise-056-c: Dismiss once

Type C (build independently) · Lesson 56: Event listeners

## Objective

Run a listener a single time.

## Instructions

1. Make a click on `#close` remove the banner and log `Banner closed`.
2. The listener must only ever run once (use `{ once: true }` or remove it).
3. Click the button twice in your code to show it, then press **Run Tests**.

## Sample input

two clicks

## Expected output

```text
Banner closed
```

## Hints

1. element.remove() takes an element out of the page.
2. addEventListener takes a third argument with options.
3. close.addEventListener("click", handler, { once: true })

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
