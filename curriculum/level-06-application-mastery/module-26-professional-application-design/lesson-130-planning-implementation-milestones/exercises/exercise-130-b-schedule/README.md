# exercise-130-b: Earliest start and finish

Type B (complete the implementation) · Lesson 130: Planning implementation milestones

## Objective

Compute each task's earliest start and finish from its dependencies.

## Instructions

1. Write `schedule(tasks)` with a recursive helper and memoisation.
2. Press **Run Tests**.

## Sample input

four tasks

## Expected output

```text
{"ui":{"start":5,"finish":8},"api":{"start":3,"finish":5},"db":{"start":0,"finish":1},"auth":{"start":1,"finish":3}}
```

## Hints

1. const byId = new Map(tasks.map((t) => [t.id, t]));
2. function calc(id) { if (result[id]) return result[id]; ... }
3. start = Math.max(0, ...t.after.map((a) => calc(a).finish))

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
