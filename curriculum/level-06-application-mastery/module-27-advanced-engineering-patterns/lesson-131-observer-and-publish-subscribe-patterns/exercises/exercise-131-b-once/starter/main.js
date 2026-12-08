// Complete createBus so that once(name, fn) calls fn for the first matching emit only.
// on(name, fn) returns an unsubscribe function; emit(name, payload) calls every handler.
function createBus() {
  const handlers = new Map();
  const on = (name, fn) => {
    if (!handlers.has(name)) handlers.set(name, new Set());
    handlers.get(name).add(fn);
    return () => handlers.get(name).delete(fn);
  };
  const emit = (name, payload) => { for (const fn of [...(handlers.get(name) || [])]) fn(payload); };
  const once = (name, fn) => {
    // your code
  };
  return { on, emit, once };
}
const bus = createBus();
bus.once("ready", (v) => console.log("first ready:", v));
bus.on("ready", (v) => console.log("ready:", v));
bus.emit("ready", 1);
bus.emit("ready", 2);
