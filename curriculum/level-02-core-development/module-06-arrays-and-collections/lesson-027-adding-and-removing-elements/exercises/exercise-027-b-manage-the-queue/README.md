# exercise-027-b: Manage the queue

Type B (complete the implementation) · Lesson 27: Adding and removing elements

## Objective

Combine push and shift.

## Instructions

1. Add "T3" and "T4" with push.
2. Create `const served = []` and move the first two tickets into it with shift and push.
3. Expected: `Served: T1, T2` and `Waiting: T3, T4`.
4. Press **Run Tests**.

## Sample input

two tickets

## Expected output

```text
Served: T1, T2
Waiting: T3, T4
```

## Hints

1. push can take several values.
2. shift returns the removed ticket.
3. served.push(queue.shift());

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
