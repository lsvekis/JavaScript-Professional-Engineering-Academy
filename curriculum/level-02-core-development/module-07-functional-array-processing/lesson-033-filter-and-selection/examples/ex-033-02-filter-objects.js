const products = [
  { name: "Lamp", price: 30, inStock: true },
  { name: "Rug", price: 80, inStock: true },
  { name: "Vase", price: 25, inStock: false }
];
const matches = products.filter((p) => p.inStock && p.price < 50);
console.log(matches.map((p) => p.name));
