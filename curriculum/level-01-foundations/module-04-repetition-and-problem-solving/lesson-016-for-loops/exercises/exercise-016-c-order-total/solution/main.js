const quantities = [2, 1, 3];
const unitPrices = [4, 10, 2.5];
let total = 0;
for (let i = 0; i < quantities.length; i++) {
  total += quantities[i] * unitPrices[i];
}
console.log(`Order total: $${total.toFixed(2)}`);
