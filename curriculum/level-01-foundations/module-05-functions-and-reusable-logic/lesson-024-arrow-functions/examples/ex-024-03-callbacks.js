const prices = [10, 25, 4];
const withTax = prices.map((p) => p * 1.1);
const big = prices.filter((p) => p > 5);
console.log(withTax.map((p) => p.toFixed(2)).join(", "));
console.log(big.length);
