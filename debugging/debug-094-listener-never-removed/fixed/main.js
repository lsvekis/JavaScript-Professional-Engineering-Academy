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
  const unsubscribe = store.subscribe((v) => console.log("panel updated: " + v));
  return { close() { unsubscribe(); } };
}
openPanel().close();
openPanel().close();
openPanel();
store.set(3);
console.log("listeners: " + store.count());
