// placeOrder(cart): cart is an array of { id, qty }.
// POST it to /orders as { items: cart }.
// Return "Order ord-NNNN: $<total>" for 201,
// "Problem: <error>" for 422, and "Failed: <status>" for anything else.
// Print placeOrder for: [{ id: 6, qty: 2 }], [], and [{ id: 1, qty: 0 }].
