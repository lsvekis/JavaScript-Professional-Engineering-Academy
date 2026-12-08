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
async function staleWhileRevalidate(url) {
  const hit = await cache.match(url);
  const update = () => fetch(url).then(async (res) => { await cache.put(url, res.clone()); return res.json(); });
  if (hit) return { from: "cache", data: await hit.json(), refresh: update() };
  const data = await update();
  return { from: "network", data, refresh: Promise.resolve(data) };
}
const url = "https://api.example.com/todos/2";
const first = await staleWhileRevalidate(url);
console.log(first.from + ": " + first.data.title);
await fetch(url, { method: "PATCH", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ title: "Build the weather app" }) });
const second = await staleWhileRevalidate(url);
console.log(second.from + ": " + second.data.title);
console.log("refreshed: " + (await second.refresh).title);
