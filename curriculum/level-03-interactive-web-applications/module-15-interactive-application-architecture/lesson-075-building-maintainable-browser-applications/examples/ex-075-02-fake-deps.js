function createCounterApp(root, storage) {
  let n = Number(storage.getItem("n") ?? 0);
  const render = () => { root.textContent = "Count: " + n; };
  return {
    inc() { n++; storage.setItem("n", String(n)); render(); },
    render
  };
}
const memory = new Map();
const fakeStorage = { getItem: (k) => memory.get(k) ?? null, setItem: (k, v) => memory.set(k, v) };
const root = document.createElement("div");
const app = createCounterApp(root, fakeStorage);
app.render();
app.inc();
app.inc();
console.log(root.textContent, memory.get("n"), localStorage.length);
