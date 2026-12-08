# exercise-137-c: A team prompt library

Type C (build independently) · Lesson 137: Creating precise development prompts

## Objective

Store named templates, fill them safely and track which ones produce accepted results.

## Instructions

1. Write `createPromptLibrary()`.
2. Press **Run Tests**.

## Sample input

two templates

## Expected output

```text
Write 5 unit tests for slugify covering empty strings.
Missing values: level, error
[{name: "explain", uses: 0, acceptance: "-"}, {name: "tests", uses: 3, acceptance: "67%"}]
```

## Hints

1. Keep a Map of name -> { template, outcomes: [] }.
2. Collect keys with [...template.matchAll(/\{(\w+)\}/g)].map((m) => m[1]) and de-duplicate with a Set.
3. Sort with localeCompare on name.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
