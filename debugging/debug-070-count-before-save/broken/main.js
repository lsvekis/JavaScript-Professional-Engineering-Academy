const done = (r) => new Promise((ok, fail) => { r.onsuccess = () => ok(r.result); r.onerror = () => fail(r.error); });
let shown = null;
async function main() {
  const open = indexedDB.open("tasks", 1);
  open.onupgradeneeded = () => open.result.createObjectStore("tasks", { autoIncrement: true });
  const db = await done(open);
  const store = () => db.transaction("tasks", "readwrite").objectStore("tasks");
  const countPromise = done(store().count());
  done(store().add({ title: "Write report" }));
  shown = await countPromise;
  console.log("Tasks: " + shown);
}
main();
