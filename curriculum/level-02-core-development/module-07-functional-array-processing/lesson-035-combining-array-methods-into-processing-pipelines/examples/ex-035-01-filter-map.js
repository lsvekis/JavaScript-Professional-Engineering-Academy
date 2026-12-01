const orders = [
  { id: 1, total: 20, paid: true },
  { id: 2, total: 50, paid: false },
  { id: 3, total: 35, paid: true }
];
const labels = orders
  .filter((o) => o.paid)
  .map((o) => `#${o.id}: $${o.total}`);
console.log(labels);
