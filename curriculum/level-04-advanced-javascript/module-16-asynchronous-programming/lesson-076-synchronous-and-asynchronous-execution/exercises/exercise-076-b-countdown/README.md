# exercise-076-b: A three-step countdown

Type B (complete the implementation) · Lesson 76: Synchronous and asynchronous execution

## Objective

Schedule several timers and predict their order.

## Instructions

1. Complete `countdown()` so it prints `3`, `2`, `1`, `Lift off!` in that order.
2. Use setTimeout with growing delays (0, 30, 60, 90 ms) or a loop that computes them.
3. Press **Run Tests**.

## Sample input

None

## Expected output

```text
3
2
1
Lift off!
```

## Hints

1. setTimeout(() => console.log("2"), 30);
2. A loop: for (let i = 3; i >= 1; i--) setTimeout(() => console.log(String(i)), (3 - i) * 30);
3. The last timer prints Lift off! at 90 ms.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
