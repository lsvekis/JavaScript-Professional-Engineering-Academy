const cart = [
  { item: "Pen", qty: 4, price: 1.25 },
  { item: "Pad", qty: 2, price: 3.5 }
];
const total = cart.reduce((sum, l) => sum + l.qty * l.price, 0);
console.log(`Total: $${total.toFixed(2)}`);
