# exercise-129-a: Reference by id

Type A (explore and modify) · Lesson 129: Modeling application data

## Objective

Replace copied data with an id reference so updates appear everywhere.

## Instructions

1. Predict, then run.
2. Store `classId: 10` in each booking instead of the copied title and room.
3. Print the room by looking it up in classes.
4. Press **Run Tests**.

## Sample input

two bookings

## Expected output

```text
Ada: Studio B, Sam: Studio B
```

## Hints

1. Where is the room stored now?
2. A booking needs only the class id.
3. bookings.map((b) => b.member + ": " + classes[b.classId].room)

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
