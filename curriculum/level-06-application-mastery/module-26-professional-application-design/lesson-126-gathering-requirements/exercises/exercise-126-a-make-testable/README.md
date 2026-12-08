# exercise-126-a: Make it testable

Type A (explore and modify) · Lesson 126: Gathering requirements

## Objective

Rewrite a vague requirement so a check can verify it.

## Instructions

1. Predict, then run.
2. Change the text to say the page loads within 1200 ms and set maxMs to 1200.
3. Press **Run Tests**.

## Sample input

five measurements

## Expected output

```text
R7 met
```

## Hints

1. What number would make "quickly" checkable?
2. All measurements are under 1200 ms.
3. { id: "R7", text: "The report page loads within 1200 ms", maxMs: 1200 }

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
