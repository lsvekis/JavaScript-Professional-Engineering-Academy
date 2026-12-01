function createRecent(storage, key, max) {
  const list = () => {
    try { return JSON.parse(storage.getItem(key)) ?? []; } catch { return []; }
  };
  return {
    list,
    add(term) {
      const next = [term, ...list().filter((t) => t !== term)].slice(0, max);
      storage.setItem(key, JSON.stringify(next));
    }
  };
}
const memory = {};
const fake = { getItem: (k) => memory[k] ?? null, setItem: (k, v) => { memory[k] = v; } };
const recent = createRecent(fake, "recent", 3);
for (const t of ["lamp", "mug", "lamp", "desk", "rug"]) recent.add(t);
console.log(recent.list().join(", "), memory.recent);
