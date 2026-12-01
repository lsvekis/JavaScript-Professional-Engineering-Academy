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
    const request = db.transaction("cities").objectStore("cities").getAll();
    request.onsuccess = () => console.log(request.result.map((c) => c.name).join(", "));
  };
};
