const cart = [
  { item: "Pen", qty: 3, price: 1.5 },
  { item: "Pad", qty: 1, price: 4 }
];
const lines = cart.map((line) => ({ ...line, total: line.qty * line.price }));
console.log(lines[0].total, lines[1].total);
console.log("total" in cart[0]);
