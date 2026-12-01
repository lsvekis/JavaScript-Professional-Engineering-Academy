function cart(state, action) {
  if (action.type === "add") {
    return [...state, action.item];
  }
  return state;
}
const before = ["tea"];
const after = cart(before, { type: "add", item: "mug" });
console.log(before.length, after.length, before === after);
