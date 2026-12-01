function counter(state, action) {
  // TODO: "inc" adds action.by (default 1), "dec" subtracts 1 but never
  // below 0, "reset" returns 0; anything else returns state
}
const actions = [{ type: "inc" }, { type: "inc", by: 5 }, { type: "dec" }, { type: "dec" }, { type: "reset" }, { type: "dec" }];
let n = 0;
const seen = [];
for (const a of actions) { n = counter(n, a); seen.push(n); }
console.log(seen.join(" "));
