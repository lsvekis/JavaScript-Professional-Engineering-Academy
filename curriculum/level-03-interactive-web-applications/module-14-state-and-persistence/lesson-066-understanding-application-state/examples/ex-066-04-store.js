function createStore(initial) {
  let state = initial;
  const listeners = [];
  return {
    get: () => state,
    update(fn) {
      state = fn(state);
      listeners.forEach((l) => l(state));
    },
    subscribe: (l) => listeners.push(l)
  };
}
const store = createStore({ likes: 0 });
store.subscribe((s) => { document.querySelector("#out").textContent = s.likes; });
store.subscribe((s) => console.log("likes is now", s.likes));
store.update((s) => ({ ...s, likes: s.likes + 1 }));
store.update((s) => ({ ...s, likes: s.likes + 1 }));
console.log(document.querySelector("#out").textContent);
