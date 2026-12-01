const isPaid = (o) => o.status === "paid";
const isLarge = (o) => o.total >= 100;
const orders = [
  { id: 1, status: "paid", total: 120 },
  { id: 2, status: "open", total: 300 },
  { id: 3, status: "paid", total: 40 }
];
console.log(orders.filter(isPaid).length);
console.log(orders.filter(isPaid).filter(isLarge).map((o) => o.id));
