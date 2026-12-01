function todos(state, action) {
  switch (action.type) {
    case "add":
      return [...state, { id: state.length + 1, text: action.text, done: false }];
    case "toggle":
      return state.map((t) => (t.id === action.id ? { ...t, done: !t.done } : t));
    case "clearDone":
      return state.filter((t) => !t.done);
    default:
      return state;
  }
}
let s = [];
for (const a of [{ type: "add", text: "Read" }, { type: "add", text: "Run" }, { type: "toggle", id: 1 }, { type: "clearDone" }]) {
  s = todos(s, a);
  console.log(a.type, JSON.stringify(s.map((t) => t.text + (t.done ? "*" : ""))));
}
