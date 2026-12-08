# exercise-090-c: A lazy data pipeline

Type C (build independently) · Lesson 90: Iterators, generators and iterable objects

## Objective

Combine generator helpers into a pipeline.

## Instructions

1. Write the four generators.
2. Build the pipeline `take(filter(map(naturals(), square), isEven), 4)`.
3. Count reads by incrementing a counter inside `naturals`. Print the array, then `read <n> numbers`. Press **Run Tests**.

## Sample input

infinite naturals

## Expected output

```text
[4, 16, 36, 64]
read 8 numbers
```

## Hints

1. function* map(it, fn) { for (const x of it) yield fn(x); }
2. take must stop BEFORE asking for one more value: return as soon as it has n items.
3. let reads = 0; function* naturals() { for (let n = 1; ; n++) { reads++; yield n; } }

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
