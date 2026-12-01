const orders = [
  { id: 1, items: [{ price: 4 }, { price: 6 }] },
  { id: 2, items: [{ price: 15 }] }
];
for (const order of orders) {
  let sum = 0;
  for (const item of order.items) sum += item.price;
  console.log(`Order ${order.id}: ${sum}`);
}
