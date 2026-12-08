# exercise-125-b: A memoize helper

Type B (complete the implementation) · Lesson 125: Profiling, optimization and memory management

## Objective

Write memoize for one-argument functions with an optional size limit.

## Instructions

1. Write `memoize(fn, limit)` using a Map.
2. Press **Run Tests**.

## Sample input

five calls, limit 2

## Expected output

```text
9 9 16 25 9
calls: 4 cached: 2
```

## Hints

1. if (cache.has(x)) return cache.get(x);
2. After set, if (cache.size > limit) delete the first key.
3. map.keys().next().value is the oldest key.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
