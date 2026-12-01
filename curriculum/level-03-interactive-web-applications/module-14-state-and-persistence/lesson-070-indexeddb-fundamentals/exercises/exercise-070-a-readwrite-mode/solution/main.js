let saved = "no";
const open = indexedDB.open("ex-a", 1);
open.onupgradeneeded = () => open.result.createObjectStore("notes", { keyPath: "id" });
open.onsuccess = () => {
  const store = open.result.transaction("notes", "readwrite").objectStore("notes");
  try {
    const put = store.put({ id: 1, text: "Hello" });
    put.onsuccess = () => { saved = "yes"; console.log("saved:", saved); };
  } catch (error) {
    console.log(error.name);
  }
};
