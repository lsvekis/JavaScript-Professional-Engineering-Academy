function reducer(state, action) {
  if (action.type === "add") {
    return { ...state, items: [...state.items, action.text] };
  }
  return state;
}
let state = { items: ["Tea"] };
let lastItems = null;
function view(s) {
  if (s.items === lastItems) return;
  lastItems = s.items;
  document.getElementById("list").replaceChildren(...s.items.map((t) => Object.assign(document.createElement("li"), { textContent: t })));
}
view(state);
state = reducer(state, { type: "add", text: "Mug" });
view(state);
console.log("rendered: " + document.getElementById("list").children.length);
