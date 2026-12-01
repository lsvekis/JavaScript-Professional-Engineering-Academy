const cart = { lines: [{ name: "Tea", qty: 2, unit: 3 }, { name: "Cake", qty: 1, unit: 4 }] };
const lineTotal = (line) => line.qty * line.unit;
const cartTotal = (c) => c.lines.reduce((s, l) => s + lineTotal(l), 0);
console.log(cartTotal(cart));
cart.lines[0].qty = 3;
console.log(cartTotal(cart));
