const items = [
  { name: "Lamp", price: 30, inStock: true },
  { name: "Rug", price: 45, inStock: false },
  { name: "Chair", price: 40, inStock: true },
  { name: "Desk", price: 90, inStock: true },
  { name: "Plant", price: 10, inStock: true }
];
const BUDGET = 100;
const added = [];
let total = 0;
for (const item of items) {
  if (!item.inStock) continue;
  if (total + item.price > BUDGET) break;
  added.push(item.name);
  total += item.price;
}
console.log(`Added: ${added.join(", ")} (total ${total})`);
