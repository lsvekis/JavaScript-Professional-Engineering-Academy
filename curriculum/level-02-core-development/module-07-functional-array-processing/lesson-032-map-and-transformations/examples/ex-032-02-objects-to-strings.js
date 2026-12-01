const products = [
  { name: "Lamp", price: 30 },
  { name: "Rug", price: 12.5 }
];
const labels = products.map((p) => `${p.name}: $${p.price.toFixed(2)}`);
console.log(labels.join(" | "));
