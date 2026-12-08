function subtotal(prices) {
  let sum = 0;
  for (const p of prices) sum += p;
  console.log("Subtotal:", sum);
}
const SHIPPING = 5;
const pay = subtotal([12, 8]) + SHIPPING;
console.log(`Pay: $${pay}`);
