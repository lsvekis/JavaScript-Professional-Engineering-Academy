function createLru(limit) {
  const map = new Map();
  return {
    get(key) { if (!map.has(key)) return undefined; const v = map.get(key); map.delete(key); map.set(key, v); return v; },
    set(key, value) { map.delete(key); map.set(key, value); if (map.size > limit) map.delete(map.keys().next().value); },
    keys: () => [...map.keys()]
  };
}
let computed = 0;
const cache = createLru(3);
function price(sku) { const hit = cache.get(sku); if (hit !== undefined) return hit; computed++; const v = sku.length * 10; cache.set(sku, v); return v; }
for (const sku of ["pen", "ink", "pad", "pen", "lamp", "ink", "pen"]) price(sku);
console.log("computed", computed, "of 7 lookups; cache now", cache.keys());
