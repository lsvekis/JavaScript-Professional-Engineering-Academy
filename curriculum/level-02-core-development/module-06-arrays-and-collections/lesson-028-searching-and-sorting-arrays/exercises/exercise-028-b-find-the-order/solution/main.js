const orders = [
  { id: "A1", total: 20 },
  { id: "B7", total: 55 },
  { id: "C3", total: 12 }
];
const order = orders.find((o) => o.id === "B7");
console.log(`${order.id} total: ${order.total}`);
