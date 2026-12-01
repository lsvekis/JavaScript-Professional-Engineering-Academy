# exercise-043-c: Shipping label

Type C (build independently) · Lesson 43: Optional chaining

## Objective

Build a safe formatter for partial data.

## Instructions

1. `shippingLabel(order)` returns `"NAME, CITY"` using `order.customer.name` and `order.customer.address.city`.
2. Use `"Guest"` when the name is missing and `"No address"` when the city is missing. It must not throw even for `shippingLabel()`.
3. Print `shippingLabel({ customer: { name: "Ada", address: { city: "York" } } })` and `shippingLabel({ customer: { name: "Alan" } })`.
4. Press **Run Tests**.

## Sample input

two orders

## Expected output

```text
Ada, York
Alan, No address
```

## Hints

1. Chain ?. at every level that can be missing.
2. order itself may be undefined: order?.customer.
3. Use ?? for each fallback.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
