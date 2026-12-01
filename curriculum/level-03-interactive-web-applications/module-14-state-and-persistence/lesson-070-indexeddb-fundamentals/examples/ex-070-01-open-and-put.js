const request = indexedDB.open("notes-db", 1);
request.onupgradeneeded = () => {
  const db = request.result;
  db.createObjectStore("notes", { keyPath: "id", autoIncrement: true });
  console.log("upgrade: created notes store");
};
request.onsuccess = () => {
  const db = request.result;
  const tx = db.transaction("notes", "readwrite");
  const store = tx.objectStore("notes");
  store.add({ text: "Buy milk" });
  store.add({ text: "Call Sam" });
  tx.oncomplete = () => {
    const count = db.transaction("notes").objectStore("notes").count();
    count.onsuccess = () => console.log("notes:", count.result);
  };
};
