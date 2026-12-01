function createRecent(storage, key, max) {
  // TODO: return { add(term), list() } using only the storage passed in.
  // list() returns the saved array (newest first) or [].
  // add(term) puts term first, removes duplicates and keeps at most max.
}
const memory = {};
const fake = { getItem: (k) => memory[k] ?? null, setItem: (k, v) => { memory[k] = v; } };
const recent = createRecent(fake, "recent", 3);
for (const t of ["lamp", "mug", "lamp", "desk", "rug"]) recent.add(t);
console.log(recent.list().join(", "), memory.recent);
