# exercise-037-b: Settings summary

Type B (complete the implementation) · Lesson 37: Properties, methods and dynamic keys

## Objective

Loop over an object with Object.entries.

## Instructions

1. Use `for (const [key, value] of Object.entries(settings))`.
2. Print three lines: `theme = dark`, `fontSize = 16`, `sounds = false`.
3. Press **Run Tests**.

## Sample input

three settings

## Expected output

```text
theme = dark
fontSize = 16
sounds = false
```

## Hints

1. entries gives pairs.
2. Destructure each pair into key and value.
3. console.log(`${key} = ${value}`);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
