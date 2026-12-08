# exercise-093-c: An npm outdated report

Type C (build independently) · Lesson 93: Dependency management

## Objective

Combine ranges, installed versions and the latest versions.

## Instructions

1. Reuse a `satisfies` and a numeric `compare` function.
2. `wanted` is the highest available version that satisfies the range; `latest` is the highest available version.
3. Press **Run Tests**.

## Sample input

three packages

## Expected output

```text
chart-lib: current 3.2.4, wanted 3.6.0, latest 4.1.0
date-tools: current 2.30.1, wanted 2.30.3, latest 2.31.0
icon-set: current 1.4.0, wanted 1.4.0, latest 1.5.0
2 package(s) can be updated without changing package.json
```

## Hints

1. Sort each available list with compare, then take the last match.
2. wanted = sorted.filter((v) => satisfies(v, range)).at(-1)
3. Count packages where compare(wanted, current) > 0.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
