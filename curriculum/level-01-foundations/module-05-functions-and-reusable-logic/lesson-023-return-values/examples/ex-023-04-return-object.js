function orderSummary(subtotal, taxRate) {
  const tax = subtotal * taxRate;
  return { subtotal, tax, total: subtotal + tax };
}
const s = orderSummary(40, 0.05);
console.log(s.subtotal, s.tax, s.total);
