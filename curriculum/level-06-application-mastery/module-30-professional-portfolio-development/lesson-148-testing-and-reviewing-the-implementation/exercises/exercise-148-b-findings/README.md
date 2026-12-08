# exercise-148-b: Track review findings

Type B (complete the implementation) · Lesson 148: Testing and reviewing the implementation

## Objective

Sort and summarise review findings by severity.

## Instructions

1. Write `summarise(findings)`.
2. Press **Run Tests**.

## Sample input

five findings

## Expected output

```text
1 high, 1 medium, 1 low open
F2 [high] API key in client bundle
F4 [medium] no loading state on save
F3 [low] inconsistent button labels
fix high findings first
```

## Hints

1. const rank = { high: 0, medium: 1, low: 2 }.
2. Filter open findings first.
3. Count with filter per severity.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
