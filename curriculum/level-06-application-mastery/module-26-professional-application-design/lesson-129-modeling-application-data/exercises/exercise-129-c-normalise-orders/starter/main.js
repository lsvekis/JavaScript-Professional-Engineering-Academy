// normalise(rows) takes rows { order, customerEmail, customerName, sku, productName, qty } and returns
//   { customers: [{ id, email, name }], products: [{ sku, name }], orders: [{ id, customerId, lines: [{ sku, qty }] }] }
// Customers get ids 1, 2, ... in first-seen order (matched by lower-cased email). Products are unique by sku (first-seen order).
// Orders keep first-seen order and collect their lines.
const rows = [
  { order: "A1", customerEmail: "ada@example.com", customerName: "Ada", sku: "PEN", productName: "Pen", qty: 2 },
  { order: "A1", customerEmail: "ada@example.com", customerName: "Ada", sku: "INK", productName: "Ink", qty: 1 },
  { order: "A2", customerEmail: "SAM@example.com", customerName: "Sam", sku: "PEN", productName: "Pen", qty: 5 },
  { order: "A3", customerEmail: "Ada@Example.com", customerName: "Ada", sku: "PAD", productName: "Pad", qty: 1 }
];
console.log(JSON.stringify(normalise(rows)));
