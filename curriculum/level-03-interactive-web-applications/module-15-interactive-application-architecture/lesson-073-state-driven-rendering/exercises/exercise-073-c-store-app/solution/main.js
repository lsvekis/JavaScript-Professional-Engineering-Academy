function reducer(s, action) {
  switch (action.type) {
    case "add": {
      const text = action.text.trim();
      return text ? { items: [...s.items, text] } : s;
    }
    case "remove":
      return { items: s.items.filter((_, i) => i !== action.index) };
    default:
      return s;
  }
}
function createStore(reducer, state) {
  const subs = new Set();
  return {
    get: () => state,
    dispatch(action) { state = reducer(state, action); subs.forEach((f) => f(state)); },
    subscribe(f) { subs.add(f); f(state); return () => subs.delete(f); }
  };
}
const store = createStore(reducer, { items: [] });
store.subscribe((s) => document.querySelector("#list").replaceChildren(...s.items.map((t) => Object.assign(document.createElement("li"), { textContent: t }))));
store.subscribe((s) => { document.querySelector("#summary").textContent = s.items.length + " items"; });
const form = document.querySelector("#f");
form.addEventListener("submit", (event) => {
  event.preventDefault();
  store.dispatch({ type: "add", text: form.elements.item.value });
  form.reset();
});
for (const text of ["Milk", "  ", "Eggs"]) {
  form.elements.item.value = text;
  form.requestSubmit();
}
store.dispatch({ type: "remove", index: 0 });
console.log(document.querySelector("#list").textContent, document.querySelector("#summary").textContent);
