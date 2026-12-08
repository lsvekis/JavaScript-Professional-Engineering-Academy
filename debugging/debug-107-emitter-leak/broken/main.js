const listeners = [];
const store = { on: (fn) => listeners.push(fn), emit: (x) => listeners.forEach((fn) => fn(x)) };
function runJob(n) {
  store.on((id) => console.log("job " + id + " saved"));
  store.emit(n);
}
[1, 2, 3].forEach(runJob);
