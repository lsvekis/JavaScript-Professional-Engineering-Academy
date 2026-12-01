const lines = [
  { qty: 2, price: 15 },
  { qty: 1, price: 30 },
  { qty: 4, price: 2.5 }
];
function summarise(lines, taxRate) {
  let subtotal = 0;
  for (const line of lines) subtotal += line.qty * line.price;
  const tax = subtotal * taxRate;
  return { subtotal, tax, total: subtotal + tax };
}
const s = summarise(lines, 0.1);
console.log(`Subtotal ${s.subtotal.toFixed(2)}, tax ${s.tax.toFixed(2)}, total ${s.total.toFixed(2)}`);
