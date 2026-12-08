# exercise-115-b: Constant-time comparison

Type B (complete the implementation) · Lesson 115: Authentication and authorization concepts

## Objective

Compare two strings without stopping at the first difference.

## Instructions

1. Write `safeEqual(a, b)` with a single loop and no early return.
2. Treat different lengths as a difference too.
3. Press **Run Tests**.

## Sample input

three pairs

## Expected output

```text
true false false
```

## Hints

1. let diff = a.length ^ b.length;
2. Loop i up to Math.max(a.length, b.length).
3. diff |= (a.charCodeAt(i) || 0) ^ (b.charCodeAt(i) || 0); return diff === 0;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
