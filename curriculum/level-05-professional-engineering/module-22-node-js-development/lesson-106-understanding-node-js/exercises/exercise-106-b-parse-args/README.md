# exercise-106-b: Parse command-line arguments

Type B (complete the implementation) · Lesson 106: Understanding Node.js

## Objective

Turn process.argv into positional values and options.

## Instructions

1. Write `parseArgs(argv)`.
2. Split `--key=value` at the first `=`.
3. Press **Run Tests**.

## Sample input

add "Buy milk" --priority=high --dry-run

## Expected output

```text
{"positional":["add","Buy milk"],"options":{"priority":"high","dry-run":true}}
```

## Hints

1. argv.slice(2) gives only the user's words.
2. Check arg.startsWith("--") first.
3. const [key, ...rest] = arg.slice(2).split("="); options[key] = rest.length ? rest.join("=") : true;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
