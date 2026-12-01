# exercise-064-c: Check a booking

Type C (build independently) · Lesson 64: Custom validation rules

## Objective

Validate across fields and block submission.

## Instructions

1. Write a pure `validateBooking(values)` that returns an errors object using the two rules in the starter.
2. On submit, call preventDefault, validate the FormData values, set each field's custom validity, and log `booked` or the failing field names joined with `,`.
3. Submit the form once (checkout is before checkin), then press **Run Tests**.

## Sample input

3 guests, 10 June to 9 June

## Expected output

```text
checkout
```

## Hints

1. Number(values.guests)
2. ISO date strings compare as text: values.checkout > values.checkin
3. Clear validity for fields without errors: setCustomValidity(errors[name] || "")

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
