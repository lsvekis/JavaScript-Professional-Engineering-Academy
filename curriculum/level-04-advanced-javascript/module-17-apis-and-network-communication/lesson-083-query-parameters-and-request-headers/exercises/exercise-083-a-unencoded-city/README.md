# exercise-083-a: The weather search drops the units

Type A (explore and modify) · Lesson 83: Query parameters and request headers

## Objective

Encode parameters with URLSearchParams.

## Instructions

1. Predict, then run.
2. Build the URL with `URL` and `searchParams` so both parameters arrive intact.
3. Press **Run Tests**.

## Sample input

Oslo#north

## Expected output

```text
city=Oslo#north units=f
```

## Hints

1. const url = new URL("https://api.example.com/echo");
2. url.searchParams.set("city", city);
3. url.searchParams.set("units", "f"); then fetch(url).

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
