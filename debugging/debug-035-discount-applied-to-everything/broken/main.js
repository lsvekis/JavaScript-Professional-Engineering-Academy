const items = [
  { name: "Lamp", price: 30, clearance: false },
  { name: "Vase", price: 20, clearance: true },
  { name: "Rug", price: 15, clearance: true }
];
const total = items
  .map((i) => i.price)
  .filter((i) => i.clearance)
  .reduce((sum, p) => sum + p, 0);
console.log("Clearance total:", total);
