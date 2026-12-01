const orders = [
  { id: 1, delivery: { city: "Leeds" } },
  { id: 2 }
];
for (const order of orders) {
  console.log(order.id, order.delivery?.city);
}
