const done = (r) => new Promise((ok, fail) => { r.onsuccess = () => ok(r.result); r.onerror = () => fail(r.error); });
async function main() {
  const open = indexedDB.open("library", 1);
  open.onupgradeneeded = () => {
    const store = open.result.createObjectStore("books", { keyPath: "id" });
    store.createIndex("byGenre", "genre");
  };
  const db = await done(open);
  const tx = db.transaction("books", "readwrite");
  const books = tx.objectStore("books");
  books.put({ id: 1, title: "Dune", genre: "sci-fi" });
  books.put({ id: 2, title: "Emma", genre: "classic" });
  books.put({ id: 3, title: "Solaris", genre: "sci-fi" });
  const sciFi = await done(books.index("byGenre").getAll("sci-fi"));
  console.log(sciFi.map((b) => b.title).join(", "));
}
main();
