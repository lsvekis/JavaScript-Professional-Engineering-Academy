# exercise-141-c: An accessibility linter

Type C (build independently) · Lesson 141: Accessibility engineering

## Objective

Write a checker that reports common accessibility problems in a page with rule ids.

## Instructions

1. Write `lint(root)`.
2. Press **Run Tests**.

## Sample input

a page fragment

## Expected output

```text
img-alt: <img> missing alt
label: #notes
button-name: button 1
link-text: click here
heading-order: h1 -> h3
tabindex: div tabindex=3
```

## Hints

1. Use root.querySelectorAll for each rule.
2. Headings: querySelectorAll("h1,h2,h3,h4,h5,h6") and Number(tagName[1]).
3. tabindex: querySelectorAll("[tabindex]") and Number(el.getAttribute("tabindex")) > 0.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
