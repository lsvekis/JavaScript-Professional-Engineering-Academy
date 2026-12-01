# exercise-040-c: Event booking model

Type C (build independently) · Lesson 40: Modeling real-world information

## Objective

Design entities, factories and derived values for a small domain.

## Instructions

1. Write `addEvent(title, capacity)` and `book(eventId, name, seats)` factories that push records with ids `e1, e2…` and `k1, k2…`.
2. `book` throws `Not enough seats` when seats would exceed capacity; `seatsLeft(eventId)` is derived from bookings.
3. Add "Workshop" (capacity 10); book Ada for 4 and Linus for 5; print `seatsLeft("e1")` (1).
4. Then try booking 2 more for Grace inside try/catch and print the error message.
5. Press **Run Tests**.

## Sample input

one event, three bookings

## Expected output

```text
1
Not enough seats
```

## Hints

1. Keep counters for each id prefix.
2. seatsLeft = capacity minus the sum of seats of bookings with that eventId.
3. if (seats > seatsLeft(eventId)) throw new Error("Not enough seats");

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
