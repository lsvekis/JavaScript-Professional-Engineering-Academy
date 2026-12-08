const listeners = [];
const store = { on: (fn) => listeners.push(fn), emit: (x) => listeners.forEach((fn) => fn(x)) };
store.on((id) => console.log("job " + id + " saved"));
function runJob(n) {
  store.emit(n);
}
[1, 2, 3].forEach(runJob);
