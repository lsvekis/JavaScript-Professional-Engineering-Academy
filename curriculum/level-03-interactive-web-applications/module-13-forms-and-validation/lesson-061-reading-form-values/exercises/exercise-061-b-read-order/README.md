# exercise-061-b: Read an order form

Type B (complete the implementation) · Lesson 61: Reading form values

## Objective

Build an object from different controls.

## Instructions

1. Complete `readOrder(form)` so it returns `{ product, qty, ship, gift }`.
2. `product` is trimmed, `qty` is a number, `ship` is the chosen radio value and `gift` is a boolean.
3. Press **Run Tests**.

## Sample input

the order form

## Expected output

```text
{"product":"Desk lamp","qty":3,"ship":"express","gift":true}
```

## Hints

1. form.elements.product.value.trim()
2. Number(form.elements.qty.value)
3. form.elements.gift.checked

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
