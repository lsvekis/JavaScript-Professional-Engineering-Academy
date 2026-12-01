const lines = [
  { name: "Soup", price: 6 },
  { name: "Bread", price: 2.5 }
];
let total = 0;
lines.forEach((line, i) => {
  console.log(`${i + 1}. ${line.name} $${line.price.toFixed(2)}`);
  total += line.price;
});
console.log(`Total $${total.toFixed(2)}`);
