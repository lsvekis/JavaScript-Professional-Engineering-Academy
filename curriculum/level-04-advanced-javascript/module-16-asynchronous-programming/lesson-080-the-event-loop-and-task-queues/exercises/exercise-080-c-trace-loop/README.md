# exercise-080-c: Record the event loop order

Type C (build independently) · Lesson 80: The event loop and task queues

## Objective

Predict and verify a mixed program.

## Instructions

1. Add the four pieces of code in any order you like so the trace reads `sync, async start, micro, async end, task`.
2. Wait for everything (for example `await new Promise((r) => setTimeout(r, 10))`) before printing.
3. Press **Run Tests**.

## Sample input

None

## Expected output

```text
sync, async start, micro, async end, task
```

## Hints

1. setTimeout(() => trace.push("task"), 0);
2. Schedule the then before calling the async function, so micro is queued first.
3. async function run() { trace.push("async start"); await null; trace.push("async end"); }

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
