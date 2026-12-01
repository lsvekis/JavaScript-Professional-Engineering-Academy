# exercise-042-c: Merge tag lists

Type C (build independently) · Lesson 42: Spread and rest syntax

## Objective

Use rest parameters and spread together.

## Instructions

1. `mergeTags` accepts any number of arrays and returns one array of the unique tags, in first-seen order.
2. Do not change any input array.
3. Print `mergeTags(["js", "web"], ["web", "css"], ["js"])`.
4. Press **Run Tests**.

## Sample input

three lists

## Expected output

```text
["js", "web", "css"]
```

## Hints

1. ...lists gives an array of arrays.
2. Spread them all into one array: [].concat(...lists) or lists.flat().
3. Remove duplicates with [...new Set(all)].

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
