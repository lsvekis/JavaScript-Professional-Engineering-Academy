// logic/cart.js: pure rules
const cartLogic = {
  total: (items) => items.reduce((s, i) => s + i.price * i.qty, 0),
  withDiscount: (total, code) => code === "SAVE10" ? total * 0.9 : total
};
// state/store.js: holds data, notifies listeners
function createStore(initial) {
  let state = initial;
  const listeners = [];
  return {
    get: () => state,
    update(fn) { state = fn(state); listeners.forEach((l) => l(state)); },
    subscribe: (l) => listeners.push(l)
  };
}
// ui/render.js: turns state into text (HTML in a real app)
const render = (state) => "Items: " + state.items.length + " | Total: $" + cartLogic.withDiscount(cartLogic.total(state.items), state.code).toFixed(2);
// main.js: wiring
const store = createStore({ items: [], code: "" });
store.subscribe((s) => console.log(render(s)));
store.update((s) => ({ ...s, items: [...s.items, { price: 24.99, qty: 1 }] }));
store.update((s) => ({ ...s, items: [...s.items, { price: 4.5, qty: 2 }] }));
store.update((s) => ({ ...s, code: "SAVE10" }));
