function createEmitter() {
  const handlers = new Map();
  return {
    on(event, fn) {
      if (!handlers.has(event)) handlers.set(event, new Set());
      handlers.get(event).add(fn);
      return () => handlers.get(event).delete(fn);
    },
    emit(event, data) { for (const fn of handlers.get(event) ?? []) fn(data); }
  };
}
const cart = createEmitter();
const stopBadge = cart.on("change", (n) => console.log("badge shows " + n));
cart.on("change", (n) => console.log("saved " + n + " items"));
cart.emit("change", 2);
stopBadge();
cart.emit("change", 3);
