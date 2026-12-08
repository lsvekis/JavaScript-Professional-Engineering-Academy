// A small stand-in for the Cache Storage API (the sandboxed runner has no service workers or caches).
function createCache() {
  const store = new Map();
  return {
    async match(url) { return store.has(url) ? new Response(store.get(url).body, { status: store.get(url).status, headers: { "X-From-Cache": "yes" } }) : undefined; },
    async put(url, response) { store.set(url, { body: await response.clone().text(), status: response.status }); },
    async keys() { return [...store.keys()]; },
    async delete(url) { return store.delete(url); }
  };
}
const cache = createCache();
let id = 99;
const urlFor = () => "https://api.example.com/products/" + id;
async function cacheFirst(key) {
  const hit = await cache.match(key);
  const res = hit || await fetch(urlFor());
  if (!hit && res.ok) await cache.put(key, res.clone());
  return res.ok ? (await res.json()).name : "error " + res.status;
}
console.log("first: " + await cacheFirst("product-page"));
id = 2;
console.log("second: " + await cacheFirst("product-page"));
