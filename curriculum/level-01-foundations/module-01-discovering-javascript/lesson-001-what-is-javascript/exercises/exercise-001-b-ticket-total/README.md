# exercise-001-b: Complete the ticket total

Type B (complete the implementation) · Lesson 1: What JavaScript is and where it runs

## Objective

Finish a program by printing a calculated total.

## Instructions

1. Read the two lines that store the price and the number of tickets.
2. Below the TODO comment, print `Total:` and the cost of all tickets with one `console.log` call.
3. Calculate the cost with `ticketPrice` and `tickets`.
4. Press **Run Tests**.

## Sample input

ticketPrice = 12, tickets = 4

## Expected output

```text
Total: 48
```

## Hints

1. console.log can print several values: separate them with commas, and it puts a space between them.
2. Inside console.log, put the text "Total:" first, then a comma, then ticketPrice multiplied by tickets.
3. console.log("Total:", ticketPrice * ...);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
