const prices = [4, 6, 10];
let total = 0;
for (const p in prices) {
  total += p;
}
console.log("Total:", total);
