const products = [
  { name: "Lamp", price: 30 },
  { name: "Rug", price: 12 },
  { name: "Desk", price: 90 }
];
const cheapest = [...products].sort((a, b) => a.price - b.price);
console.log(cheapest.map((p) => p.name).join(" < "));
const byName = [...products].sort((a, b) => a.name.localeCompare(b.name));
console.log(byName[0].name);
