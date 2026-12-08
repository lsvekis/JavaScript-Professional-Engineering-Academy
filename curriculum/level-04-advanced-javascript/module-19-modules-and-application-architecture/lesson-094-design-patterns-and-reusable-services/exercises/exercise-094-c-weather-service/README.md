# exercise-094-c: A weather service

Type C (build independently) · Lesson 94: Design patterns and reusable services

## Objective

Build a reusable service with an adapter, a cache and events.

## Instructions

1. Write a tiny emitter (`on`, `emit`) and the service.
2. Print `Toronto: 4°C Cloudy` twice, then the error message, then `network loads: Toronto`.
3. Press **Run Tests**.

## Sample input

Toronto, Toronto, Paris

## Expected output

```text
Toronto: 4°C Cloudy
Toronto: 4°C Cloudy
Paris: No weather for Paris
network loads: Toronto
```

## Hints

1. Read the error body: const body = await res.json(); throw new Error(city + ": " + body.error);
2. Use encodeURIComponent(city) in the URL.
3. Collect the emitted cities in an array via emitter.on("loaded", ...).

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
