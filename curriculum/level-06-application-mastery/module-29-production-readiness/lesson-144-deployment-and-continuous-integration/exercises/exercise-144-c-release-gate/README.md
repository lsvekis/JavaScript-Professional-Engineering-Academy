# exercise-144-c: A release gate

Type C (build independently) · Lesson 144: Deployment and continuous integration

## Objective

Decide whether a build may be promoted to production from pipeline results.

## Instructions

1. Write `gate(build)`.
2. Press **Run Tests**.

## Sample input

two builds

## Expected output

```text
{allowed: true, reasons: []}
{allowed: false, reasons: ["tests is fail", "coverage 72% below 80%", "no approval", "release freeze is active"]}
```

## Hints

1. Push reasons into an array in rule order.
2. Object.entries(build.checks) for the checks.
3. allowed: reasons.length === 0.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
