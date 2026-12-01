# exercise-074-c: A searchable, paged list

Type C (build independently) · Lesson 74: Filtering, searching and pagination

## Objective

Build state, a pipeline and a render with counts.

## Instructions

1. Implement the state, `render()`, and the three listeners described in the starter (page size 3).
2. When there are no results, show `Page 1 of 1 (0 results)`.
3. Click Next twice, type `a` (dispatch input), click Next once, log `#status` text, then press **Run Tests**.

## Sample input

Next, Next, type a, Next

## Expected output

```text
Page 2 of 3 (7 results)
```

## Hints

1. const found = names.filter((n) => n.toLowerCase().includes(state.q.trim().toLowerCase()));
2. const pages = Math.max(1, Math.ceil(found.length / 3)); state.page = Math.min(Math.max(1, state.page), pages);
3. prev.disabled = state.page === 1; next.disabled = state.page === pages;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
