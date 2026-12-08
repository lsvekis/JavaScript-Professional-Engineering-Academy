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
async function load(url) {
  const res = await fetch(url);
  await cache.put(url, res.clone());
  const data = await res.json();
  return data.name;
}
try {
  console.log(await load("https://api.example.com/products/4"));
  console.log("cached:", (await cache.keys()).length);
} catch (e) {
  console.log(e.name);
}
