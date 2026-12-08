function createProductService({ fetchFn, cache = new Map() }) {
  return {
    async get(id) {
      if (cache.has(id)) return cache.get(id);
      const res = await fetchFn("https://api.example.com/products/" + id);
      if (!res.ok) throw new Error("Product " + id + ": HTTP " + res.status);
      const product = await res.json();
      cache.set(id, product);
      return product;
    }
  };
}
let calls = 0;
const countingFetch = (url) => { calls++; return fetch(url); };
const products = createProductService({ fetchFn: countingFetch });
console.log((await products.get(2)).name, (await products.get(2)).name, "network calls: " + calls);
try { await products.get(99); } catch (e) { console.log(e.message); }
