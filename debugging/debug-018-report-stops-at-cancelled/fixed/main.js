const orders = [
  { total: 40, cancelled: false },
  { total: 25, cancelled: true },
  { total: 30, cancelled: false },
  { total: 25, cancelled: false }
];
let revenue = 0;
for (const order of orders) {
  if (order.cancelled) continue;
  revenue += order.total;
}
console.log("Revenue:", revenue);
