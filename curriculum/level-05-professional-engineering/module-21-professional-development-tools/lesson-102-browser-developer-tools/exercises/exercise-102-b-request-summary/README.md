# exercise-102-b: Summarise a network log

Type B (complete the implementation) · Lesson 102: Browser developer tools

## Objective

Analyse requests the way the Network panel's filters do.

## Instructions

1. Write `summarize(requests)`.
2. `slowest` is the URL with the largest `ms`.
3. Press **Run Tests**.

## Sample input

five requests

## Expected output

```text
{failed: ["/api/user", "/api/orders"], slowest: "/img/hero.jpg", totalKb: 837}
```

## Hints

1. filter for status >= 400, then map to url.
2. reduce to find the request with the largest ms.
3. reduce to add up kb.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
