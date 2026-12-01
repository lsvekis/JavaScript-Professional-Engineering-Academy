# exercise-045-b: Stock levels with a Map

Type B (complete the implementation) · Lesson 45: Sets, Maps and modern collection patterns

## Objective

Set, update and read Map entries.

## Instructions

1. Reduce apple by 2, add plum with 10, delete pear.
2. Expected: `Map(2) {"apple" => 3, "plum" => 10}`.
3. Press **Run Tests**.

## Sample input

two products

## Expected output

```text
Map(2) {"apple" => 3, "plum" => 10}
```

## Hints

1. Read with get, write with set.
2. stock.set("apple", stock.get("apple") - 2)
3. stock.delete("pear")

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
