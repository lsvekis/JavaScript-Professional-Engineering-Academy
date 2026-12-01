# exercise-055-b: Flag expensive items

Type B (complete the implementation) · Lesson 55: Updating styles, attributes and classes

## Objective

Read dataset values and set classes.

## Instructions

1. Give every `li` with a price above 10 the class `expensive`.
2. Read the price from `dataset` and convert it to a number.
3. Press **Run Tests**.

## Sample input

four items

## Expected output

```text
Teapot and Tea set have the class expensive
```

## Hints

1. querySelectorAll("li[data-price]")
2. Number(li.dataset.price) > 10
3. li.classList.add("expensive")

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
