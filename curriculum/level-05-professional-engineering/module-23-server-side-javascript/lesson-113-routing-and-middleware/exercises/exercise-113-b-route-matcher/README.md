# exercise-113-b: A route matcher

Type B (complete the implementation) · Lesson 113: Routing and middleware

## Objective

Match paths against patterns with :params and a * wildcard.

## Instructions

1. Write `matchRoute(pattern, path)`.
2. Escape nothing fancy: patterns only use letters, /, :name and a final *.
3. Press **Run Tests**.

## Sample input

three patterns

## Expected output

```text
{"id":"42"}
{"*":"docs/2026/report.pdf"}
null
```

## Hints

1. Build a RegExp: replace :name with ([^/]+) and a final * with (.*).
2. Remove a trailing slash from the path unless it is just "/".
3. Anchor with ^ and $.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
