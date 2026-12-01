const item = { name: "Pen", qty: 0 };
const qty = item.qty ?? 1;
console.log(`${item.name} x${qty}`);
