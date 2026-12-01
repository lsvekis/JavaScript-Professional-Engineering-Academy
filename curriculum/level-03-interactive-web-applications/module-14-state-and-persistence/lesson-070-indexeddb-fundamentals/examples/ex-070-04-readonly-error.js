const open = indexedDB.open("modes", 1);
open.onupgradeneeded = () => open.result.createObjectStore("kv");
open.onsuccess = () => {
  const db = open.result;
  const store = db.transaction("kv").objectStore("kv");
  try {
    store.put("value", "key");
  } catch (error) {
    console.log(error.name);
  }
  const rw = db.transaction("kv", "readwrite").objectStore("kv");
  const put = rw.put("value", "key");
  put.onsuccess = () => console.log("saved with key", put.result);
};
