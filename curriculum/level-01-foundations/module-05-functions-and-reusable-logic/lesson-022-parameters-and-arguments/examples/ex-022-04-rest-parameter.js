function sum(...prices) {
  let total = 0;
  for (const p of prices) total += p;
  return total;
}
console.log(sum(2, 3));
console.log(sum(1, 2, 3, 4));
console.log(sum());
