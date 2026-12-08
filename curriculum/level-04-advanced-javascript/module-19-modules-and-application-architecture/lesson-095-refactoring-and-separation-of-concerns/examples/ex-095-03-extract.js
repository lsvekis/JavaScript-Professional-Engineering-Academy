const orders = [{ customer: "Ada", items: [{ price: 4.5, qty: 2 }, { price: 24.99, qty: 1 }] }, { customer: "Ben", items: [{ price: 3.25, qty: 4 }] }];
// before: everything mixed
for (const o of orders) { let t = 0; for (const i of o.items) t += i.price * i.qty; if (t > 20) t = t * 0.95; console.log(o.customer + " owes $" + t.toFixed(2)); }
// after: pure parts plus one thin output loop
const subtotal = (items) => items.reduce((s, i) => s + i.price * i.qty, 0);
const applyBulkDiscount = (total) => total > 20 ? total * 0.95 : total;
const formatLine = (customer, amount) => customer + " owes $" + amount.toFixed(2);
const lines = orders.map((o) => formatLine(o.customer, applyBulkDiscount(subtotal(o.items))));
lines.forEach((l) => console.log(l));
