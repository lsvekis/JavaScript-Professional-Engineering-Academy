# exercise-061-c: A complete form reader

Type C (build independently) · Lesson 61: Reading form values

## Objective

Turn any form into an object, keeping repeated names as arrays.

## Instructions

1. Write `formToObject(form)` using `FormData`.
2. Keys that appear once map to a string; keys that appear several times map to an array of all their values.
3. Log `JSON.stringify(formToObject(document.querySelector("#profile")))`, then press **Run Tests**.

## Sample input

the profile form

## Expected output

```text
{"user":"ada","lang":["js","py"]}
```

## Hints

1. Loop over data.keys(), skipping keys you have seen.
2. data.getAll(key) gives every value.
3. obj[key] = all.length > 1 ? all : all[0];

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
