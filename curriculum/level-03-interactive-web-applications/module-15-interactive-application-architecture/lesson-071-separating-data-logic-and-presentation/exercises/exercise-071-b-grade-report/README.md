# exercise-071-b: Three layers for a grade report

Type B (complete the implementation) · Lesson 71: Separating data, logic and presentation

## Objective

Write the logic and presentation separately.

## Instructions

1. Complete `grade(score)` (pure) and `render(list)` (DOM only, calling grade).
2. Each li reads `Name: Grade`.
3. Press **Run Tests**.

## Sample input

three students

## Expected output

```text
Ana: ABen: CCy: B
```

## Hints

1. if (score >= 90) return "A";
2. replaceChildren with a map of li elements.
3. li.textContent = s.name + ": " + grade(s.score);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
