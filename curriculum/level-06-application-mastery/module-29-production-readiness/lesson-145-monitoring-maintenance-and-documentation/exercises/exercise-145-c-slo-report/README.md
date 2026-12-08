# exercise-145-c: A service level report

Type C (build independently) · Lesson 145: Monitoring, maintenance and documentation

## Objective

Compute availability, latency percentiles and error budget from request logs.

## Instructions

1. Write `sloReport`.
2. Press **Run Tests**.

## Sample input

400 requests

## Expected output

```text
{availability: "99.00%", latency: 220, errorBudget: "used 4 of 2.0 (200%)", status: "breach: availability"}
breach: availability and latency
```

## Hints

1. good = requests.filter((r) => r.status < 500).length.
2. Sort the ms values numerically before taking the percentile.
3. used percent = Math.round(bad / allowed * 100).

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
