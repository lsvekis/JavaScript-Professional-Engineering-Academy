const orders = [
  { id: 1, total: 20, paid: true },
  { id: 2, total: 35, paid: false },
  { id: 3, total: 15, paid: true }
];
let paidTotal = 0;
for (const order of orders) {
  if (order.paid) paidTotal += order.total;
}
console.log("Paid:", paidTotal);
