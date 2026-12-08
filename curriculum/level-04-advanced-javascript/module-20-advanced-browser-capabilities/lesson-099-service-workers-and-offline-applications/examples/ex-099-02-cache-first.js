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
let online = true;
const network = (url) => online ? fetch(url) : Promise.reject(new TypeError("Failed to fetch"));
async function cacheFirst(url) {
  const hit = await cache.match(url);
  if (hit) return { from: "cache", data: await hit.json() };
  const res = await network(url);
  if (res.ok) await cache.put(url, res);
  return { from: "network", data: await res.json() };
}
const url = "https://api.example.com/products/1";
const first = await cacheFirst(url);
online = false;
const second = await cacheFirst(url);
console.log(first.from, first.data.name);
console.log(second.from, second.data.name, "(while offline)");
try { await cacheFirst("https://api.example.com/products/2"); } catch (e) { console.log("miss while offline: " + e.message); }
