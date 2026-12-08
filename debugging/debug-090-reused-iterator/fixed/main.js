function* loadOrders() {
  yield { id: 1, total: 10 };
  yield { id: 2, total: 20 };
  yield { id: 3, total: 30 };
}
const orders = [...loadOrders()];
let count = 0;
for (const o of orders) count++;
console.log("count: " + count);
let total = 0;
for (const o of orders) total += o.total;
console.log("total: " + total);
