function* ids(prefix) {
  let n = 1;
  while (true) yield prefix + "-" + String(n++).padStart(3, "0");
}
function* take(iterable, count) {
  if (count <= 0) return;
  for (const item of iterable) {
    yield item;
    if (--count === 0) return;
  }
}
console.log([...take(ids("ord"), 3)]);
const gen = ids("u");
gen.next();
console.log(gen.next().value);
