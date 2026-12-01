# exercise-051-c: Page outline

Type C (build independently) · Lesson 51: Understanding the DOM tree

## Objective

Walk the DOM tree recursively.

## Instructions

1. `outline(el, depth = 0)` returns an array of tag names for el and every element inside it, each prefixed with "- " once per level of depth.
2. Print each line of `outline(document.getElementById("page"))` with console.log.
3. Press **Run Tests**.

## Sample input

the page in the HTML panel

## Expected output

```text
DIV
- HEADER
- - H1
- MAIN
- - P
- - UL
- - - LI
```

## Hints

1. Start the array with this element's line.
2. Loop over el.children and add the lines from outline(child, depth + 1).
3. "- ".repeat(depth) + el.tagName

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
