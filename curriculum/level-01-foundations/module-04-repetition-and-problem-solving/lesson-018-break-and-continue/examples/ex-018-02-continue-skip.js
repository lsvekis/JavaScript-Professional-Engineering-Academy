const orders = [
  { id: 1, status: "paid", total: 20 },
  { id: 2, status: "cancelled", total: 50 },
  { id: 3, status: "paid", total: 15 }
];
let revenue = 0;
for (const order of orders) {
  if (order.status === "cancelled") continue;
  revenue += order.total;
}
console.log("Revenue:", revenue);
