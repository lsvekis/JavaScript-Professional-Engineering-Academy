# exercise-030-c: Reading list application

Type C (build independently) · Lesson 30: Building collection-based applications

## Objective

Build add, finish, remove and summary operations on one collection.

## Instructions

1. `addBook` adds `{ id, title, pages, finished: false }` and returns the id.
2. `finishBook(id)` marks a book finished; `removeBook(id)` removes it. Both return true, or false for an unknown id.
3. Add "Dune" (412 pages), "Emma" (320) and "Ulysses" (730); finish Dune and Emma; remove Ulysses.
4. Print `2 books, 2 finished, 732 pages read`.
5. Press **Run Tests**.

## Sample input

three books

## Expected output

```text
2 books, 2 finished, 732 pages read
```

## Hints

1. finishBook uses find; removeBook uses findIndex and splice.
2. stats loops over books and adds pages only when finished.
3. const s = stats(); console.log(`${s.count} books, ${s.finished} finished, ${s.pagesRead} pages read`);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
