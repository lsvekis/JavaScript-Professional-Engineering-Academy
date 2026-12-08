function bench(fn, runs = 15) {
  for (let i = 0; i < 3; i++) fn();                       // warm-up
  const times = [];
  for (let i = 0; i < runs; i++) { const t = performance.now(); fn(); times.push(performance.now() - t); }
  return times.sort((a, b) => a - b)[Math.floor(runs / 2)];
}
const ids = Array.from({ length: 3000 }, (_, i) => "id" + i);
const lookups = Array.from({ length: 3000 }, (_, i) => "id" + ((i * 7) % 3000));
const set = new Set(ids);
const withArray = () => lookups.filter((x) => ids.includes(x)).length;
const withSet = () => lookups.filter((x) => set.has(x)).length;
console.log("same answer:", withArray() === withSet(), withSet());
console.log("Set faster than Array.includes:", bench(withSet) < bench(withArray));
