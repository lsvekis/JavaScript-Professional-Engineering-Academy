const listeners = new Set();
const subscribe = (fn) => { listeners.add(fn); return () => listeners.delete(fn); };
function openPanel(name) {
  return subscribe((msg) => console.log(name + " got " + msg));
}
const closeA = openPanel("panel A");
closeA();
openPanel("panel B");
listeners.forEach((fn) => fn("update"));
