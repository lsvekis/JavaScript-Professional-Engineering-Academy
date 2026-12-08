# exercise-080-b: Make the order match

Type B (complete the implementation) · Lesson 80: The event loop and task queues

## Objective

Use tasks and microtasks deliberately.

## Instructions

1. Rewrite the three logs so `third` comes from a `setTimeout` and `second` from a `.then`, while the output order is first, second, third.
2. Do not change the order of the three lines in your code: the timer line stays at the top.
3. Press **Run Tests**.

## Sample input

None

## Expected output

```text
first
second
third
```

## Hints

1. setTimeout(() => console.log("third"), 0);
2. Promise.resolve().then(() => console.log("second"));
3. console.log("first") stays synchronous.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
