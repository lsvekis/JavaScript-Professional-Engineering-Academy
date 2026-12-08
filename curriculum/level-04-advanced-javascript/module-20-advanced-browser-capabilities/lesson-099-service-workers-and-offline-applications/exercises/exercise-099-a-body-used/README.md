# exercise-099-a: Caching breaks the response

Type A (explore and modify) · Lesson 99: Service workers and offline applications

## Objective

Clone a response before reading it twice.

## Instructions

1. Predict, then run.
2. Store a copy for the cache before reading the body, so the output is `Gel pens` and `cached: 1`.
3. Press **Run Tests**.

## Sample input

product 4

## Expected output

```text
Gel pens
cached: 1
```

## Hints

1. Can a response body be read twice?
2. No: once res.json() has run, the body is used.
3. await cache.put(url, res.clone()); before const data = await res.json();

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
