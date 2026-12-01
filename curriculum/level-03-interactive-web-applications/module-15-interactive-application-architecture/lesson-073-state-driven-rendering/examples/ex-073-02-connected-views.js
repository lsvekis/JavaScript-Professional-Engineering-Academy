function createStore(reducer, state) {
  const subs = new Set();
  return {
    get: () => state,
    dispatch(action) { state = reducer(state, action); subs.forEach((f) => f(state)); },
    subscribe(f) { subs.add(f); f(state); return () => subs.delete(f); }
  };
}
const reducer = (s, a) => (a.type === "add" ? { items: [...s.items, "Item " + (s.items.length + 1)] } : s);
const store = createStore(reducer, { items: [] });
store.subscribe((s) => document.querySelector("#list").replaceChildren(...s.items.map((t) => Object.assign(document.createElement("li"), { textContent: t }))));
store.subscribe((s) => { document.querySelector("#count").textContent = s.items.length + " items"; });
document.querySelector("#add").addEventListener("click", () => store.dispatch({ type: "add" }));
document.querySelector("#add").click();
document.querySelector("#add").click();
console.log(document.querySelector("#list").children.length, document.querySelector("#count").textContent);
