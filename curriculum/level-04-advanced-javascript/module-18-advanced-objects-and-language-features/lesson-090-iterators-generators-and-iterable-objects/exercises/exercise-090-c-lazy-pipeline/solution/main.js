let reads = 0;
function* naturals() { for (let n = 1; ; n++) { reads++; yield n; } }
function* map(it, fn) { for (const x of it) yield fn(x); }
function* filter(it, fn) { for (const x of it) if (fn(x)) yield x; }
function* take(it, n) {
  if (n <= 0) return;
  for (const x of it) { yield x; if (--n === 0) return; }
}
const result = [...take(filter(map(naturals(), (n) => n * n), (n) => n % 2 === 0), 4)];
console.log(result);
console.log("read " + reads + " numbers");
