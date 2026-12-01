const items = [
  { name: "Lamp", price: 30, clearance: false },
  { name: "Vase", price: 20, clearance: true },
  { name: "Rug", price: 15, clearance: true }
];
const total = items
  .filter((i) => i.clearance)
  .map((i) => i.price)
  .reduce((sum, p) => sum + p, 0);
console.log("Clearance total:", total);
