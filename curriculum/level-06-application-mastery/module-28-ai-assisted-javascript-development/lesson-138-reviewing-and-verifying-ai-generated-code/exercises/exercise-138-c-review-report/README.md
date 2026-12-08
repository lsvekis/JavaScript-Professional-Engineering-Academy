# exercise-138-c: An AI code review report

Type C (build independently) · Lesson 138: Reviewing and verifying AI-generated code

## Objective

Combine requirement tests, a reference comparison and a risk scan into one verdict.

## Instructions

1. Write `verify(options)`.
2. Press **Run Tests**.

## Sample input

a clamp function

## Expected output

```text
{verdict: "revise", notes: ["differs from reference: [15,10,0]"]}
{verdict: "reject", notes: ["risk: innerHTML"]}
```

## Hints

1. Run the tests first, then the reference comparison, then the scan.
2. Compare JSON.stringify of both results.
3. notes.some((n) => n.startsWith("risk:"))

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
