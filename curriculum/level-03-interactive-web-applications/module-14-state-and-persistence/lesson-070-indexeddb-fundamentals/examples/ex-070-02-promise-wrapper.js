const done = (request) => new Promise((resolve, reject) => {
  request.onsuccess = () => resolve(request.result);
  request.onerror = () => reject(request.error);
});
function openDB() {
  const request = indexedDB.open("shop", 1);
  request.onupgradeneeded = () => request.result.createObjectStore("products", { keyPath: "sku" });
  return done(request);
}
async function main() {
  const db = await openDB();
  const store = () => db.transaction("products", "readwrite").objectStore("products");
  await done(store().put({ sku: "L1", name: "Lamp", price: 30 }));
  await done(store().put({ sku: "M2", name: "Mug", price: 8 }));
  const lamp = await done(store().get("L1"));
  const all = await done(store().getAll());
  console.log(lamp.name, all.length);
}
main();
