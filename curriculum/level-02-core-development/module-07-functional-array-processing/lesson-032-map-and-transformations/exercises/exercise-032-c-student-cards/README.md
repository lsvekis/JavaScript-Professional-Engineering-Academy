# exercise-032-c: Student report cards

Type C (build independently) · Lesson 32: map and transformations

## Objective

Map objects to new objects without mutating the source.

## Instructions

1. Write `toCard(student)` returning `{ name, average, passed }`: average of the scores rounded to 1 decimal (a number), passed when average >= 75.
2. Create `cards = students.map(toCard)` and print each as `Ada: 90 (passed)` / `Linus: 71.7 (not passed)`.
3. `students` must keep its original objects unchanged.
4. Press **Run Tests**.

## Sample input

two students

## Expected output

```text
Ada: 90 (passed)
Linus: 71.7 (not passed)
```

## Hints

1. Sum the scores with a loop or reduce, then divide by length.
2. Math.round(avg * 10) / 10 keeps one decimal as a number.
3. return { name: s.name, average, passed: average >= 75 };

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
