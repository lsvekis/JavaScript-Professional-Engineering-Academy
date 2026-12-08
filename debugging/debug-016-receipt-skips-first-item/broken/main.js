const prices = [2, 3, 4];
let total = 0;
for (let i = 1; i < prices.length; i++) {
  total += prices[i];
}
console.log(`Total: $${total}`);
