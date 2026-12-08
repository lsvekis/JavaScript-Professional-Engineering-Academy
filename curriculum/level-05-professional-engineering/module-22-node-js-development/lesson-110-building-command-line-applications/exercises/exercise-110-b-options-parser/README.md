# exercise-110-b: Options with types and defaults

Type B (complete the implementation) · Lesson 110: Building command-line applications

## Objective

Parse options against a small schema, like util.parseArgs.

## Instructions

1. Write `parseOptions(args, schema)`.
2. Start values from each default.
3. Press **Run Tests**.

## Sample input

report.csv -j --limit 5

## Expected output

```text
{"values":{"json":true,"limit":"5"},"positionals":["report.csv"]}
```

## Hints

1. Map short letters to names first.
2. Use a while loop with an index so a string option can take the next argument.
3. Split --name=value at the first =.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
