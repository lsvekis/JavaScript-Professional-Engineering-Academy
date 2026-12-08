# exercise-122-c: Scan code for XSS sinks

Type C (build independently) · Lesson 122: Cross-site scripting and unsafe DOM operations

## Objective

Write a reviewer tool that flags dangerous DOM sinks in source code.

## Instructions

1. Write `findSinks(source)` with a list of { name, re } rules.
2. Press **Run Tests**.

## Sample input

seven lines of code

## Expected output

```text
line 2: innerHTML
line 5: setTimeout
line 7: insertAdjacentHTML
```

## Hints

1. Rules like { name: "innerHTML", re: /\.innerHTML\s*=/ }.
2. setTimeout with a string: /setTimeout\(\s*["'`]/
3. Skip lines where line.trim().startsWith("//").

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
