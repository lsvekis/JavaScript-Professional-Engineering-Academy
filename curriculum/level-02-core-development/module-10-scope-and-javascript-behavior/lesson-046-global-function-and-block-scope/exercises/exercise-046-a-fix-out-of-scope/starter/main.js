const prices = [4, 6, 10];
for (const p of prices) {
  let total = 0;
  total += p;
}
console.log(typeof total === "undefined" ? "no total" : total);
