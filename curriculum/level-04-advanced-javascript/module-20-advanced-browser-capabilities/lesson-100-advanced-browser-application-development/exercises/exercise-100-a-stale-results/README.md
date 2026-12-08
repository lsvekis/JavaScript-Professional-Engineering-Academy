# exercise-100-a: Old results overwrite new ones

Type A (explore and modify) · Lesson 100: Advanced browser application development

## Objective

Ignore or cancel stale responses.

## Instructions

1. Predict, then run.
2. Make sure only the latest search updates the page (cancel the previous request with an AbortController, or ignore results that are not the latest). The output must be `lamp: Desk lamp`.
3. Press **Run Tests**.

## Sample input

pen then lamp

## Expected output

```text
lamp: Desk lamp
```

## Hints

1. Keep track of the latest search.
2. An AbortController per search can cancel the previous one.
3. Catch the AbortError so the cancelled search does nothing.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
