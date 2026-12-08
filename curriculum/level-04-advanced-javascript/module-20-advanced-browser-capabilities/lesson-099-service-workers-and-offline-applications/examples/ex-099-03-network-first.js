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
async function networkFirst(url) {
  try {
    const res = await network(url);
    if (res.ok) await cache.put(url, res.clone());
    return { from: "network", data: await res.json() };
  } catch (err) {
    const hit = await cache.match(url);
    if (hit) return { from: "cache", data: await hit.json() };
    throw err;
  }
}
const url = "https://api.example.com/weather?city=Oslo";
for (const state of [true, false]) {
  online = state;
  const r = await networkFirst(url);
  console.log((state ? "online: " : "offline: ") + r.from + ", " + r.data.city + " " + r.data.tempC + "°C");
}
console.log("cached:", await cache.keys());
