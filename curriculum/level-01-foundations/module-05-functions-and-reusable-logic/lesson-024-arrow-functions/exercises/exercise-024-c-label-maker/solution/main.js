const products = [
  { name: "Tea", price: 3.5 },
  { name: "Coffee", price: 4 },
  { name: "Juice", price: 2.75 }
];
const toLabel = (p) => `${p.name}: $${p.price.toFixed(2)}`;
console.log(products.map(toLabel).join(" | "));
