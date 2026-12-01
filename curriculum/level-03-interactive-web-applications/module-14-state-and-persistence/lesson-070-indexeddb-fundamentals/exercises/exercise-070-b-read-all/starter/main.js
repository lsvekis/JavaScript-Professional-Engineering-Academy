const open = indexedDB.open("ex-b", 1);
open.onupgradeneeded = () => open.result.createObjectStore("cities", { keyPath: "name" });
open.onsuccess = () => {
  const db = open.result;
  const tx = db.transaction("cities", "readwrite");
  const store = tx.objectStore("cities");
  store.put({ name: "Lima", pop: 10 });
  store.put({ name: "Oslo", pop: 1 });
  store.put({ name: "Accra", pop: 3 });
  tx.oncomplete = () => {
    // TODO: read every city with getAll and, in its onsuccess, log the
    // names joined with ", " (records come back in key order)
  };
};
