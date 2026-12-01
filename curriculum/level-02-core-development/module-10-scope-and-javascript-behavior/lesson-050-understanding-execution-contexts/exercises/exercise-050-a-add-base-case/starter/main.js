function sumTo(n) {
  return n + sumTo(n - 1);
}
let result;
try { result = sumTo(4); } catch (e) { result = e.name; }
console.log(result);
