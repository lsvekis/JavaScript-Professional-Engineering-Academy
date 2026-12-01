const order = { lines: [{ sku: "A", qty: 2, unitCents: 450 }, { sku: "B", qty: 1, unitCents: 1200 }] };
const lineTotal = (l) => l.qty * l.unitCents;
const orderTotal = (o) => o.lines.reduce((s, l) => s + lineTotal(l), 0);
console.log(orderTotal(order));
order.lines[0].qty = 3;
console.log((orderTotal(order) / 100).toFixed(2));
