# exercise-051-b: List summary

Type B (complete the implementation) · Lesson 51: Understanding the DOM tree

## Objective

Read a heading and count list items.

## Instructions

1. Print `Groceries: 4 items` by reading the heading text and counting the list's children.
2. Press **Run Tests**.

## Sample input

a heading and four items

## Expected output

```text
Groceries: 4 items
```

## Hints

1. textContent gives the heading text.
2. children.length counts the items.
3. console.log(`${title.textContent}: ${list.children.length} items`);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
