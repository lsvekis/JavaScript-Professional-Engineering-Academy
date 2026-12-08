// memoize(fn, limit = Infinity) returns a function that caches results by its single argument.
//   - repeated calls with the same argument return the cached result without calling fn
//   - when the cache would exceed limit entries, remove the OLDEST inserted entry
//   - memoized.size() returns the number of cached entries
let calls = 0;
const square = memoize((n) => { calls++; return n * n; }, 2);
console.log(square(3), square(3), square(4), square(5), square(3));
console.log("calls:", calls, "cached:", square.size());
