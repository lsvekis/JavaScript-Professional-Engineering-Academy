function counter(state, action) {
  switch (action.type) {
    case "inc": return state + (action.by ?? 1);
    case "dec": return Math.max(0, state - 1);
    case "reset": return 0;
    default: return state;
  }
}
const actions = [{ type: "inc" }, { type: "inc", by: 5 }, { type: "dec" }, { type: "dec" }, { type: "reset" }, { type: "dec" }];
let n = 0;
const seen = [];
for (const a of actions) { n = counter(n, a); seen.push(n); }
console.log(seen.join(" "));
