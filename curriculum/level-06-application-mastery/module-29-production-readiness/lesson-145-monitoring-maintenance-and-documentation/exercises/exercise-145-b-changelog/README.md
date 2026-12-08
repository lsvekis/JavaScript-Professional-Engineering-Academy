# exercise-145-b: Generate a changelog

Type B (complete the implementation) · Lesson 145: Monitoring, maintenance and documentation

## Objective

Turn conventional commits into a grouped changelog entry.

## Instructions

1. Write `changelog(version, date, commits)`.
2. Press **Run Tests**.

## Sample input

six commits

## Expected output

```text
## 2.0.0 · 2026-06-01
### Breaking changes
- Bookings API v2
### Features
- Waiting list for full classes
### Fixes
- Time zone in reminder emails
- Double booking on slow networks
```

## Hints

1. Parse with /^(\w+)(!)?:\s*(.*)$/.
2. Collect three arrays, then output the non-empty ones.
3. d[0].toUpperCase() + d.slice(1).

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
