# exercise-084-c: A checkout client

Type C (build independently) · Lesson 84: POST requests and data submission

## Objective

Send an order and handle every outcome.

## Instructions

1. Write `placeOrder(cart)`.
2. Handle 201, 422 and other statuses as described, formatting the total with two decimals.
3. Print the three results and press **Run Tests**.

## Sample input

three carts

## Expected output

```text
Order ord-1001: $30.00
Problem: An order needs at least one item.
Problem: Quantity must be a whole number of at least 1.
```

## Hints

1. const res = await fetch(url, { method: "POST", headers, body: JSON.stringify({ items: cart }) });
2. const data = await res.json();
3. if (res.status === 201) return "Order " + data.id + ": $" + data.total.toFixed(2);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
