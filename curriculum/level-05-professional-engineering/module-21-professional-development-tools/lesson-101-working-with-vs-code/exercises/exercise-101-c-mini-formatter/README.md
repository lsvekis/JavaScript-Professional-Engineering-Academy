# exercise-101-c: A tiny formatter

Type C (build independently) · Lesson 101: Working with VS Code

## Objective

Apply formatting rules the way Format on Save does.

## Instructions

1. Write `format(text)` as a pure function.
2. Apply the rules in the order listed.
3. Press **Run Tests**.

## Sample input

messy source

## Expected output

```text
"function hi() {\n  return 1;\n}\n\nhi();\n"
```

## Hints

1. line.replace(/^\t+/, (tabs) => "  ".repeat(tabs.length))
2. Remove trailing spaces with /[ \t]+$/.
3. Collapse blank lines with /\n{3,}/g → "\n\n", then trim the end and add one \n.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
