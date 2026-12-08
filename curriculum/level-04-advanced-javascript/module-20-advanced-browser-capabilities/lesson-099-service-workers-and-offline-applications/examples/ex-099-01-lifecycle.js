const sw = `
const CACHE = "notes-v2";
const SHELL = ["/", "/app.css", "/app.js"];
self.addEventListener("install", (event) => {
  event.waitUntil(caches.open(CACHE).then((c) => c.addAll(SHELL)));
});
self.addEventListener("activate", (event) => {
  event.waitUntil(caches.keys().then((keys) =>
    Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)))));
});
self.addEventListener("fetch", (event) => {
  event.respondWith(caches.match(event.request).then((hit) => hit || fetch(event.request)));
});`;
const events = [...sw.matchAll(/addEventListener\("(\w+)"/g)].map((m) => m[1]);
console.log("handles:", events.join(", "));
console.log("cache name:", sw.match(/CACHE = "([^"]+)"/)[1]);
