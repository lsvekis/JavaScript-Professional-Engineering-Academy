function memoize(fn, limit = Infinity) {
  const cache = new Map();
  const memoized = (x) => {
    if (cache.has(x)) return cache.get(x);
    const v = fn(x);
    cache.set(x, v);
    if (cache.size > limit) cache.delete(cache.keys().next().value);
    return v;
  };
  memoized.size = () => cache.size;
  return memoized;
}
let calls = 0;
const square = memoize((n) => { calls++; return n * n; }, 2);
console.log(square(3), square(3), square(4), square(5), square(3));
console.log("calls:", calls, "cached:", square.size());
