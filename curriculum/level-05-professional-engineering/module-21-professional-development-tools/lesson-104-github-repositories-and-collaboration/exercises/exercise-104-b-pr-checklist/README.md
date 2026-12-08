# exercise-104-b: A pull request checklist

Type B (complete the implementation) · Lesson 104: GitHub repositories and collaboration

## Objective

Automate a pull request review checklist.

## Instructions

1. Write `reviewPR(pr)`.
2. Report problems in the order listed.
3. Press **Run Tests**.

## Sample input

two pull requests

## Expected output

```text
fix: round cart totals -> ready to merge
Update stuff -> title must start with feat:, fix:, docs: or test:; description is empty; too large: 470 lines; checks failing; needs an approval
```

## Hints

1. /^(feat|fix|docs|test):/.test(pr.title)
2. const size = pr.additions + pr.deletions;
3. pr.checks.some((c) => c !== "pass")

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
