const listeners = new Set();
const bus = { on: (fn) => { listeners.add(fn); return () => listeners.delete(fn); }, emit: (x) => listeners.forEach((fn) => fn(x)) };
function openWidget(leaky) {
  const bigData = new Array(10000).fill("row");          // kept alive by the listener closure
  const off = bus.on(() => bigData.length);
  return { close: () => { if (!leaky) off(); } };
}
for (let i = 0; i < 50; i++) openWidget(true).close();
console.log("leaky: listeners still registered:", listeners.size);
listeners.clear();
for (let i = 0; i < 50; i++) openWidget(false).close();
console.log("fixed: listeners still registered:", listeners.size);
