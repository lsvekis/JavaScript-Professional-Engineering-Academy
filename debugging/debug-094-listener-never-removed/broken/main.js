function createStore() {
  const listeners = new Set();
  return {
    subscribe(fn) { listeners.add(fn); return () => listeners.delete(fn); },
    set(v) { listeners.forEach((fn) => fn(v)); },
    count: () => listeners.size
  };
}
const store = createStore();
function openPanel() {
  store.subscribe((v) => console.log("panel updated: " + v));
  return { close() {} };
}
openPanel().close();
openPanel().close();
openPanel();
store.set(3);
console.log("listeners: " + store.count());
