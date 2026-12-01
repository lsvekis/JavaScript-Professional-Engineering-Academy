# exercise-027-c: One page of results

Type C (build independently) · Lesson 27: Adding and removing elements

## Objective

Use slice to read a page without changing the data.

## Instructions

1. Write `getPage(list, page, size)` that returns the elements for a page number starting at 1, using slice.
2. Print pages 1, 2 and 3 joined with commas: `r1,r2,r3`, `r4,r5,r6`, `r7`.
3. `results` must still have 7 elements afterwards.
4. Press **Run Tests**.

## Sample input

7 results, 3 per page

## Expected output

```text
r1,r2,r3
r4,r5,r6
r7
```

## Hints

1. Page 1 starts at index 0, page 2 at index 3.
2. start = (page - 1) * size, end = start + size.
3. return list.slice((page - 1) * size, page * size);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
