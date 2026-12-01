const reducer = (n, a) => (a.type === "add" ? n + a.by : a.type === "reset" ? 0 : n);
const log = [];
let state = 0;
function dispatch(action) {
  log.push(action);
  state = reducer(state, action);
}
dispatch({ type: "add", by: 5 });
dispatch({ type: "add", by: 2 });
dispatch({ type: "reset" });
dispatch({ type: "add", by: 4 });
console.log("state:", state, "actions:", log.length);
const replayed = log.slice(0, 2).reduce(reducer, 0);
console.log("after 2 actions:", replayed);
