const done = (r) => new Promise((ok, fail) => { r.onsuccess = () => ok(r.result); r.onerror = () => fail(r.error); });
async function createNotesRepo() {
  const open = indexedDB.open("repo", 1);
  open.onupgradeneeded = () => {
    const store = open.result.createObjectStore("notes", { keyPath: "id", autoIncrement: true });
    store.createIndex("byTag", "tag");
  };
  const db = await done(open);
  const store = (mode) => db.transaction("notes", mode).objectStore("notes");
  return {
    add: (note) => done(store("readwrite").add(note)),
    byTag: (tag) => done(store("readonly").index("byTag").getAll(tag)),
    remove: (id) => done(store("readwrite").delete(id))
  };
}
async function main() {
  const repo = await createNotesRepo();
  const first = await repo.add({ text: "Plan sprint", tag: "work" });
  await repo.add({ text: "Buy bread", tag: "home" });
  await repo.add({ text: "Email Li", tag: "work" });
  console.log((await repo.byTag("work")).map((n) => n.text).join(", "));
  await repo.remove(first);
  console.log((await repo.byTag("work")).length);
}
main();
