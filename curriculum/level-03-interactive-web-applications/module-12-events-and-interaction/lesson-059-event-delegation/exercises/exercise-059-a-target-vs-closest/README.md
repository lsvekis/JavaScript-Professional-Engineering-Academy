# exercise-059-a: Clicks on the badge

Type A (explore and modify) · Lesson 59: Event delegation

## Objective

Find the row with closest.

## Instructions

1. Predict, then run.
2. Make the handler find the li that contains the click.
3. Press **Run Tests**.

## Sample input

click the second badge

## Expected output

```text
Opened: a2
```

## Hints

1. The clicked element may be inside the li.
2. closest("li") walks up to the li.
3. opened = event.target.closest("li").dataset.id;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
