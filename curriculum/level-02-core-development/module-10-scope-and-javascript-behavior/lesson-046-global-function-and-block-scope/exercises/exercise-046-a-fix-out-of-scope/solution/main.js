const prices = [4, 6, 10];
let total = 0;
for (const p of prices) {
  total += p;
}
console.log(typeof total === "undefined" ? "no total" : total);
