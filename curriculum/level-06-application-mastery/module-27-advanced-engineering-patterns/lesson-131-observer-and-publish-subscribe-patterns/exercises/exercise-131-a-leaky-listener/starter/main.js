const listeners = new Set();
const subscribe = (fn) => { listeners.add(fn); return () => listeners.delete(fn); };
function openPanel(name) {
  subscribe((msg) => console.log(name + " got " + msg));
}
openPanel("panel A");
// panel A is closed here, but its listener is still registered
openPanel("panel B");
listeners.forEach((fn) => fn("update"));
