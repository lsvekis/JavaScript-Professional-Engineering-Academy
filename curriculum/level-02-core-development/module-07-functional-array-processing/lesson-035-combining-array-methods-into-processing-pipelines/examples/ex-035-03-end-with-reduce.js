const lines = [
  { qty: 2, price: 5, taxable: true },
  { qty: 1, price: 20, taxable: false },
  { qty: 3, price: 4, taxable: true }
];
const taxableTotal = lines
  .filter((l) => l.taxable)
  .map((l) => l.qty * l.price)
  .reduce((sum, x) => sum + x, 0);
console.log(taxableTotal);
