function createStore(initial) {
  let state = initial;
  const listeners = new Set();
  return {
    get: () => state,
    update(fn) {
      state = fn(state);
      for (const l of listeners) l(state);
    },
    subscribe(listener) {
      listeners.add(listener);
      return () => listeners.delete(listener);
    }
  };
}
const store = createStore({ n: 0 });
const stop = store.subscribe((s) => console.log(s.n));
store.update((s) => ({ n: s.n + 1 }));
store.update((s) => ({ n: s.n + 1 }));
stop();
store.update((s) => ({ n: s.n + 1 }));
console.log(store.get().n);
