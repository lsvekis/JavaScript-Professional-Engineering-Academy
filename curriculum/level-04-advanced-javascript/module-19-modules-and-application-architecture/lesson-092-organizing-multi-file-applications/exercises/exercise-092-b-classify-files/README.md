# exercise-092-b: Which layer is it?

Type B (complete the implementation) · Lesson 92: Organizing multi-file applications

## Objective

Classify code by responsibility.

## Instructions

1. Write `layerFor(description)`.
2. Use a table of layers and keywords rather than a long if chain.
3. Press **Run Tests**.

## Sample input

four jobs

## Expected output

```text
api: Fetch products from the server
ui: Render the cart as HTML
logic: Calculate tax and discounts
state: Store the current state and notify subscribers
```

## Hints

1. const rules = [["api", ["fetch", ...]], ["ui", [...]], ["state", [...]]];
2. const text = description.toLowerCase();
3. Return the first layer whose keywords include one found in text; otherwise "logic".

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
