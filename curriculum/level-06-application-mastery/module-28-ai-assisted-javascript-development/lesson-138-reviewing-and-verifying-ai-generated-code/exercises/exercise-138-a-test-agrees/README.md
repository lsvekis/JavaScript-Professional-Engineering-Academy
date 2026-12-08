# exercise-138-a: The test that agrees with the bug

Type A (explore and modify) · Lesson 138: Reviewing and verifying AI-generated code

## Objective

See why tests must come from the requirement.

## Instructions

1. Predict, then run.
2. Fix average so an empty list returns 0, and rewrite the test line to check the requirement: print `test passes` when average([]) === 0.
3. Press **Run Tests**.

## Sample input

an empty list

## Expected output

```text
test passes
```

## Hints

1. What does the requirement say for []?
2. Return 0 when list.length is 0.
3. console.log(average([]) === 0 ? "test passes" : "test fails")

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
