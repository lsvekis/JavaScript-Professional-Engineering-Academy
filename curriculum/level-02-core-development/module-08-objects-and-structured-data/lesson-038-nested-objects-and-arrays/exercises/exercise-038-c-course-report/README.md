# exercise-038-c: Course report

Type C (build independently) · Lesson 38: Nested objects and arrays

## Objective

Summarise nested arrays of objects.

## Instructions

1. Write `courseSummary(course)` returning `{ title, total, done, minutesLeft }` (counts of lessons and minutes of unfinished lessons).
2. Print each course as `JS Basics: 2/3 done, 15 min left` and `DOM: 0/2 done, 35 min left`.
3. Press **Run Tests**.

## Sample input

two courses

## Expected output

```text
JS Basics: 2/3 done, 15 min left
DOM: 0/2 done, 35 min left
```

## Hints

1. Loop over course.lessons inside the function.
2. Count done lessons and add mins of the others.
3. return { title: course.title, total: course.lessons.length, done, minutesLeft };

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
