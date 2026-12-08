# exercise-097-a: The worker cannot update the page

Type A (explore and modify) · Lesson 97: Web Workers

## Objective

Keep DOM work on the main thread.

## Instructions

1. Predict, then run.
2. Make the worker send the total back with `postMessage(total)` and let the page update the paragraph.
3. Press **Run Tests**.

## Sample input

[5, 10, 20]

## Expected output

```text
Total: 35
```

## Hints

1. Which thread owns the DOM?
2. Workers only compute and send messages.
3. Replace the document line in the worker with postMessage(total);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
