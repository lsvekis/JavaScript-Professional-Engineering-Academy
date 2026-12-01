# exercise-005-b: Make the program run

Type B (complete the implementation) · Lesson 5: Reading errors and developing a programming mindset

## Objective

Fix a syntax error and a runtime error, one at a time.

## Instructions

1. Press **Run Code**. Fix the first error reported, then run again.
2. Repeat until the program prints `Items: 4` and `Total: 60`.
3. Change only what is needed: one fix per error.
4. Press **Run Tests**.

## Sample input

itemPrice 15, quantity 4

## Expected output

```text
Items: 4
Total: 60
```

## Hints

1. There are two separate problems. The first stops JavaScript from reading the code at all.
2. Line 4 has two values next to each other with nothing between them. Line 5 uses a name with different capital letters from the one declared.
3. console.log("Items:", quantity);
console.log("Total:", t...);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
