# exercise-150-b: Plan the next version

Type B (complete the implementation) · Lesson 150: Presenting and extending the finished application

## Objective

Rank ideas with RICE and fit them into the next release's capacity.

## Instructions

1. Write `planNext(ideas, capacityWeeks)`.
2. Press **Run Tests**.

## Sample input

four ideas, 6 weeks

## Expected output

```text
{scheduled: ["Email reminders", "Dark mode", "Waiting list"], deferred: ["Payments"], weeks: 6}
```

## Hints

1. Sort a copy by RICE descending.
2. Keep a running total of effort.
3. Push to scheduled if it fits, otherwise to deferred.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
