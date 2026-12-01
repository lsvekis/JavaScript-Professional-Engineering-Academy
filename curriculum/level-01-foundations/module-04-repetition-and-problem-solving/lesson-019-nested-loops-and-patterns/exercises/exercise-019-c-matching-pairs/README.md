# exercise-019-c: Find matching pairs

Type C (build independently) · Lesson 19: Nested loops and patterns

## Objective

Compare every pair once with an inner loop that starts after the outer index.

## Instructions

1. Find every pair of different items whose prices add up to TARGET.
2. Start the inner loop at `i + 1` so each pair is checked once.
3. Print each pair as `12 + 3`, then `8 + 7`, and count them in `pairs`.
4. Press **Run Tests**.

## Sample input

five prices, target 15

## Expected output

```text
12 + 3
8 + 7
```

## Hints

1. Outer index i, inner index j.
2. j starts at i + 1 so you never pair an item with itself or repeat a pair.
3. if (prices[i] + prices[j] === TARGET) { console.log(`${prices[i]} + ${prices[j]}`); pairs++; }

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
