const stock = { pens: 40, paper: 5, tape: 0 };
for (const [item, qty] of Object.entries(stock)) {
  console.log(`${item}: ${qty === 0 ? "out" : qty}`);
}
const total = Object.values(stock).reduce((a, b) => a + b, 0);
console.log("Units:", total);
