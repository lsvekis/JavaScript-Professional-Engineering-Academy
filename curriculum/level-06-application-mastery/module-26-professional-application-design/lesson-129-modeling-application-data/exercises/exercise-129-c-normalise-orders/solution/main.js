function normalise(rows) {
  const customers = new Map(), products = new Map(), orders = new Map();
  for (const r of rows) {
    const email = r.customerEmail.toLowerCase();
    if (!customers.has(email)) customers.set(email, { id: customers.size + 1, email, name: r.customerName });
    if (!products.has(r.sku)) products.set(r.sku, { sku: r.sku, name: r.productName });
    if (!orders.has(r.order)) orders.set(r.order, { id: r.order, customerId: customers.get(email).id, lines: [] });
    orders.get(r.order).lines.push({ sku: r.sku, qty: r.qty });
  }
  return { customers: [...customers.values()], products: [...products.values()], orders: [...orders.values()] };
}
const rows = [
  { order: "A1", customerEmail: "ada@example.com", customerName: "Ada", sku: "PEN", productName: "Pen", qty: 2 },
  { order: "A1", customerEmail: "ada@example.com", customerName: "Ada", sku: "INK", productName: "Ink", qty: 1 },
  { order: "A2", customerEmail: "SAM@example.com", customerName: "Sam", sku: "PEN", productName: "Pen", qty: 5 },
  { order: "A3", customerEmail: "Ada@Example.com", customerName: "Ada", sku: "PAD", productName: "Pad", qty: 1 }
];
console.log(JSON.stringify(normalise(rows)));
