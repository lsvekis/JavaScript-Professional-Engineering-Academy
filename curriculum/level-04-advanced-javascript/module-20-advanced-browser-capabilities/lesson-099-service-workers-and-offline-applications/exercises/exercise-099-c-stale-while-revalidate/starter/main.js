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
// staleWhileRevalidate(url) returns { from, data, refresh }:
//  - on a cache hit: from "cache", the cached data, and refresh = a promise that fetches, updates the cache and resolves to the new data
//  - on a miss: fetch, cache, from "network", and refresh = Promise.resolve(data)
// Demo: GET /todos/2, then PATCH it to { "title": "Build the weather app" } with fetch, then call again.
// Print: "<from>: <title>" for each call, then after awaiting the second refresh, "refreshed: <title>".
