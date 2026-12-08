# exercise-144-b: Version bumps from commits

Type B (complete the implementation) · Lesson 144: Deployment and continuous integration

## Objective

Compute the next semantic version from conventional commit messages.

## Instructions

1. Write `nextVersion(current, commits)`.
2. Press **Run Tests**.

## Sample input

four release candidates

## Expected output

```text
1.4.3
1.5.0
2.0.0
1.4.2
```

## Hints

1. Get the type with /^(\w+)(!)?:/.
2. Decide the bump level first, then compute the version.
3. const [ma, mi, pa] = current.split(".").map(Number).

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
