# exercise-088-b: A thermostat with limits

Type B (complete the implementation) · Lesson 88: Private fields and encapsulation

## Objective

Keep an invariant with a private field and a setter.

## Instructions

1. Write the Thermostat class.
2. All changes go through the setter's validation or clamp in up/down.
3. Press **Run Tests**.

## Sample input

29, up, up, 5

## Expected output

```text
30
Target must be 10 to 30
30
```

## Hints

1. #target = 20;
2. set target(v) { if (!Number.isInteger(v) || v < 10 || v > 30) throw new RangeError(...); this.#target = v; }
3. up() { this.#target = Math.min(30, this.#target + 1); }

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
